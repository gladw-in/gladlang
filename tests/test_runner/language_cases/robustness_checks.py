"""Randomized robustness checks: no built-in or operator may raise a Python exception."""

import io
import random
import sys

from gladlang.core.util.global_scope import get_fresh_global_scope
from gladlang.values.functions.built_in_function import BuiltInFunction

from ..cli_support import expect_equal, temporary_directory
from .outcome import evaluate

SEED = 20261114
SKIPPED_BUILT_INS = frozenset({"EXIT", "DELAY"})

PRELUDE = (
    "FUNC f(a)\n RETURN a\nENDFUNC\n"
    "CLASS Box\n FUNC Box()\n ENDFUNC\nENDCLASS\n"
    "LET box = NEW Box()\n"
)

ARGUMENT_POOL = [
    "0",
    "1",
    "-1",
    "2.5",
    "255",
    "256",
    "1e300",
    "INFINITY",
    "-INFINITY",
    "NAN",
    "10 ** 30",
    "NULL",
    "TRUE",
    "FALSE",
    '""',
    '"x"',
    '"a/b"',
    '"../x"',
    '"."',
    '"%s"',
    '"%d %f"',
    '"1 + 1"',
    '"("',
    '"%Y"',
    "[]",
    "[1, 2, 3]",
    "[INFINITY, NAN]",
    "[256]",
    '[1, "a"]',
    "{}",
    '{"a": 1}',
    "f",
    "LEN",
    "box",
    "Box",
    '"\u00e9\u65e5\u672c\U0001f600"',
    '"x" * 100',
]

OPERAND_POOL = [
    "0",
    "1",
    "-3",
    "2.5",
    "10 ** 30",
    "1e300",
    "INFINITY",
    "-INFINITY",
    "NAN",
    "NULL",
    "TRUE",
    '"x"',
    "[1]",
    '{"a": 1}',
    "f",
    "box",
]

BINARY_OPERATORS = [
    "+",
    "-",
    "*",
    "/",
    "//",
    "%",
    "**",
    "<<",
    ">>",
    "&",
    "|",
    "^",
    "==",
    "!=",
    "<",
    ">",
    "<=",
    ">=",
    "AND",
    "OR",
    "IS",
]

UNARY_OPERATORS = ["-", "+", "NOT ", "~"]


def _built_in_names():
    symbols = get_fresh_global_scope().symbols
    return sorted(
        name
        for name, value in symbols.items()
        if isinstance(value, BuiltInFunction) and name not in SKIPPED_BUILT_INS
    )


def _guarded(statements):
    return PRELUDE + "".join(
        f"TRY\n {statement}\nCATCH e\nENDTRY\n" for statement in statements
    )


def _evaluate_quietly(source, entry_path):
    original_stdin = sys.stdin
    original_stderr = sys.stderr
    sys.stdin = io.StringIO("line\n" * 5000)
    sys.stderr = io.StringIO()
    try:
        return evaluate(source, entry_path)
    finally:
        sys.stdin = original_stdin
        sys.stderr = original_stderr


def _calls_for(name, generator):
    calls = [f"{name}()"]
    calls += [f"{name}({argument})" for argument in ARGUMENT_POOL]
    for count, samples in ((2, 250), (3, 250), (4, 60)):
        for _ in range(samples):
            arguments = ", ".join(generator.choice(ARGUMENT_POOL) for _ in range(count))
            calls.append(f"{name}({arguments})")

    return calls


def _built_ins_never_raise_python_exceptions():
    generator = random.Random(SEED)
    problems = []
    for name in _built_in_names():
        with temporary_directory() as directory:
            outcome = _evaluate_quietly(
                _guarded(_calls_for(name, generator)), directory / "main.glad"
            )

        if outcome.python_exception:
            problems.append(f"{name}: {outcome.python_exception}")
        elif outcome.error:
            problems.append(f"{name}: uncaught error {outcome.first_line}")

    expect_equal(problems, [], "built-ins that raised Python exceptions")


def _operators_never_raise_python_exceptions():
    statements = []
    for operator in BINARY_OPERATORS:
        for left in OPERAND_POOL:
            for right in OPERAND_POOL:
                statements.append(f"({left}) {operator} ({right})")

    for operator in UNARY_OPERATORS:
        for operand in OPERAND_POOL:
            statements.append(f"{operator}({operand})")

    with temporary_directory() as directory:
        outcome = _evaluate_quietly(_guarded(statements), directory / "main.glad")

    expect_equal(outcome.python_exception, None, "operators: no Python exception")
    expect_equal(outcome.error, None, f"operators: {outcome.describe()}")
