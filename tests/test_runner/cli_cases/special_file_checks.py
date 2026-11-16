"""Checks that the file built-ins never block on special files."""

import os

from ..cli_support import expect_equal, expect_in, run_cli, temporary_directory
from .support import _write


def _fifo_does_not_hang():
    if not hasattr(os, "mkfifo"):
        return

    with temporary_directory() as directory:
        os.mkfifo(directory / "pipe")
        for statement, fragment in (
            ('READ_FILE("pipe")', "not a regular file"),
            ('WRITE_FILE("pipe", "x")', "not a regular file"),
        ):
            script = _write(
                directory,
                "main.glad",
                f"TRY\n  {statement}\nCATCH e\n  PRINT e\nENDTRY\n",
            )
            result = run_cli([script.name], cwd=directory)
            expect_equal(result.returncode, 0, f"{statement}: {result.describe()}")
            expect_in(fragment, result.stdout, f"{statement} fails fast")
