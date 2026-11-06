"""Check list for REPL helpers."""

from .autoprint_checks import (
    _autoprint_hides_null_results,
    _autoprint_ignores_multi_line_input,
    _autoprint_prints_expressions,
    _autoprint_suppresses_statements,
    _autoprint_uses_str_of_value,
)
from .completion_checks import (
    _is_complete_cases,
    _strip_helpers,
    _unterminated_multiline_detection,
)
from .echo_checks import (
    _bare_variable_is_echoed,
    _indexing_is_echoed,
    _member_access_is_echoed,
    _value_returning_call_is_echoed,
)
from .session_errors import _syntax_error_points_at_the_typed_line
from .terminal_title_checks import _terminal_title

HELPER_CHECKS = [
    ("autoprint_prints_expressions", _autoprint_prints_expressions),
    ("autoprint_suppresses_statements", _autoprint_suppresses_statements),
    ("autoprint_ignores_multi_line_input", _autoprint_ignores_multi_line_input),
    ("autoprint_uses_str_of_value", _autoprint_uses_str_of_value),
    ("autoprint_hides_null_results", _autoprint_hides_null_results),
    ("strip_helpers", _strip_helpers),
    ("unterminated_multiline_detection", _unterminated_multiline_detection),
    ("is_complete_cases", _is_complete_cases),
    ("terminal_title", _terminal_title),
    (
        "syntax_error_points_at_the_typed_line",
        _syntax_error_points_at_the_typed_line,
    ),
    ("bare_variable_is_echoed", _bare_variable_is_echoed),
    ("indexing_is_echoed", _indexing_is_echoed),
    ("member_access_is_echoed", _member_access_is_echoed),
    ("value_returning_call_is_echoed", _value_returning_call_is_echoed),
]
