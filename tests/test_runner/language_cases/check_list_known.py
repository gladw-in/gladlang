"""Check list for known issues."""

from .known_issue_checks import (
    _bare_println_on_its_own_line,
    _empty_interpolation_is_a_syntax_error,
    _instanceof_message_does_not_blame_a_valid_right_operand,
    _missing_file_outside_the_root_gives_the_same_error,
    _null_on_the_left_is_guarded_like_on_the_right,
    _type_survives_copy_with_equality,
)

KNOWN_CHECKS = [
    (
        "type_survives_copy_with_equality",
        _type_survives_copy_with_equality,
    ),
    (
        "instanceof_message_for_type_operand",
        _instanceof_message_does_not_blame_a_valid_right_operand,
    ),
    (
        "bare_println_on_its_own_line",
        _bare_println_on_its_own_line,
    ),
    (
        "empty_interpolation",
        _empty_interpolation_is_a_syntax_error,
    ),
    (
        "missing_file_outside_root_gives_the_same_error",
        _missing_file_outside_the_root_gives_the_same_error,
    ),
    (
        "null_left_operand_arithmetic",
        _null_on_the_left_is_guarded_like_on_the_right,
    ),
]
