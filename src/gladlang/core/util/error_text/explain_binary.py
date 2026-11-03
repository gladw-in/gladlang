"""Binary operator errors – name the operator, both types, and a likely fix."""

from .constants import ILLEGAL_OPERATION
from .operators import (
    COMPARISON_TYPES,
    NULL_REJECTING_TYPES,
    operator_symbol,
    operator_type,
)
from .type_label import type_label

CONVERSION_HINT = "convert one side with STR(), INT() or FLOAT()"
NULL_HINT = "NULL is not a number; check for NULL before doing arithmetic"


def explain_binary(error, operator, left, right):
    if error is None or error.details != ILLEGAL_OPERATION:
        return error

    symbol = operator_symbol(operator)
    left_label = type_label(left)
    right_label = type_label(right)

    if operator_type(operator) in COMPARISON_TYPES:
        message = f"Cannot compare {left_label} and {right_label} with '{symbol}'"
    else:
        message = f"Cannot apply '{symbol}' to {left_label} and {right_label}"

    labels = {left_label, right_label}
    if (
        operator_type(operator) == "GL_PLUS"
        and "String" in labels
        and "Number" in labels
    ):
        message += f" ({CONVERSION_HINT})"

    if "NULL" in labels and operator_type(operator) in NULL_REJECTING_TYPES:
        message += f" ({NULL_HINT})"

    error.details = message
    return error


def null_left_operand_error(
    operator, left, right, position_start, position_end, context
):
    if (
        not getattr(left, "_is_null", False)
        or operator_type(operator) not in NULL_REJECTING_TYPES
    ):
        return None

    from gladlang.core.errors import RuntimeError

    error = RuntimeError(position_start, position_end, ILLEGAL_OPERATION, context)
    explain_binary(error, operator, left, right)
    return error
