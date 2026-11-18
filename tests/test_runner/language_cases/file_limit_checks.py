"""Limit and switch checks for the file and environment built-ins."""

import os

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, temporary_directory
from .file_native_checks import _expect_error, _run
from .outcome import patched


def _file_natives_enforce_size_limits():
    with temporary_directory() as directory:
        (directory / "ten.txt").write_bytes(b"a" * 10)
        with patched(Settings, MAX_FILE_BYTES=10):
            _expect_error(
                directory, 'WRITE_FILE("n.txt", "a" * 11)', "maximum", "write"
            )
            _expect_error(
                directory, 'WRITE_FILE("ten.txt", "b", TRUE)', "maximum", "append"
            )
            _expect_error(directory, 'WRITE_FILE("n.txt", "a")', "", "cap boundary")
            (directory / "big.txt").write_bytes(b"a" * 11)
            _expect_error(directory, 'READ_FILE("big.txt")', "maximum", "read")

        expect_equal((directory / "ten.txt").stat().st_size, 10, "refused append")


def _file_natives_follow_settings_switches():
    with temporary_directory() as directory:
        with patched(Settings, FILE_ACCESS_ENABLED=False):
            for name in ("READ_FILE", "DELETE_FILE", "LIST_DIR"):
                _expect_error(directory, f'{name}("a")', "disabled", name)
            _expect_error(directory, 'WRITE_FILE("a", "x")', "disabled", "WRITE_FILE")

        with patched(Settings, ENV_ACCESS_ENABLED=False):
            _expect_error(directory, 'ENV("PATH")', "disabled", "ENV")


def _written_files_are_not_executable():
    if os.name == "nt":
        return

    with temporary_directory() as directory:
        _run(directory, 'WRITE_FILE("made.txt", "x")')
        mode = (directory / "made.txt").stat().st_mode
        expect_equal(mode & 0o111, 0, "no execute bits")
