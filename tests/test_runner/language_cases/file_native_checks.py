"""Checks for the READ_FILE, WRITE_FILE, DELETE_FILE, and LIST_DIR built-ins."""

from ..cli_support import (
    expect_equal,
    expect_in,
    make_symlink,
    temporary_directory,
)
from .outcome import evaluate


def _run(directory, source):
    return evaluate(source, directory / "main.glad")


def _expect_error(directory, source, fragment, label):
    outcome = _run(directory, source)
    expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
    expect_in(fragment, outcome.error or "", label)


def _file_natives_round_trip():
    with temporary_directory() as directory:
        (directory / "sub").mkdir()
        (directory / "crlf.txt").write_bytes(b"a\r\nb")
        source = (
            'WRITE_FILE("sub/b.txt", "caf\u00e9\\n")\n'
            'WRITE_FILE("sub/b.txt", "more", TRUE)\n'
            'PRINTLN READ_FILE("sub/b.txt") == "caf\u00e9\\nmore"\n'
            'WRITE_FILE("sub/a.txt", "x")\n'
            'PRINTLN LIST_DIR("sub")\n'
            'PRINTLN LEN(LIST_DIR("."))\n'
            'PRINTLN LEN(READ_FILE("crlf.txt"))\n'
            'DELETE_FILE("sub/a.txt")\n'
            'PRINTLN LIST_DIR("sub")'
        )
        outcome = _run(directory, source)
        expect_equal(outcome.error, None, f"round trip: {outcome.describe()}")
        expect_equal(
            outcome.stdout, '1\n["a.txt", "b.txt"]\n2\n4\n["b.txt"]\n', "round trip"
        )


def _file_natives_are_confined_to_the_root():
    with temporary_directory() as directory:
        root = directory / "root"
        root.mkdir()
        (directory / "outside.txt").write_text("secret", encoding="utf-8")
        cases = [
            ('READ_FILE("../outside.txt")', "escapes the module root"),
            ('READ_FILE("a/../../outside.txt")', "escapes the module root"),
            ('LIST_DIR("..")', "escapes the module root"),
            ('WRITE_FILE("../new.txt", "x")', "escapes the module root"),
            (f'READ_FILE("{(directory / "outside.txt").as_posix()}")', "absolute"),
            ('DELETE_FILE(".")', "must name an entry inside the module root"),
            ('READ_FILE("")', "non-empty string"),
        ]
        for statement, fragment in cases:
            _expect_error(root, statement, fragment, statement)

        expect_equal((directory / "new.txt").exists(), False, "no file escaped")


def _file_natives_refuse_symlinks():
    with temporary_directory() as directory:
        root = directory / "root"
        root.mkdir()
        outside = directory / "outside.txt"
        outside.write_text("secret", encoding="utf-8")
        (root / "inside.txt").write_text("fine", encoding="utf-8")
        make_symlink(root / "out_link.txt", outside)
        make_symlink(root / "in_link.txt", root / "inside.txt")
        for link, fragment in (
            ("out_link.txt", "escapes the module root"),
            ("in_link.txt", "symbolic link"),
        ):
            for statement in (
                f'READ_FILE("{link}")',
                f'WRITE_FILE("{link}", "pwn")',
                f'DELETE_FILE("{link}")',
            ):
                _expect_error(root, statement, fragment, statement)

        expect_equal(outside.read_text(encoding="utf-8"), "secret", "target untouched")
        expect_equal(
            (root / "inside.txt").read_text(encoding="utf-8"),
            "fine",
            "inside untouched",
        )


def _file_natives_reject_trailing_separator_on_files():
    with temporary_directory() as directory:
        (directory / "sub").mkdir()
        (directory / "f.txt").write_text("hi", encoding="utf-8")
        fragment = "ends with a path separator but is not a directory"
        for statement in (
            'READ_FILE("f.txt/")',
            'READ_BYTES("f.txt/")',
            'WRITE_FILE("f.txt/", "x")',
            'WRITE_FILE("new.txt/", "x")',
            'WRITE_BYTES("new.bin/", [1])',
            'DELETE_FILE("f.txt/")',
            'FILE_SIZE("f.txt/")',
            'LIST_DIR("f.txt/")',
            'MKDIR("f.txt/")',
            'RENAME("f.txt/", "g.txt")',
        ):
            _expect_error(directory, statement, fragment, statement)

        outcome = _run(
            directory,
            'PRINTLN FILE_EXISTS("f.txt/"), FILE_EXISTS("sub/"), IS_DIR("f.txt/"), '
            'IS_DIR("sub/")\n'
            'MKDIR("made/")\nPRINTLN IS_DIR("made")\n'
            'RENAME("sub/", "sub2/")\nPRINTLN LIST_DIR("sub2/")\n'
            'PRINTLN READ_FILE("f.txt")',
        )
        expect_equal(outcome.error, None, f"separator ok: {outcome.describe()}")
        expect_equal(outcome.stdout, "0 1 0 1\n1\n[]\nhi\n", "separator ok output")


def _file_natives_reject_bad_files():
    with temporary_directory() as directory:
        (directory / "sub").mkdir()
        (directory / "bad.bin").write_bytes(b"\xff\xfe")
        cases = [
            ('READ_FILE("sub")', "not a regular file"),
            ('READ_FILE("nope.txt")', "cannot open"),
            ('READ_FILE("bad.bin")', "not valid UTF-8"),
            ('DELETE_FILE("sub")', "not an existing file"),
            ('WRITE_FILE("missing/x.txt", "x")', "cannot open"),
            ('LIST_DIR("bad.bin")', "cannot list"),
            ("READ_FILE(5)", "must be a String"),
            ('WRITE_FILE("a.txt", 5)', "must be a String"),
            ('WRITE_FILE("a.txt")', "2 or 3 arguments"),
        ]
        for statement, fragment in cases:
            _expect_error(directory, statement, fragment, statement)
