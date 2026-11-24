"""Helpers that tokenize, parse, and walk trees for the unit-site checks."""

import os

from ..cli_support import expect_equal


def _tokens(source):
    from gladlang.lexer.lexer import Lexer

    tokens, error = Lexer("<unit>", source).make_tokens()
    expect_equal(error, None, f"{source!r} lexes")
    return tokens


def _parse(source):
    from gladlang.parser.parser import Parser

    ast = Parser(_tokens(source)).parse()
    expect_equal(ast.error, None, f"{source!r} parses")
    return ast.node


def _walk(node, seen=None):
    seen = set() if seen is None else seen
    if id(node) in seen:
        return
    seen.add(id(node))
    yield node
    values = []
    if hasattr(node, "__dict__"):
        values = list(vars(node).values())
    elif isinstance(node, (list, tuple)):
        values = list(node)
    for value in values:
        if isinstance(value, (list, tuple)) or hasattr(value, "__dict__"):
            yield from _walk(value, seen)


def _find(node, class_name):
    for item in _walk(node):
        if type(item).__name__ == class_name:
            return item
    raise AssertionError(f"no {class_name} in the tree")


def _replace_child(root, old_class_name, replacement):
    for item in _walk(root):
        if not hasattr(item, "__dict__"):
            continue
        for key, value in list(vars(item).items()):
            if type(value).__name__ == old_class_name:
                setattr(item, key, replacement)
                return
            if isinstance(value, list):
                for index, element in enumerate(value):
                    if type(element).__name__ == old_class_name:
                        value[index] = replacement
                        return
    raise AssertionError(f"no {old_class_name} child to replace")


def _interpreter_result(node, context=None, limit=None):
    from gladlang.core.util.global_scope import get_fresh_global_scope
    from gladlang.interpreter.interpreter import Interpreter
    from gladlang.runtime.context import Context

    interpreter = Interpreter(instruction_limit=limit, module_root=os.getcwd())
    if context is None:
        context = Context("<unit>")
        context.symbol_table = get_fresh_global_scope()
    return interpreter.visit(node, context)
