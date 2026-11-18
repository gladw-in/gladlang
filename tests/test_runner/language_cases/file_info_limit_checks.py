"""Checks that the file-info built-ins enforce size limits and follow the settings switches."""

import os

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, expect_true, temporary_directory
from .file_native_checks import _expect_error, _run
from .outcome import patched


def _file_info_natives_enforce_size_limits():
    with temporary_directory() as directory:
        (directory / "ten.bin").write_bytes(b"a" * 10)
        with patched(Settings, MAX_FILE_BYTES=10):
            _expect_error(
                directory,
                'WRITE_BYTES("n.bin", [0] * 11)',
                "WRITE_BYTES: result (11 bytes) exceeds the maximum file size "
                "(10 bytes)",
                "write",
            )
            _expect_error(
                directory,
                'WRITE_BYTES("ten.bin", [0], TRUE)',
                "maximum file size",
                "append",
            )
            _expect_error(
                directory, 'WRITE_BYTES("n.bin", [0] * 10)', "", "write at the cap"
            )
            (directory / "big.bin").write_bytes(b"a" * 11)
            _expect_error(
                directory,
                'READ_BYTES("big.bin")',
                "READ_BYTES: 'big.bin' exceeds the maximum file size (10 bytes)",
                "read",
            )
            outcome = _run(directory, 'PRINTLN LEN(READ_BYTES("ten.bin"))')
            expect_equal(outcome.stdout, "10\n", "a file at the cap is readable")

        expect_equal((directory / "ten.bin").stat().st_size, 10, "refused append")
        expect_equal((directory / "n.bin").stat().st_size, 10, "write at the cap")
        expect_true(not (directory / "never.bin").exists(), "nothing else was created")

        with patched(Settings, MAX_LIST_SIZE=5):
            (directory / "six.bin").write_bytes(b"abcdef")
            (directory / "five.bin").write_bytes(b"abcde")
            _expect_error(
                directory,
                'READ_BYTES("six.bin")',
                "READ_BYTES: 'six.bin' exceeds the maximum list size (5 elements)",
                "list limit",
            )
            outcome = _run(directory, 'PRINTLN LEN(READ_BYTES("five.bin"))')
            expect_equal(outcome.stdout, "5\n", "a file at the list limit")


def _file_info_natives_follow_settings_switches():
    with temporary_directory() as directory:
        with patched(Settings, FILE_ACCESS_ENABLED=False):
            for statement in (
                'FILE_EXISTS("a")',
                'IS_DIR("a")',
                'FILE_SIZE("a")',
                'MKDIR("a")',
                'RENAME("a", "b")',
                'READ_BYTES("a")',
                'WRITE_BYTES("a", [1])',
            ):
                _expect_error(directory, statement, "disabled", statement)

        expect_equal(os.listdir(directory), [], "nothing was created while disabled")
