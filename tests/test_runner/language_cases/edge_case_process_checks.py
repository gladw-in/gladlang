"""Edge-case checks for stdin, stderr, exit codes, and the environment."""

import io
import sys

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, expect_in
from .io_native_checks import _stdin
from .outcome import evaluate, patched


def _stdin_edge_cases():
    cases = [
        ("line1\nline2", "PRINTLN INPUT()\nPRINTLN INPUT()", "line1\nline2\n"),
        ("\n", "PRINTLN LEN(INPUT())", "0\n"),
        ("a\r\nb\r\n", "PRINTLN LEN(INPUT())", "1\n"),
        ("x" * 100000 + "\n", "PRINTLN LEN(INPUT())", "100000\n"),
        ("z\n", 'PRINTLN INPUT("prompt> ")', "prompt> z\n"),
        ("z\n", "PRINTLN INPUT(1)", "1z\n"),
        ("first\nrest\nmore", "INPUT()\nPRINTLN READ_STDIN()", "rest\nmore\n"),
        ("only", "PRINTLN READ_STDIN()\nPRINTLN LEN(READ_STDIN())", "only\n0\n"),
        ("", "PRINTLN LEN(READ_STDIN())", "0\n"),
        ("\n\n", "PRINTLN LEN(READ_STDIN())", "2\n"),
    ]
    for text, source, expected in cases:
        with _stdin(io.StringIO(text)):
            outcome = evaluate(source)

        label = f"stdin {text[:12]!r} with {source!r}"
        expect_equal(outcome.error, None, f"{label}: {outcome.describe()}")
        expect_equal(outcome.stdout, expected, label)

    with _stdin(io.StringIO("")):
        eof = evaluate("INPUT()")

    expect_in("INPUT: end of file reached", eof.error or "", "INPUT at end of input")

    with _stdin(io.StringIO("a\nb\n")):
        mixed = evaluate("PRINTLN INPUT()\nPRINTLN INPUT()\nPRINTLN LEN(READ_STDIN())")

    expect_equal(mixed.stdout, "a\nb\n0\n", "READ_STDIN after every line is read")


def _eprint_edge_cases():
    cases = [
        ('EPRINT("\u00e9\U0001f600")', "\u00e9\U0001f600\n"),
        ("EPRINT(NULL)", "null\n"),
        ('EPRINT("")', "\n"),
        ('EPRINT([1, {"a": 2}])', '[1, {"a": 2}]\n'),
        ("EPRINT(1)\nEPRINT(2)", "1\n2\n"),
    ]
    for source, expected in cases:
        original = sys.stderr
        sys.stderr = io.StringIO()
        try:
            outcome = evaluate(source + "\nPRINT 1")
            captured = sys.stderr.getvalue()
        finally:
            sys.stderr = original

        expect_equal(outcome.error, None, f"{source}: {outcome.describe()}")
        expect_equal(outcome.stdout, "1", f"{source}: stdout untouched")
        expect_equal(captured, expected, f"EPRINT {source!r}")


def _exit_edge_cases():
    exits = [
        ("EXIT(TRUE)", 1),
        ("EXIT(1.0)", 1),
        ("EXIT(-0.0)", 0),
        ("EXIT(255)", 255),
        ("FUNC leave()\n EXIT(9)\nENDFUNC\nleave()", 9),
        ('EVAL("EXIT(6)")', 6),
        ("APPLY(EXIT, [7])", 7),
        ("FOR i IN [1, 2, 3]\n IF i == 2 THEN EXIT(i) ENDIF\nENDFOR", 2),
    ]
    for source, expected in exits:
        code = "no exit"
        try:
            evaluate(source)
        except SystemExit as request:
            code = request.code

        expect_equal(code, expected, f"{source!r} exit code")


def _env_edge_cases():
    with patched(Settings, ENV_ACCESS_ENABLED=True):
        cases = [
            ('PRINTLN ENV("PA=TH"), ENV("A" * 5000)', "null null\n"),
            ('PRINTLN ENV("GLADLANG_UNSET_VARIABLE", 5)', "5\n"),
            ('PRINTLN ENV("GLADLANG_UNSET_VARIABLE", [1])', "[1]\n"),
            ('PRINTLN ENV("GLADLANG_UNSET_VARIABLE", NULL)', "null\n"),
            ('PRINTLN ENV("X" + UNICODE(0))', "null\n"),
        ]
        for source, expected in cases:
            outcome = evaluate(source)
            expect_equal(outcome.error, None, f"{source}: {outcome.describe()}")
            expect_equal(outcome.stdout, expected, source)
