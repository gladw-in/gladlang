"""Unary operator errors – name the operator and the operand type."""

from .anchor import anchor_error
from .constants import ILLEGAL_OPERATION
from .type_label import type_label


def explain_unary(error, symbol, value, node=None):
    if error is not None and error.details == ILLEGAL_OPERATION:
        error.details = f"Cannot apply {symbol} to {type_label(value)}"
        anchor_error(error, node)

    return error
