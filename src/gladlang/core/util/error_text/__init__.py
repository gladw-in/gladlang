"""Error text helpers – turn vague runtime errors into messages that name the operator, the types, and likely fixes."""

from .constants import ILLEGAL_OPERATION, PRIMITIVE_LABELS
from .explain_attribute import explain_attribute
from .explain_binary import (
    CONVERSION_HINT,
    NULL_HINT,
    explain_binary,
    null_left_operand_error,
)
from .explain_call import explain_call
from .explain_index import explain_index
from .explain_unary import explain_unary
from .length_text import length_text
from .members import MISSING_MEMBER_MARKERS, member_names, suggest_member
from .modules import circular_import_message, missing_export_message
from .names import undefined_name_message, visible_names
from .operators import (
    COMPARISON_TYPES,
    NULL_REJECTING_TYPES,
    OPERATOR_SYMBOLS,
    operator_symbol,
)
from .tokens import TOKEN_WORDS, add_found_token, describe_token
from .type_label import type_label
from .visibility import method_visibility_message

__all__ = [
    "ILLEGAL_OPERATION",
    "PRIMITIVE_LABELS",
    "CONVERSION_HINT",
    "NULL_HINT",
    "COMPARISON_TYPES",
    "NULL_REJECTING_TYPES",
    "OPERATOR_SYMBOLS",
    "TOKEN_WORDS",
    "MISSING_MEMBER_MARKERS",
    "type_label",
    "length_text",
    "operator_symbol",
    "explain_binary",
    "null_left_operand_error",
    "explain_unary",
    "explain_call",
    "explain_attribute",
    "explain_index",
    "visible_names",
    "undefined_name_message",
    "describe_token",
    "add_found_token",
    "circular_import_message",
    "missing_export_message",
    "member_names",
    "suggest_member",
    "method_visibility_message",
]
