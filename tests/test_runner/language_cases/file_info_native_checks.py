"""Checks for the FILE_EXISTS, IS_DIR, FILE_SIZE, MKDIR, RENAME, READ_BYTES, and WRITE_BYTES built-ins."""

import os

from ..cli_support import expect_equal, temporary_directory
from .file_native_checks import _run


def _file_info_round_trip():
    with temporary_directory() as directory:
        source = (
            'MKDIR("data")\n'
            'PRINTLN FILE_EXISTS("data"), IS_DIR("data")\n'
            'WRITE_BYTES("data/a.bin", [0, 1, 127, 128, 255])\n'
            'PRINTLN FILE_EXISTS("data/a.bin"), IS_DIR("data/a.bin")\n'
            'PRINTLN FILE_SIZE("data/a.bin")\n'
            'PRINTLN READ_BYTES("data/a.bin")\n'
            'WRITE_BYTES("data/a.bin", [10, 20], TRUE)\n'
            'PRINTLN READ_BYTES("data/a.bin")\n'
            'WRITE_BYTES("data/a.bin", [])\n'
            'PRINTLN FILE_SIZE("data/a.bin"), READ_BYTES("data/a.bin")\n'
            'WRITE_FILE("data/t.txt", "h\u00e9")\n'
            'PRINTLN READ_BYTES("data/t.txt")\n'
            'PRINTLN FILE_SIZE("data/t.txt")\n'
            'RENAME("data/t.txt", "data/u.txt")\n'
            'PRINTLN FILE_EXISTS("data/t.txt"), FILE_EXISTS("data/u.txt")\n'
            'RENAME("data", "renamed")\n'
            'PRINTLN FILE_EXISTS("data"), IS_DIR("renamed")\n'
            'PRINTLN LIST_DIR("renamed")\n'
            'PRINTLN FILE_EXISTS("."), IS_DIR("."), '
            'FILE_EXISTS("nope"), IS_DIR("nope")\n'
            'PRINTLN FILE_EXISTS("renamed/../renamed/a.bin")\n'
        )
        outcome = _run(directory, source)
        expect_equal(outcome.error, None, f"round trip: {outcome.describe()}")
        expect_equal(
            outcome.stdout,
            "1 1\n1 0\n5\n[0, 1, 127, 128, 255]\n[0, 1, 127, 128, 255, 10, 20]\n"
            "0 []\n[104, 195, 169]\n3\n0 1\n0 1\n"
            '["a.bin", "u.txt"]\n1 1 0 0\n1\n',
            "round trip output",
        )
        expect_equal((directory / "renamed" / "a.bin").read_bytes(), b"", "on disk")
        expect_equal(
            (directory / "renamed" / "u.txt").read_bytes(),
            "h\u00e9".encode("utf-8"),
            "renamed file content",
        )


def _binary_data_round_trips_exactly():
    with temporary_directory() as directory:
        every_byte = bytes(range(256)) * 4
        (directory / "all.bin").write_bytes(every_byte)
        source = (
            'LET data = READ_BYTES("all.bin")\n'
            "PRINTLN LEN(data)\n"
            'WRITE_BYTES("copy.bin", data)\n'
            'PRINTLN FILE_SIZE("copy.bin") == FILE_SIZE("all.bin")\n'
            'WRITE_BYTES("twice.bin", data)\n'
            'WRITE_BYTES("twice.bin", data, TRUE)\n'
            'PRINTLN FILE_SIZE("twice.bin")\n'
            'PRINTLN READ_BYTES("empty.bin")\n'
        )
        (directory / "empty.bin").write_bytes(b"")
        outcome = _run(directory, source)
        expect_equal(outcome.error, None, outcome.describe())
        expect_equal(outcome.stdout, "1024\n1\n2048\n[]\n", "binary round trip")
        expect_equal((directory / "copy.bin").read_bytes(), every_byte, "copy")
        expect_equal((directory / "twice.bin").read_bytes(), every_byte * 2, "append")


def _write_bytes_accepts_integer_valued_numbers():
    with temporary_directory() as directory:
        outcome = _run(
            directory,
            'WRITE_BYTES("v.bin", [65.0, TRUE, FALSE, 0x41, 1e2])\n'
            'PRINTLN READ_BYTES("v.bin")',
        )
        expect_equal(outcome.error, None, outcome.describe())
        expect_equal(outcome.stdout, "[65, 1, 0, 65, 100]\n", "integer-valued bytes")


def _write_bytes_replaces_unless_appending():
    with temporary_directory() as directory:
        outcome = _run(
            directory,
            'WRITE_BYTES("w.bin", [1, 2, 3, 4])\n'
            'WRITE_BYTES("w.bin", [9])\n'
            'PRINTLN READ_BYTES("w.bin")\n'
            'WRITE_BYTES("w.bin", [8], FALSE)\n'
            'PRINTLN READ_BYTES("w.bin")\n'
            'WRITE_BYTES("w.bin", [7], TRUE)\n'
            'PRINTLN READ_BYTES("w.bin")\n',
        )
        expect_equal(outcome.error, None, outcome.describe())
        expect_equal(outcome.stdout, "[9]\n[8]\n[8, 7]\n", "truncate and append")


def _written_byte_files_are_not_executable():
    if os.name == "nt":
        return

    with temporary_directory() as directory:
        _run(directory, 'WRITE_BYTES("made.bin", [1])')
        mode = (directory / "made.bin").stat().st_mode
        expect_equal(mode & 0o111, 0, "no execute bits")
