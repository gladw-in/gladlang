"""Unit-site checks for parser guards and malformed trees."""

import os

from ..cli_support import expect_in, expect_true
from .unit_site_support import (
    _find,
    _interpreter_result,
    _parse,
    _replace_child,
    _tokens,
    _walk,
)


def _parser_entry_guards_reject_the_wrong_first_token():
    from gladlang.parser.parser import Parser

    entries = (
        ("class_definition", "Expected 'CLASS'"),
        ("new_instance", "Expected 'NEW'"),
        ("dict_expression", "Expected '{'"),
        ("list_expression", "Expected '['"),
        ("try_expression", "Expected 'TRY'"),
        ("enum_definition", "Expected 'ENUM'"),
        ("function_definition", "Expected 'FUNC'"),
        ("for_expression", "Expected 'FOR'"),
        ("while_expression", "Expected 'WHILE'"),
    )
    for method, fragment in entries:
        result = getattr(Parser(_tokens("x")), method)()
        expect_true(result.error is not None, f"{method} rejects a name token")
        expect_in(fragment, result.error.details, method)


def _interpreter_rejects_malformed_trees_cleanly():
    number = _find(_parse("5"), "NumberNode")

    tree = _parse("1 + 2")
    _find(tree, "BinaryOperatorNode").operator_token.type = "GL_BOGUS"
    result = _interpreter_result(tree)
    expect_in("Unsupported operator", result.error.details, "unsupported operator")

    tree = _parse("LET x = 1\nx++")
    _replace_child(_find(tree, "PostOperatorNode"), "VariableAccessNode", number)
    result = _interpreter_result(tree)
    expect_in(
        "Invalid target for increment/decrement",
        result.error.details,
        "post-increment target",
    )

    tree = _parse("LET x = 1\n++x")
    unary = next(
        item
        for item in _walk(tree)
        if type(item).__name__ == "UnaryOperatorNode"
        and getattr(item, "operator_token", None) is not None
        and item.operator_token.type == "GL_PLUSPLUS"
    )
    _replace_child(unary, "VariableAccessNode", number)
    result = _interpreter_result(tree)
    expect_in(
        "Invalid target for increment/decrement",
        result.error.details,
        "pre-increment target",
    )

    tree = _parse("PUBLIC x = 1")
    visibility = _find(tree, "VisibilityStatementNode")
    for key, value in list(vars(visibility).items()):
        if type(value).__name__ in ("VariableAssignNode", "MultiVariableAssignNode"):
            setattr(visibility, key, number)
    result = _interpreter_result(tree)
    expect_in(
        "Invalid visibility statement", result.error.details, "visibility statement"
    )

    from gladlang.interpreter.interpreter import Interpreter

    for source, node_class in (
        ("x", "VariableAccessNode"),
        ("LET y = 1", "VariableAssignNode"),
    ):
        node = _find(_parse(source), node_class)
        outcome = Interpreter(instruction_limit=None, module_root=os.getcwd()).visit(
            node, None
        )
        expect_in(
            "missing execution context",
            outcome.error.details,
            f"{node_class} without context",
        )


def _break_escaping_a_function_body_is_an_internal_error():
    from gladlang.interpreter.interpreter import Interpreter

    break_node = _find(_parse("WHILE 1\n  BREAK\nENDWHILE"), "BreakNode")
    sources = (
        "FUNC f()\n  WHILE 1\n    BREAK\n  ENDWHILE\nENDFUNC\nf()",
        "CLASS A\n  FUNC f()\n    WHILE 1\n      BREAK\n    ENDWHILE\n  ENDFUNC\nENDCLASS\nNEW A().f()",
    )
    for source in sources:
        tree = _parse(source)
        _replace_child(tree, "WhileNode", break_node)
        result = _interpreter_result(tree)
        expect_true(result.error is not None, "escaped BREAK is reported")
        expect_in(
            "BREAK/CONTINUE escaped a function body",
            result.error.details,
            "internal error",
        )
