"""Check list for the file and text built-ins."""

from .file_info_input_checks import _file_info_natives_reject_bad_input
from .file_info_limit_checks import (
    _file_info_natives_enforce_size_limits,
    _file_info_natives_follow_settings_switches,
)
from .file_info_native_checks import (
    _binary_data_round_trips_exactly,
    _file_info_round_trip,
    _write_bytes_accepts_integer_valued_numbers,
    _write_bytes_replaces_unless_appending,
    _written_byte_files_are_not_executable,
)
from .file_info_root_checks import (
    _file_info_natives_are_confined_to_the_root,
    _file_info_natives_refuse_symlinks,
)
from .file_limit_checks import (
    _file_natives_enforce_size_limits,
    _file_natives_follow_settings_switches,
    _written_files_are_not_executable,
)
from .file_native_checks import (
    _file_natives_are_confined_to_the_root,
    _file_natives_refuse_symlinks,
    _file_natives_reject_bad_files,
    _file_natives_reject_trailing_separator_on_files,
    _file_natives_round_trip,
)
from .native_text_checks import (
    _access_switches_follow_environment_variables,
    _attrs_lists_statics_before_methods,
    _builtin_lists_report_error_locations,
    _env_never_returns_surrogates,
    _file_natives_refuse_symlinks_mid_path,
    _list_dir_never_returns_surrogates,
)

FILE_NATIVE_CHECKS = [
    ("file_natives_round_trip", _file_natives_round_trip),
    ("file_natives_confined_to_root", _file_natives_are_confined_to_the_root),
    ("file_natives_refuse_symlinks", _file_natives_refuse_symlinks),
    ("file_natives_reject_bad_files", _file_natives_reject_bad_files),
    (
        "file_natives_reject_trailing_separator_on_files",
        _file_natives_reject_trailing_separator_on_files,
    ),
    ("file_natives_enforce_size_limits", _file_natives_enforce_size_limits),
    ("file_natives_follow_settings_switches", _file_natives_follow_settings_switches),
    ("written_files_are_not_executable", _written_files_are_not_executable),
    ("list_dir_never_returns_surrogates", _list_dir_never_returns_surrogates),
    ("env_never_returns_surrogates", _env_never_returns_surrogates),
    ("builtin_lists_report_error_locations", _builtin_lists_report_error_locations),
    ("attrs_lists_statics_before_methods", _attrs_lists_statics_before_methods),
    ("file_natives_refuse_symlinks_mid_path", _file_natives_refuse_symlinks_mid_path),
    (
        "access_switches_follow_environment_variables",
        _access_switches_follow_environment_variables,
    ),
    ("file_info_round_trip", _file_info_round_trip),
    ("binary_data_round_trips_exactly", _binary_data_round_trips_exactly),
    ("file_info_natives_confined_to_root", _file_info_natives_are_confined_to_the_root),
    ("file_info_natives_refuse_symlinks", _file_info_natives_refuse_symlinks),
    ("file_info_natives_reject_bad_input", _file_info_natives_reject_bad_input),
    (
        "write_bytes_accepts_integer_valued_numbers",
        _write_bytes_accepts_integer_valued_numbers,
    ),
    ("write_bytes_replaces_unless_appending", _write_bytes_replaces_unless_appending),
    ("file_info_natives_enforce_size_limits", _file_info_natives_enforce_size_limits),
    (
        "file_info_natives_follow_settings_switches",
        _file_info_natives_follow_settings_switches,
    ),
    ("written_byte_files_are_not_executable", _written_byte_files_are_not_executable),
]
