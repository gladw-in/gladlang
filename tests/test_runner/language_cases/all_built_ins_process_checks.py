"""Built-in checks for output, environment, arguments, exit, and time."""

import io
import os
import sys
import time

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, expect_in, expect_true
from .io_native_checks import _script_arguments, _stdin
from .outcome import evaluate, patched


def _print_statements_write_to_stdout():
    cases = [
        ('PRINTLN "a"\nPRINTLN "b"', "a\nb\n"),
        ('PRINT "a"\nPRINT "b"', "ab"),
        ('PRINTLN "x", 1, [2]', "x 1 [2]\n"),
        ("PRINT 1, 2\nPRINTLN", "1 2\n"),
        ('PRINTLN("paren")', "paren\n"),
        ('PRINT("paren")', "paren"),
    ]
    for source, expected in cases:
        outcome = evaluate(source)
        expect_equal(outcome.python_exception, None, f"{source!r}: no exception")
        expect_equal(outcome.error, None, f"{source!r}: {outcome.describe()}")
        expect_equal(outcome.stdout, expected, f"{source!r}")


def _eprint_writes_to_stderr_only():
    original = sys.stderr
    sys.stderr = io.StringIO()
    try:
        outcome = evaluate('EPRINT("err")\nEPRINT(42)\nEPRINT([1, "a"])\nPRINT "out"')
        captured = sys.stderr.getvalue()
    finally:
        sys.stderr = original

    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "out", "EPRINT leaves stdout alone")
    expect_equal(captured, 'err\n42\n[1, "a"]\n', "EPRINT output on stderr")
    expect_in(
        "Incorrect argument count for 'EPRINT'",
        evaluate("EPRINT()").error or "",
        "arity",
    )


def _env_reads_environment_variables():
    os.environ["GLADLANG_ALL_BUILTINS_TEST"] = "value"
    try:
        with patched(Settings, ENV_ACCESS_ENABLED=True):
            outcome = evaluate(
                'PRINTLN ENV("GLADLANG_ALL_BUILTINS_TEST")\n'
                'PRINTLN ENV("GLADLANG_SURELY_UNSET_VARIABLE")\n'
                'PRINTLN ENV("GLADLANG_SURELY_UNSET_VARIABLE", "fallback")\n'
            )
            bad = evaluate("ENV(5)")

        with patched(Settings, ENV_ACCESS_ENABLED=False):
            disabled = evaluate('ENV("GLADLANG_ALL_BUILTINS_TEST")')
    finally:
        del os.environ["GLADLANG_ALL_BUILTINS_TEST"]

    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "value\nnull\nfallback\n", "ENV values")
    expect_in("Argument to ENV must be a String", bad.error or "", "ENV type check")
    expect_in("disabled", disabled.error or "", "ENV switch")


def _args_and_stdin_built_ins_read_their_inputs():
    with _script_arguments(("x", "y")):
        outcome = evaluate("PRINTLN ARGS()")

    expect_equal(outcome.stdout, '["x", "y"]\n', "ARGS")

    with _stdin(io.StringIO("first\nsecond\nthird\n")):
        outcome = evaluate("PRINTLN INPUT()\nPRINTLN READ_STDIN()")

    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "first\nsecond\nthird\n\n", "INPUT then READ_STDIN")

    with _stdin(io.StringIO("")):
        eof = evaluate("INPUT()")

    expect_equal(eof.python_exception, None, "INPUT at end of input: no exception")
    expect_true(eof.error is not None, "INPUT at end of input is an error")


def _exit_ends_the_program_with_the_given_code():
    for source, expected in (
        ("EXIT(3)", 3),
        ("EXIT(0)", 0),
        ("EXIT()", 0),
        ("EXIT(255)", 255),
    ):
        code = None
        try:
            evaluate(source)
        except SystemExit as exit_request:
            code = exit_request.code

        expect_equal(code, expected, f"{source} exit code")

    for source in ("EXIT(256)", "EXIT(-1)", 'EXIT("x")', "EXIT(1.5)"):
        try:
            outcome = evaluate(source)
        except SystemExit:
            raise AssertionError(f"{source} must not exit")

        expect_equal(outcome.python_exception, None, f"{source}: no exception")
        expect_true(outcome.error is not None, f"{source} is an error")

    survivor = None
    try:
        evaluate('TRY\n EXIT(4)\nCATCH e\n PRINT "caught"\nENDTRY')
    except SystemExit as exit_request:
        survivor = exit_request.code

    expect_equal(survivor, 4, "TRY/CATCH cannot stop EXIT")


def _time_built_ins_agree_with_each_other():
    before = time.time()
    outcome = evaluate(
        "PRINTLN TIME()\nPRINTLN TIME_SECONDS()\nPRINTLN TIME_MILLIS()\nPRINTLN TIME_NANOS()",
    )
    after = time.time()
    expect_equal(outcome.error, None, outcome.describe())
    seconds, whole_seconds, millis, nanos = outcome.stdout.split()
    expect_true(before - 1 <= float(seconds) <= after + 1, "TIME is the current time")
    expect_true(abs(int(whole_seconds) - float(seconds)) <= 2, "TIME_SECONDS")
    expect_true(abs(int(millis) / 1000 - float(seconds)) <= 2, "TIME_MILLIS")
    expect_true(abs(int(nanos) / 1e9 - float(seconds)) <= 2, "TIME_NANOS")
