"""Attribute errors – name the attribute, the target type, and a close member name."""

from .anchor import anchor_error
from .constants import ILLEGAL_OPERATION, PRIMITIVE_LABELS
from .members import suggest_member
from .type_label import type_label
from gladlang.core.util.settings import Settings


def explain_attribute(error, target, name, writing=False, node=None):
    suggest_member(error, target, name)
    if error is not None and error.details == ILLEGAL_OPERATION:
        anchor_error(error, node)
        action = "set" if writing else "read"
        preposition = "on" if writing else "of"
        label = type_label(target)
        message = f"Cannot {action} attribute '{str(name)[: Settings.MAX_ERROR_NAME_DISPLAY]}' {preposition} {label}"
        if label in PRIMITIVE_LABELS:
            message += " (only instances, classes and enums have attributes)"

        error.details = message

    return error
