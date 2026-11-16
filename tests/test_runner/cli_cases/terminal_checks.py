"""Checks for the CLEAR built-in."""

import os
import select
import subprocess
import sys
import time

from ..cli_support import (
    Skip,
    expect_equal,
    expect_in,
    expect_not_in,
    expect_true,
    run_cli,
)
from ..cli_support.process import _subprocess_environment

try:
    import pty
except ImportError:
    pty = None

CLEAR_SEQUENCE = "\x1b[H\x1b[2J\x1b[3J"
SOURCE = 'PRINT "x"\nCLEAR()\nPRINT "y"'


def _run_in_terminal(term):
    if pty is None:
        raise Skip("pseudo-terminals are not available")

    master, slave = pty.openpty()
    environment = dict(_subprocess_environment(), TERM=term)
    process = subprocess.Popen(
        [sys.executable, "-m", "gladlang", SOURCE],
        stdin=subprocess.DEVNULL,
        stdout=slave,
        stderr=slave,
        env=environment,
    )

    os.close(slave)

    output = b""
    deadline = time.time() + 30
    while time.time() < deadline:
        if select.select([master], [], [], 0.2)[0]:
            try:
                chunk = os.read(master, 4096)
            except OSError:
                break

            if not chunk:
                break

            output += chunk
        elif process.poll() is not None:
            break

    process.wait(timeout=10)
    os.close(master)
    return output.decode("utf-8", errors="replace")


def _clear_is_silent_when_redirected():
    result = run_cli([SOURCE])
    expect_equal(result.returncode, 0, f"CLEAR redirected: {result.describe()}")
    expect_equal(result.stdout, "xy", "CLEAR writes nothing to a pipe")


def _clear_emits_sequence_on_a_terminal():
    output = _run_in_terminal("xterm-256color")
    expect_in(CLEAR_SEQUENCE, output, "CLEAR sequence on a terminal")
    expect_true(
        output.index("x") < output.index(CLEAR_SEQUENCE) < output.rindex("y"),
        f"CLEAR runs between the two prints: {output!r}",
    )


def _clear_skips_a_dumb_terminal():
    expect_not_in(CLEAR_SEQUENCE, _run_in_terminal("dumb"), "TERM=dumb output")
