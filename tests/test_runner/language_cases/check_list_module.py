"""Check list for operations on module values (none may crash the interpreter)."""

from .circular_import_checks import (
    _circular_named_import_names_the_cycle,
    _missing_export_is_not_reported_as_circular,
    _namespace_cycles_still_load,
)
from .known_issue_checks import _module_operation_must_not_crash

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
]
