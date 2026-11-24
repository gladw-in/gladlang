"""Direct unit checks for error paths that no GladLang source can reach.

Some guards sit behind a dispatcher that has already validated its input (for example a parser
entry point that is only called after its first token matched). These checks call them directly,
and sweep every value-protocol method over every pair of value types to prove that none of them
can raise a Python exception.
"""

import io
import os
import sys

from ..cli_support import expect_in, expect_true, temporary_directory


def _instruction_budget_is_enforced():
    from gladlang.core.util.runner import run

    _, error = run(
        "<unit>",
        "LET i = 0\nWHILE i < 100000\n  i = i + 1\nENDWHILE",
        instruction_limit=50,
    )
    expect_true(error is not None, "budget error raised")
    expect_in("Instruction budget exceeded", error.details, "message")


def _input_size_limit_is_enforced():
    from gladlang.core.util.settings import Settings

    from .outcome import evaluate

    saved_limit = Settings.MAX_STRING_SIZE
    saved_stdin = sys.stdin
    try:
        Settings.MAX_STRING_SIZE = 3
        sys.stdin = io.StringIO("abcdef\n")
        with temporary_directory() as directory:
            outcome = evaluate("PRINTLN INPUT()", directory / "main.glad")
    finally:
        Settings.MAX_STRING_SIZE = saved_limit
        sys.stdin = saved_stdin

    expect_in(
        "INPUT exceeds maximum allowed size", outcome.error or "", "INPUT size limit"
    )


def _base_function_cannot_be_executed():
    from gladlang.values.functions.base_function import BaseFunction

    function = BaseFunction("abstract")
    result = function.execute([], None, None)
    error = result.error if hasattr(result, "error") else result[1]
    expect_in("BaseFunction cannot be executed", error.details, "abstract execute")


class _RecursionLimit:
    def __init__(self, limit):
        self.limit = limit

    def __enter__(self):
        self.saved = sys.getrecursionlimit()
        sys.setrecursionlimit(self.limit)

    def __exit__(self, *exc):
        sys.setrecursionlimit(self.saved)


def _real_run(source, directory=None, limit=None):
    from gladlang.core.util.runner import run

    original = sys.stdout
    sys.stdout = io.StringIO()
    try:
        _, error = run(
            "<unit>",
            source,
            instruction_limit=limit,
            module_root=str(directory) if directory is not None else os.getcwd(),
        )
    finally:
        sys.stdout = original
    return error


def _deep_recursion_is_reported_as_an_error_not_a_crash():
    nested = "PRINTLN " + "[" * 40 + "1" + "]" * 40
    with _RecursionLimit(250):
        error = _real_run(nested)
        expect_true(error is not None, "deep nesting is rejected")
        expect_in("Expression too complex", error.details, "parse recursion")

        error = _real_run('PRINTLN EVAL("' + "[" * 40 + "1" + "]" * 40 + '")')
        expect_in("EVAL: expression too complex", error.details, "EVAL parse recursion")

        recursive = 'FUNC f(n)\n  RETURN EVAL("f(" + STR(n + 1) + ")")\nENDFUNC\nf(0)'
        error = _real_run(recursive)
        expect_true(error is not None, "recursive EVAL is stopped")

        with temporary_directory() as directory:
            (directory / "m.glad").write_text(
                "EXPORT LET x = " + "[" * 40 + "1" + "]" * 40 + "\n", encoding="utf-8"
            )
            error = _real_run('IMPORT x FROM "./m.glad"', directory)
            expect_in("expression too complex", error.details, "module parse recursion")

            (directory / "r.glad").write_text(
                "FUNC f(n)\n  RETURN 1 + f(n + 1)\nENDFUNC\nEXPORT LET x = f(0)\n",
                encoding="utf-8",
            )
            error = _real_run('IMPORT x FROM "./r.glad"', directory)
            expect_true(
                error is not None, "runaway recursion inside a module is stopped"
            )
