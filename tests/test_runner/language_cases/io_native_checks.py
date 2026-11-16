"""Checks for the ARGS and READ_STDIN built-ins."""

import io
import sys
from contextlib import contextmanager

from gladlang.core.util.script_arguments import (
    get_script_arguments,
    set_script_arguments,
)
from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, expect_in
from .outcome import evaluate, patched


@contextmanager
def _stdin(stream):
    original = sys.stdin
    sys.stdin = stream
    try:
        yield
    finally:
        sys.stdin = original


@contextmanager
def _script_arguments(arguments):
    previous = get_script_arguments()
    set_script_arguments(arguments)
    try:
        yield
    finally:
        set_script_arguments(previous)


def _run_with_input(source, text):
    with _stdin(io.StringIO(text)):
        return evaluate(source)


class _BrokenStdin:
    def __init__(self, error):
        self.error = error

    def read(self, size=-1):
        raise self.error


TAMIL_WORD = "\u0bb5\u0ba3\u0b95\u0bcd\u0b95\u0bae\u0bcd"


def _args_returns_the_script_arguments():
    with _script_arguments(["first", "two words", "", TAMIL_WORD]):
        outcome = evaluate("PRINTLN ARGS()\nPRINTLN LEN(ARGS())\nPRINTLN ARGS()[1]")

    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(
        outcome.stdout,
        f'["first", "two words", "", "{TAMIL_WORD}"]\n4\ntwo words\n',
        "ARGS output",
    )


def _args_is_empty_without_arguments():
    with _script_arguments(()):
        outcome = evaluate("PRINTLN ARGS()\nPRINTLN LEN(ARGS())")

    expect_equal(outcome.stdout, "[]\n0\n", "no arguments")


def _args_returns_a_fresh_list_each_call():
    with _script_arguments(["a", "b"]):
        outcome = evaluate(
            "LET first = ARGS()\n"
            'INSERT(first, 0, "changed")\n'
            "PRINTLN first\n"
            "PRINTLN ARGS()\n"
        )

    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, '["changed", "a", "b"]\n["a", "b"]\n', "fresh lists")


def _args_never_returns_surrogates():
    with _script_arguments(["bad\udcffarg"]):
        outcome = evaluate("PRINT UNICODE(ARGS()[0][3])")

    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, str(0xFFFD), "undecodable bytes become U+FFFD")


def _args_rejects_arguments():
    outcome = evaluate("ARGS(1)")
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_in(
        "Incorrect argument count for 'ARGS'. Expected 0, got 1",
        outcome.error or "",
        "arity",
    )


def _read_stdin_reads_everything_that_is_left():
    outcome = _run_with_input(
        "LET first = INPUT()\n"
        "LET rest = READ_STDIN()\n"
        "PRINTLN first\n"
        "PRINTLN LEN(rest)\n"
        "PRINT rest\n"
        'PRINTLN "[" + READ_STDIN() + "]"\n',
        "one\ntwo\nthree\n",
    )
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "one\n10\ntwo\nthree\n[]\n", "READ_STDIN output")


def _read_stdin_returns_an_empty_string_at_the_end():
    outcome = _run_with_input("PRINT LEN(READ_STDIN())", "")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "0", "empty input")


def _read_stdin_keeps_text_exactly():
    text = "caf\u00e9 \u65e5\u672c \U0001f600\n\n  indented\ttab\nno newline at end"
    outcome = _run_with_input("PRINT READ_STDIN()", text)
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, text, "text is returned unchanged")


def _read_stdin_enforces_the_size_limit():
    with patched(Settings, MAX_STRING_SIZE=5):
        exact = _run_with_input("PRINT READ_STDIN()", "abcde")
        expect_equal(exact.stdout, "abcde", "input of exactly the limit")
        over = _run_with_input("READ_STDIN()", "abcdef")
        expect_equal(over.python_exception, None, "no Python exception")
        expect_in(
            "READ_STDIN exceeds maximum allowed size (5 chars)",
            over.error or "",
            "one character over the limit",
        )


def _read_stdin_never_returns_surrogates():
    outcome = _run_with_input("PRINT UNICODE(READ_STDIN()[1])", "a\udcffb")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, str(0xFFFD), "undecodable bytes become U+FFFD")


def _read_stdin_reports_read_failures():
    cases = [
        (
            UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid"),
            "READ_STDIN: input is not valid UTF-8",
        ),
        (OSError("device gone"), "READ_STDIN: cannot read input: device gone"),
        (ValueError("I/O operation on closed file"), "READ_STDIN: cannot read input"),
    ]
    for error, fragment in cases:
        with _stdin(_BrokenStdin(error)):
            outcome = evaluate("READ_STDIN()")

        expect_equal(outcome.python_exception, None, f"{fragment}: no Python exception")
        expect_in(fragment, outcome.error or "", fragment)


def _read_stdin_rejects_arguments():
    outcome = _run_with_input("READ_STDIN(1)", "x")
    expect_in(
        "Incorrect argument count for 'READ_STDIN'. Expected 0, got 1",
        outcome.error or "",
        "arity",
    )
