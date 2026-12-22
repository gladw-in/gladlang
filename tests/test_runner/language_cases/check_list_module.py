"""Check list for operations on module values (none may crash the interpreter)."""

from .circular_import_checks import (
    _circular_named_import_names_the_cycle,
    _missing_export_is_not_reported_as_circular,
    _namespace_cycles_still_load,
)
from .global_module_checks import (
    _global_and_local_modules_do_not_share_a_cache_entry,
    _global_bare_name_resolves,
    _every_global_module_loads,
    _global_import_runs_through_the_interpreter,
    _global_local_file_wins,
    _global_lookup_is_off_without_a_global_root,
    _global_missing_folder_is_reported_as_not_found,
    _global_module_can_import_its_siblings,
    _global_module_cannot_leave_the_global_root,
    _global_module_key_prefix_is_recognised,
    _global_modules_ship_with_the_package,
    _global_not_used_for_relative_paths,
    _global_path_stays_inside_the_global_root,
    _global_symlink_escape_is_blocked,
    _locator_finds_the_checkout_folder,
    _locator_finds_the_folder_next_to_a_compiled_executable,
    _locator_finds_the_pip_data_folder,
    _locator_ignores_the_working_directory,
    _locator_ignores_unrelated_folders,
    _locator_prefers_the_override_over_everything,
    _locator_uses_the_environment_override,
)
from .folder_import_checks import FOLDER_IMPORT_CHECKS
from .known_issue_checks import _module_operation_must_not_crash
from .shared_helper_checks import (
    _check_reports_pass_and_fail,
    _helpers_keep_going_after_a_failure,
    _must_raise_prefix_reports_pass_and_fail,
    _must_raise_reports_pass_and_fail,
)

MODULE_CHECKS = [
    (
        "module_missing_member",
        _module_operation_must_not_crash("LET r = m.nothing"),
    ),
    (
        "module_member_assignment",
        _module_operation_must_not_crash("m.PI = 1"),
    ),
    (
        "module_new_member",
        _module_operation_must_not_crash("m.fresh = 1"),
    ),
    (
        "module_indexing",
        _module_operation_must_not_crash("LET r = m[0]"),
    ),
    (
        "module_equality",
        _module_operation_must_not_crash("LET r = m == m"),
    ),
    (
        "module_inequality",
        _module_operation_must_not_crash("LET r = m != 1"),
    ),
    (
        "module_identity",
        _module_operation_must_not_crash("LET r = m IS m"),
    ),
    (
        "module_logical_and",
        _module_operation_must_not_crash("LET r = m AND 1"),
    ),
    (
        "module_logical_not",
        _module_operation_must_not_crash("LET r = NOT m"),
    ),
    (
        "module_arithmetic",
        _module_operation_must_not_crash("LET r = m + 1"),
    ),
    (
        "module_ordering",
        _module_operation_must_not_crash("LET r = m < 1"),
    ),
    (
        "module_call",
        _module_operation_must_not_crash("LET r = m()"),
    ),
    (
        "module_unary_minus",
        _module_operation_must_not_crash("LET r = -m"),
    ),
    (
        "module_slice_copy",
        _module_operation_must_not_crash("LET r = [m][0:1]"),
    ),
    (
        "module_compound_member",
        _module_operation_must_not_crash("m.PI += 1"),
    ),
    (
        "module_instanceof_number_literal",
        _module_operation_must_not_crash("LET r = m INSTANCEOF 3"),
    ),
    ("circular_named_import", _circular_named_import_names_the_cycle),
    ("missing_export_not_circular", _missing_export_is_not_reported_as_circular),
    ("namespace_cycles_load", _namespace_cycles_still_load),
    ("global_modules_ship_with_the_package", _global_modules_ship_with_the_package),
    ("global_every_module_loads", _every_global_module_loads),
    ("global_locator_environment_override", _locator_uses_the_environment_override),
    ("global_locator_search_order", _locator_prefers_the_override_over_everything),
    (
        "global_locator_compiled_executable",
        _locator_finds_the_folder_next_to_a_compiled_executable,
    ),
    ("global_locator_ignores_cwd", _locator_ignores_the_working_directory),
    ("global_locator_pip_data_folder", _locator_finds_the_pip_data_folder),
    ("global_locator_checkout_folder", _locator_finds_the_checkout_folder),
    ("global_locator_ignores_unrelated", _locator_ignores_unrelated_folders),
    ("global_module_key_prefix", _global_module_key_prefix_is_recognised),
    ("global_bare_name_resolves", _global_bare_name_resolves),
    ("global_lookup_needs_a_global_root", _global_lookup_is_off_without_a_global_root),
    ("global_local_file_wins", _global_local_file_wins),
    ("global_not_used_for_relative_paths", _global_not_used_for_relative_paths),
    ("global_path_stays_inside_root", _global_path_stays_inside_the_global_root),
    ("global_symlink_escape_blocked", _global_symlink_escape_is_blocked),
    ("global_import_through_interpreter", _global_import_runs_through_the_interpreter),
    ("global_module_imports_siblings", _global_module_can_import_its_siblings),
    ("global_module_confined_to_root", _global_module_cannot_leave_the_global_root),
    (
        "global_and_local_cache_are_separate",
        _global_and_local_modules_do_not_share_a_cache_entry,
    ),
    (
        "global_missing_folder_not_found",
        _global_missing_folder_is_reported_as_not_found,
    ),
    ("shared_check_helper", _check_reports_pass_and_fail),
    ("shared_must_raise_helper", _must_raise_reports_pass_and_fail),
    ("shared_must_raise_prefix_helper", _must_raise_prefix_reports_pass_and_fail),
    ("shared_helpers_keep_going", _helpers_keep_going_after_a_failure),
]

MODULE_CHECKS += FOLDER_IMPORT_CHECKS
