"""Checks for the EVAL limits."""

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal, expect_in
from .core_native_support import _expect_error, _expect_output, _nested_eval
from .outcome import evaluate, patched


def _eval_enforces_its_limits():
    with patched(Settings, MAX_SOURCE_BYTES=10):
        _expect_error('EVAL("1 + 1 + 1 + 1")', "EVAL source exceeds maximum", "size")
        _expect_output('PRINT EVAL("1 + 1")', "2", "source at the limit")

    with patched(Settings, MAX_EVAL_DEPTH=2):
        _expect_output("PRINT " + _nested_eval(2), "1", "two levels are allowed")
        _expect_error(
            _nested_eval(3),
            "EVAL nesting exceeds the maximum depth (2)",
            "three levels",
        )

    recursive = evaluate('FUNC loop()\n RETURN EVAL("loop()")\nENDFUNC\nloop()')
    expect_equal(recursive.python_exception, None, "no Python exception")
    expect_in(
        f"EVAL nesting exceeds the maximum depth ({Settings.MAX_EVAL_DEPTH})",
        recursive.error or "",
        "recursion through EVAL",
    )

    deep = evaluate('EVAL("(" * 1000 + "1" + ")" * 1000)')
    expect_equal(deep.python_exception, None, "no Python exception for deep nesting")


def _eval_depth_is_released_after_each_call():
    with patched(Settings, MAX_EVAL_DEPTH=2):
        source = (
            "LET total = 0\n"
            "FOR (LET i = 0; i < 20; i++)\n"
            ' total += EVAL("1")\n'
            "ENDFOR\n"
            "PRINT total"
        )
        _expect_output(source, "20", "sequential calls do not accumulate")
        failing = (
            "FOR (LET i = 0; i < 5; i++)\n"
            " TRY\n"
            '  EVAL("1 / 0")\n'
            " CATCH e\n"
            " ENDTRY\n"
            "ENDFOR\n"
            'PRINT EVAL("7")'
        )
        _expect_output(failing, "7", "failed calls do not accumulate")
