"""Index errors – name the target type and what supports [ ]."""

from .anchor import anchor_error
from .constants import ILLEGAL_OPERATION, PRIMITIVE_LABELS
from .type_label import type_label


def explain_index(error, target, index, writing=False, node=None):
    if error is not None and error.details == ILLEGAL_OPERATION:
        anchor_error(error, node)
        label = type_label(target)
        if writing and label == "String":
            error.details = (
                "Cannot assign to a character of a String "
                "(strings are immutable; build a new string instead)"
            )
        else:
            action = "assign by index to" if writing else "index into"
            error.details = f"Cannot {action} {label}"
            if label in PRIMITIVE_LABELS:
                error.details += " (only strings, lists and dicts support [ ])"

    return error
