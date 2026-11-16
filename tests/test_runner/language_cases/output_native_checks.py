"""Checks for SPRINTF and FLUSH."""

import io
import sys

from gladlang.core.util.global_scope import get_fresh_global_scope
from gladlang.core.util.runner import run
from gladlang.core.util.settings import Settings
from gladlang.runtime.context import Context

from ..cli_support import expect_equal, expect_in
from .core_native_support import _expect_error, _expect_output
from .outcome import evaluate, patched


def _sprintf_matches_printf():
    cases = [
        ('"%s|%d|%f"', '"x", 3, 2.5'),
        ('"%.3f%%"', "1.23456"),
        ('"plain text"', ""),
        ('"%d"', "10 ** 30"),
        ('"%s"', '[1, {"a": 2}]'),
        ('"%s"', "NULL"),
        ('"%s %s"', '"a", TRUE'),
        ('"%.0f"', "2.5"),
        ('"100%%"', ""),
    ]
    for format_string, values in cases:
        call = format_string + (", " + values if values else "")
        printed = evaluate(f"PRINTF({call})")
        returned = evaluate(f"PRINT SPRINTF({call})")
        expect_equal(returned.error, None, f"SPRINTF({call}): {returned.describe()}")
        expect_equal(
            returned.stdout, printed.stdout, f"SPRINTF matches PRINTF for {call}"
        )

    quiet = evaluate('LET text = SPRINTF("hidden %d", 1)\nPRINT LEN(text)')
    expect_equal(quiet.stdout, "8", "SPRINTF prints nothing by itself")


def _sprintf_errors_name_the_function():
    cases = [
        ("SPRINTF()", "SPRINTF expects at least a format string"),
        ("SPRINTF(5)", "First argument to SPRINTF must be a String"),
        ('SPRINTF("%d")', "Not enough arguments for format specifier '%d'"),
        ('SPRINTF("%d", "x")', "Expected Number for '%d'"),
        ('SPRINTF("%z", 1)', "Unsupported format specifier '%z'"),
        ('SPRINTF("%.101f", 1.5)', "SPRINTF precision exceeds the maximum"),
        ("PRINTF()", "PRINTF expects at least a format string"),
        ("PRINTF(5)", "First argument to PRINTF must be a String"),
        ('PRINTF("%.101f", 1.5)', "PRINTF precision exceeds the maximum"),
    ]
    for statement, fragment in cases:
        _expect_error(statement, fragment, statement)

    with patched(Settings, MAX_STRING_SIZE=5):
        _expect_error(
            'SPRINTF("%s", "abcdef")', "SPRINTF output exceeds maximum", "SPRINTF cap"
        )
        _expect_error(
            'PRINTF("%s", "abcdef")', "PRINTF output exceeds maximum", "PRINTF cap"
        )
        _expect_output('PRINT SPRINTF("%s", "abcde")', "abcde", "SPRINTF at the cap")


class _StdoutThatFailsToFlush(io.StringIO):
    def __init__(self, error):
        super().__init__()
        self.error = error

    def flush(self):
        raise self.error


def _run_with_stdout(source, stream):
    context = Context("<test>")
    context.symbol_table = get_fresh_global_scope()
    original = sys.stdout
    sys.stdout = stream
    try:
        _, error = run("<test>", source, context, instruction_limit=None)
    finally:
        sys.stdout = original

    return error.as_string() if error else None


def _flush_writes_output_and_reports_failures():
    _expect_output(
        'PRINT "a"\nPRINT FLUSH()\nPRINT "b"', "anullb", "FLUSH returns NULL"
    )
    _expect_error("FLUSH(1)", "Incorrect argument count for 'FLUSH'", "FLUSH arity")

    error = _run_with_stdout("FLUSH()", _StdoutThatFailsToFlush(OSError("disk full")))
    expect_in("FLUSH: cannot flush output: disk full", error or "", "flush failure")

    closed = _StdoutThatFailsToFlush(ValueError("I/O operation on closed file"))
    error = _run_with_stdout("FLUSH()", closed)
    expect_in("FLUSH: cannot flush output", error or "", "closed stream")
