"""Check list for the unit-level error sites and error snippets."""

from .error_site_checks import (
    _lexer_errors_are_reported,
    _parser_errors_are_reported,
    _runtime_limits_and_definitions_are_reported,
)
from .snippet_checks import (
    _control_characters_are_not_echoed,
    _crlf_sources_do_not_leak_carriage_returns,
    _end_of_input_errors_point_at_the_last_line,
    _every_traceback_frame_has_its_own_snippet,
    _lexer_errors_show_the_illegal_character,
    _long_lines_are_trimmed_around_the_error,
    _runtime_error_shows_the_failing_expression,
    _snippet_strips_indentation_and_tabs,
    _source_registry_is_bounded_and_deduplicated,
    _syntax_errors_show_the_offending_line,
)
from .unit_site_checks import (
    _base_function_cannot_be_executed,
    _deep_recursion_is_reported_as_an_error_not_a_crash,
    _input_size_limit_is_enforced,
    _instruction_budget_is_enforced,
)
from .unit_site_tree_checks import (
    _break_escaping_a_function_body_is_an_internal_error,
    _interpreter_rejects_malformed_trees_cleanly,
    _parser_entry_guards_reject_the_wrong_first_token,
)
from .unit_site_value_checks import _value_protocol_never_raises_for_any_type_pair

SITE_CHECKS = [
    ("unit_parser_entry_guards", _parser_entry_guards_reject_the_wrong_first_token),
    ("unit_interpreter_malformed_trees", _interpreter_rejects_malformed_trees_cleanly),
    ("unit_instruction_budget", _instruction_budget_is_enforced),
    ("unit_deep_recursion", _deep_recursion_is_reported_as_an_error_not_a_crash),
    ("unit_escaped_break", _break_escaping_a_function_body_is_an_internal_error),
    ("unit_input_size_limit", _input_size_limit_is_enforced),
    ("unit_base_function_execute", _base_function_cannot_be_executed),
    ("unit_value_protocol_sweep", _value_protocol_never_raises_for_any_type_pair),
    ("error_sites_lexer", _lexer_errors_are_reported),
    ("error_sites_parser", _parser_errors_are_reported),
    ("error_sites_runtime", _runtime_limits_and_definitions_are_reported),
    ("snippet_runtime_error", _runtime_error_shows_the_failing_expression),
    ("snippet_indentation", _snippet_strips_indentation_and_tabs),
    ("snippet_every_frame", _every_traceback_frame_has_its_own_snippet),
    ("snippet_syntax_error", _syntax_errors_show_the_offending_line),
    ("snippet_end_of_input", _end_of_input_errors_point_at_the_last_line),
    ("snippet_lexer_error", _lexer_errors_show_the_illegal_character),
    ("snippet_crlf_source", _crlf_sources_do_not_leak_carriage_returns),
    ("snippet_long_line", _long_lines_are_trimmed_around_the_error),
    ("snippet_control_characters", _control_characters_are_not_echoed),
    ("snippet_registry_bounds", _source_registry_is_bounded_and_deduplicated),
]
