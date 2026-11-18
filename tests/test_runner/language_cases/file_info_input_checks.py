"""Checks that the file-info built-ins reject bad input."""

import os

from ..cli_support import expect_equal, temporary_directory
from .file_native_checks import _expect_error


def _file_info_natives_reject_bad_input():
    with temporary_directory() as directory:
        (directory / "sub").mkdir()
        (directory / "a.txt").write_text("a", encoding="utf-8")
        (directory / "b.txt").write_text("b", encoding="utf-8")
        cases = [
            ('MKDIR("sub")', "MKDIR: 'sub' already exists"),
            ('MKDIR("a.txt")', "MKDIR: 'a.txt' already exists"),
            ('MKDIR("missing/child")', "MKDIR: cannot create 'missing/child'"),
            ('FILE_SIZE("sub")', "FILE_SIZE: 'sub' is not a regular file"),
            ('FILE_SIZE("nope")', "FILE_SIZE: cannot get the size of 'nope'"),
            ('READ_BYTES("sub")', "READ_BYTES: 'sub' is not a regular file"),
            ('READ_BYTES("nope")', "READ_BYTES: cannot open 'nope'"),
            ('WRITE_BYTES("sub", [1])', "WRITE_BYTES: 'sub' is not a regular file"),
            ('WRITE_BYTES("missing/x.bin", [1])', "WRITE_BYTES: cannot open"),
            ('RENAME("nope", "x")', "RENAME: 'nope' does not exist"),
            ('RENAME("a.txt", "b.txt")', "RENAME: 'b.txt' already exists"),
            ('RENAME("a.txt", "sub")', "RENAME: 'sub' already exists"),
            (
                'RENAME("a.txt", "missing/x")',
                "RENAME: cannot rename 'a.txt' to 'missing/x'",
            ),
            (
                'RENAME("sub", "sub/inner")',
                "RENAME: cannot rename 'sub' to 'sub/inner'",
            ),
            ("FILE_EXISTS(5)", "Path argument to FILE_EXISTS must be a String"),
            ("IS_DIR(NULL)", "Path argument to IS_DIR must be a String"),
            ("FILE_SIZE([1])", "Path argument to FILE_SIZE must be a String"),
            ("MKDIR(1)", "Path argument to MKDIR must be a String"),
            ("READ_BYTES(1)", "Path argument to READ_BYTES must be a String"),
            ('RENAME(1, "x")', "Path argument to RENAME must be a String"),
            ('RENAME("a.txt", 1)', "Path argument to RENAME must be a String"),
            ("WRITE_BYTES(1, [1])", "Path argument to WRITE_BYTES must be a String"),
            ('FILE_EXISTS("a" + UNICODE(0))', "without NUL"),
            (
                "FILE_EXISTS()",
                "Incorrect argument count for 'FILE_EXISTS'. Expected 1, got 0",
            ),
            (
                'IS_DIR(".", ".")',
                "Incorrect argument count for 'IS_DIR'. Expected 1, got 2",
            ),
            ("FILE_SIZE()", "Expected 1, got 0"),
            ("MKDIR()", "Expected 1, got 0"),
            ("READ_BYTES()", "Expected 1, got 0"),
            (
                'RENAME("a.txt")',
                "Incorrect argument count for 'RENAME'. Expected 2, got 1",
            ),
            ('WRITE_BYTES("a.bin")', "WRITE_BYTES expects 2 or 3 arguments"),
            (
                'WRITE_BYTES("a.bin", [1], TRUE, 1)',
                "WRITE_BYTES expects 2 or 3 arguments",
            ),
            (
                'WRITE_BYTES("a.bin", "text")',
                "Bytes argument to WRITE_BYTES must be a List",
            ),
            ('WRITE_BYTES("a.bin", 5)', "Bytes argument to WRITE_BYTES must be a List"),
            (
                'WRITE_BYTES("a.bin", [1, 256])',
                "WRITE_BYTES byte at index 1 must be between 0 and 255",
            ),
            (
                'WRITE_BYTES("a.bin", [-1])',
                "WRITE_BYTES byte at index 0 must be between 0 and 255",
            ),
            (
                'WRITE_BYTES("a.bin", [1.5])',
                "WRITE_BYTES byte at index 0 must be an integer",
            ),
            (
                'WRITE_BYTES("a.bin", ["x"])',
                "WRITE_BYTES byte at index 0 must be a Number",
            ),
            (
                'WRITE_BYTES("a.bin", [NULL])',
                "WRITE_BYTES byte at index 0 must be a Number",
            ),
            (
                'WRITE_BYTES("a.bin", [1, 2, [3]])',
                "WRITE_BYTES byte at index 2 must be a Number",
            ),
            (
                'WRITE_BYTES("a.bin", [INFINITY])',
                "WRITE_BYTES byte at index 0 must be finite",
            ),
        ]
        for statement, fragment in cases:
            _expect_error(directory, statement, fragment, statement)

        expect_equal(
            sorted(os.listdir(directory)),
            ["a.txt", "b.txt", "sub"],
            "failed calls left no trace",
        )
        expect_equal(
            (directory / "a.txt").read_text(encoding="utf-8"), "a", "a.txt intact"
        )
        expect_equal(
            (directory / "b.txt").read_text(encoding="utf-8"), "b", "b.txt intact"
        )
