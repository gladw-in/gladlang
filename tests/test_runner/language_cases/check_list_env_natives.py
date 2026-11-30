"""Check list for the environment built-ins and per-built-in edge cases."""

from .all_built_ins_checks import (
    _every_built_in_has_a_check,
    _every_built_in_rejects_the_wrong_number_of_arguments,
    _every_built_in_works_and_fails_cleanly,
)
from .all_built_ins_process_checks import (
    _args_and_stdin_built_ins_read_their_inputs,
    _env_reads_environment_variables,
    _eprint_writes_to_stderr_only,
    _exit_ends_the_program_with_the_given_code,
    _print_statements_write_to_stdout,
    _time_built_ins_agree_with_each_other,
)
from .edge_case_checks import (
    _built_ins_keep_working_after_a_caught_error,
    _failure_edge_cases_report_clear_errors,
    _list_and_dict_built_ins_work_in_place_for_every_alias,
    _printf_and_sprintf_agree_on_every_edge,
    _random_built_ins_cover_their_whole_range,
    _success_edge_cases_produce_the_expected_output,
)
from .edge_case_process_checks import (
    _env_edge_cases,
    _eprint_edge_cases,
    _exit_edge_cases,
    _stdin_edge_cases,
)
from .io_native_checks import (
    _args_is_empty_without_arguments,
    _args_never_returns_surrogates,
    _args_rejects_arguments,
    _args_returns_a_fresh_list_each_call,
    _args_returns_the_script_arguments,
    _read_stdin_enforces_the_size_limit,
    _read_stdin_keeps_text_exactly,
    _read_stdin_never_returns_surrogates,
    _read_stdin_reads_everything_that_is_left,
    _read_stdin_rejects_arguments,
    _read_stdin_reports_read_failures,
    _read_stdin_returns_an_empty_string_at_the_end,
)
from .robustness_checks import (
    _built_ins_never_raise_python_exceptions,
    _operators_never_raise_python_exceptions,
)

ENV_NATIVE_CHECKS = [
    ("args_returns_the_script_arguments", _args_returns_the_script_arguments),
    ("args_is_empty_without_arguments", _args_is_empty_without_arguments),
    ("args_returns_a_fresh_list_each_call", _args_returns_a_fresh_list_each_call),
    ("args_never_returns_surrogates", _args_never_returns_surrogates),
    ("args_rejects_arguments", _args_rejects_arguments),
    (
        "read_stdin_reads_everything_that_is_left",
        _read_stdin_reads_everything_that_is_left,
    ),
    ("read_stdin_empty_at_end", _read_stdin_returns_an_empty_string_at_the_end),
    ("read_stdin_keeps_text_exactly", _read_stdin_keeps_text_exactly),
    ("read_stdin_enforces_the_size_limit", _read_stdin_enforces_the_size_limit),
    ("read_stdin_never_returns_surrogates", _read_stdin_never_returns_surrogates),
    ("read_stdin_reports_read_failures", _read_stdin_reports_read_failures),
    ("read_stdin_rejects_arguments", _read_stdin_rejects_arguments),
    ("every_built_in_has_a_check", _every_built_in_has_a_check),
    (
        "success_edge_cases_produce_the_expected_output",
        _success_edge_cases_produce_the_expected_output,
    ),
    (
        "failure_edge_cases_report_clear_errors",
        _failure_edge_cases_report_clear_errors,
    ),
    (
        "printf_and_sprintf_agree_on_every_edge",
        _printf_and_sprintf_agree_on_every_edge,
    ),
    (
        "random_built_ins_cover_their_whole_range",
        _random_built_ins_cover_their_whole_range,
    ),
    ("stdin_edge_cases", _stdin_edge_cases),
    ("eprint_edge_cases", _eprint_edge_cases),
    ("exit_edge_cases", _exit_edge_cases),
    ("env_edge_cases", _env_edge_cases),
    (
        "in_place_built_ins_work_through_every_alias",
        _list_and_dict_built_ins_work_in_place_for_every_alias,
    ),
    (
        "built_ins_keep_working_after_a_caught_error",
        _built_ins_keep_working_after_a_caught_error,
    ),
    ("every_built_in_works_and_fails_cleanly", _every_built_in_works_and_fails_cleanly),
    (
        "every_built_in_rejects_the_wrong_number_of_arguments",
        _every_built_in_rejects_the_wrong_number_of_arguments,
    ),
    ("print_statements_write_to_stdout", _print_statements_write_to_stdout),
    ("eprint_writes_to_stderr_only", _eprint_writes_to_stderr_only),
    ("env_reads_environment_variables", _env_reads_environment_variables),
    (
        "args_and_stdin_built_ins_read_their_inputs",
        _args_and_stdin_built_ins_read_their_inputs,
    ),
    (
        "exit_ends_the_program_with_the_given_code",
        _exit_ends_the_program_with_the_given_code,
    ),
    ("time_built_ins_agree_with_each_other", _time_built_ins_agree_with_each_other),
    (
        "built_ins_never_raise_python_exceptions",
        _built_ins_never_raise_python_exceptions,
    ),
    (
        "operators_never_raise_python_exceptions",
        _operators_never_raise_python_exceptions,
    ),
]
