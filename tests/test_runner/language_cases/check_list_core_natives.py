"""Check list for APPLY, EVAL, SPRINTF, non-finite numbers, and time."""

from .apply_native_checks import (
    _apply_calls_every_kind_of_function,
    _apply_keeps_the_callee_traceback,
    _apply_recursion_is_limited,
    _apply_rejects_bad_calls,
    _class_name_reports_the_class,
)
from .eval_limit_checks import (
    _eval_depth_is_released_after_each_call,
    _eval_enforces_its_limits,
)
from .eval_native_checks import (
    _eval_reports_runtime_errors,
    _eval_reports_syntax_errors,
    _eval_returns_the_last_value,
    _eval_runs_in_a_child_scope,
)
from .nonfinite_constant_checks import (
    _division_rejects_not_a_number_results,
    _nonfinite_constants_behave,
)
from .nonfinite_value_checks import _nonfinite_values_never_reach_python
from .output_native_checks import (
    _flush_writes_output_and_reports_failures,
    _sprintf_errors_name_the_function,
    _sprintf_matches_printf,
)
from .strftime_native_checks import (
    _strftime_accepts_every_portable_directive,
    _strftime_agrees_with_local_time,
    _strftime_enforces_its_limits,
    _strftime_matches_the_system_clock,
)
from .time_native_checks import (
    _local_time_matches_the_system_clock,
    _local_time_returns_a_usable_dict,
    _monotonic_never_goes_backwards,
    _time_functions_reject_bad_arguments,
)

CORE_NATIVE_CHECKS = [
    ("apply_calls_every_kind_of_function", _apply_calls_every_kind_of_function),
    ("apply_rejects_bad_calls", _apply_rejects_bad_calls),
    ("apply_keeps_the_callee_traceback", _apply_keeps_the_callee_traceback),
    ("apply_recursion_is_limited", _apply_recursion_is_limited),
    ("class_name_reports_the_class", _class_name_reports_the_class),
    ("sprintf_matches_printf", _sprintf_matches_printf),
    ("sprintf_errors_name_the_function", _sprintf_errors_name_the_function),
    ("eval_returns_the_last_value", _eval_returns_the_last_value),
    ("eval_runs_in_a_child_scope", _eval_runs_in_a_child_scope),
    ("eval_reports_syntax_errors", _eval_reports_syntax_errors),
    ("eval_reports_runtime_errors", _eval_reports_runtime_errors),
    ("eval_enforces_its_limits", _eval_enforces_its_limits),
    ("eval_depth_is_released_after_each_call", _eval_depth_is_released_after_each_call),
    ("nonfinite_constants_behave", _nonfinite_constants_behave),
    ("nonfinite_values_never_reach_python", _nonfinite_values_never_reach_python),
    ("division_rejects_not_a_number_results", _division_rejects_not_a_number_results),
    (
        "flush_writes_output_and_reports_failures",
        _flush_writes_output_and_reports_failures,
    ),
    ("local_time_matches_the_system_clock", _local_time_matches_the_system_clock),
    ("local_time_returns_a_usable_dict", _local_time_returns_a_usable_dict),
    ("strftime_matches_the_system_clock", _strftime_matches_the_system_clock),
    (
        "strftime_accepts_every_portable_directive",
        _strftime_accepts_every_portable_directive,
    ),
    ("strftime_agrees_with_local_time", _strftime_agrees_with_local_time),
    ("time_functions_reject_bad_arguments", _time_functions_reject_bad_arguments),
    ("strftime_enforces_its_limits", _strftime_enforces_its_limits),
    ("monotonic_never_goes_backwards", _monotonic_never_goes_backwards),
]
