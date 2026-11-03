"""Member suggestions – collect member names and suggest a close match for a missing one."""

import difflib

MISSING_MEMBER_MARKERS = ("has no attribute '", "has no member '", "has no case '")


def member_names(target):
    from gladlang.values.classes.class_ import Class
    from gladlang.values.classes.instance_ import Instance
    from gladlang.values.enums.enum import Enum

    names = set()
    owner = None

    if isinstance(target, Enum):
        names.update(target.elements_dictionary)
    elif isinstance(target, Instance):
        names.update(target.symbol_table.symbols)
        owner = target.class_reference
    elif isinstance(target, Class):
        owner = target

    if owner is not None:
        for current_class in owner.mro:
            names.update(getattr(current_class, "methods", None) or {})
            names.update(current_class.static_symbol_table.symbols)

    return {
        name for name in names if isinstance(name, str) and not name.startswith("_")
    }


def suggest_member(error, target, name):
    details = getattr(error, "details", None)
    if (
        not isinstance(details, str)
        or "did you mean" in details
        or not any(marker in details for marker in MISSING_MEMBER_MARKERS)
    ):
        return error

    close = difflib.get_close_matches(
        str(name), sorted(member_names(target)), n=1, cutoff=0.6
    )
    if close:
        error.details = f"{details} (did you mean '{close[0]}'?)"

    return error
