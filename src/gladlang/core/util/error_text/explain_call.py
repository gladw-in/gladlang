"""Call errors – say what was called and what can be called."""

from .anchor import anchor_error
from .constants import ILLEGAL_OPERATION
from .type_label import type_label


def explain_call(error, callee, node=None):
    if error is not None and error.details == ILLEGAL_OPERATION:
        anchor_error(error, node)
        error.details = (
            f"Cannot call {type_label(callee)} "
            "(only functions, methods and classes can be called)"
        )

    return error
