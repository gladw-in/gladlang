"""Visitor for unary operators: ++, --, -, NOT, bitwise NOT."""

import math

from gladlang.core.constants import (
    GL_BIT_NOT,
    GL_KEYWORD,
    GL_MINUS,
    GL_MINUSMINUS,
    GL_PLUSPLUS,
)
from gladlang.core.errors import RuntimeError
from gladlang.core.util.error_text import explain_unary, type_label
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class InterpreterUnaryOperator:
    def visit_UnaryOperatorNode(self, node, context):
        if node.operator_token.type in (GL_PLUSPLUS, GL_MINUSMINUS):
            return self._visit_pre_increment_decrement(node, context)

        result = RuntimeResult()

        value = result.register(self.visit(node.node, context))
        if result.error:
            return result

        value = value.copy()
        operand = value
        error = None

        if node.operator_token.type == GL_MINUS:
            if (
                isinstance(value, Number)
                and isinstance(value.value, float)
                and not math.isfinite(value.value)
            ):
                value = Number(-value.value).set_context(context)
            elif isinstance(value, Number):
                value, error = value.multed_by(Number(-1))
                if error:
                    error.position_start = node.position_start
                    error.position_end = node.position_end
                    error.context = context
            else:
                error = RuntimeError(
                    node.position_start,
                    node.position_end,
                    f"Cannot apply unary '-' to {type_label(value)} "
                    "(only numbers can be negated)",
                    context,
                )

        elif node.operator_token.matches(GL_KEYWORD, "NOT"):
            value, error = value.notted()
            if error:
                explain_unary(error, "NOT", operand, node)
                error.position_start = node.position_start
                error.position_end = node.position_end
                error.context = context
            else:
                value = (Number.true if value.is_true() else Number.false).copy()

        elif node.operator_token.type == GL_BIT_NOT:
            value, error = value.bitted_not()
            if error:
                explain_unary(error, "'~'", operand, node)
                error.position_start = node.position_start
                error.position_end = node.position_end
                error.context = context

        if error:
            return result.failure(error)

        return result.success(
            value.set_position(node.position_start, node.position_end)
        )
