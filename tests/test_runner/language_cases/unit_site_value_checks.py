"""Unit-site check that sweeps the value protocol over every type pair."""

import io
import itertools
import os
import sys

from ..cli_support import expect_equal, expect_in, expect_true
from .unit_site_value_data import BINARY, PRELUDE, UNARY


def _value_protocol_never_raises_for_any_type_pair():
    from gladlang.core.errors import Position
    from gladlang.core.util.global_scope import get_fresh_global_scope
    from gladlang.core.util.runner import run
    from gladlang.lexer.token import Token
    from gladlang.runtime.context import Context

    context = Context("<sweep>")
    context.symbol_table = get_fresh_global_scope()
    original = sys.stdout
    sys.stdout = io.StringIO()
    try:
        _, error = run("<sweep>", PRELUDE, context)
    finally:
        sys.stdout = original
    expect_equal(error, None, "prelude runs")

    names = "n f1 nul s l d fn cls inst en member ty bm".split()
    values = {name: context.symbol_table.get(name) for name in names}
    expect_true(
        all(value is not None for value in values.values()), "every sample value exists"
    )

    position = Position(0, 0, 0, "<sweep>")
    token = Token(
        "GL_IDENTIFIER", "nope", position_start=position, position_end=position
    )
    failures = []

    def attempt(label, function, *args):
        try:
            function(*args)
        except BaseException as exception:
            failures.append(
                f"{label}: {type(exception).__name__}: {str(exception)[:60]}"
            )

    for (left_name, left), (right_name, right) in itertools.product(
        values.items(), repeat=2
    ):
        for method in BINARY:
            function = getattr(left, method, None)
            if function is not None:
                attempt(f"{left_name}.{method}({right_name})", function, right)
    for name, value in values.items():
        for method in UNARY:
            function = getattr(value, method, None)
            if function is not None:
                attempt(f"{name}.{method}()", function)
        for index_name, index in values.items():
            for method, args in (
                ("get_element_at", (index,)),
                ("set_element_at", (index, index)),
            ):
                function = getattr(value, method, None)
                if function is not None:
                    attempt(f"{name}.{method}({index_name})", function, *args)
        for method, args in (
            ("get_attribute", (token,)),
            ("set_attribute", (token, values["n"])),
        ):
            function = getattr(value, method, None)
            if function is not None:
                attempt(f"{name}.{method}", function, *args)

    from gladlang.interpreter.interpreter import Interpreter
    from gladlang.values.primitives.number import Number

    interpreter = Interpreter(instruction_limit=None, module_root=os.getcwd())
    sys.stdout = io.StringIO()
    try:
        for name, value in values.items():
            attempt(f"{name}.execute", value.execute, [], interpreter, context)

        expect_in(
            "Illegal operation",
            Number(1).illegal_operation().details,
            "Number.illegal_operation",
        )
    finally:
        sys.stdout = original

    expect_equal(failures, [], "no protocol call raised a Python exception")
