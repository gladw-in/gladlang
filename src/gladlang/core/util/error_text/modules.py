"""Module errors – circular imports and missing exports."""

import difflib
from gladlang.core.util.settings import Settings


def circular_import_message(module_name, name, chain):
    message = (
        f"Circular import: module '{module_name}' is still loading, "
        f"so it has not exported '{str(name)[: Settings.MAX_ERROR_NAME_DISPLAY]}' yet"
    )
    if module_name in chain:
        cycle = chain[chain.index(module_name) :] + [module_name]
        message += f" (import cycle: {' -> '.join(cycle)})"

    return message


def missing_export_message(module_name, name, exports):
    message = f"Module '{module_name}' has no export '{str(name)[: Settings.MAX_ERROR_NAME_DISPLAY]}'"
    names = sorted(str(export) for export in exports)

    close = difflib.get_close_matches(str(name), names, n=1, cutoff=0.6)
    if close:
        message += f" (did you mean '{close[0]}'?)"
    elif names:
        shown = ", ".join(names[: Settings.MAX_NAMES_SHOWN]) + (
            ", ..." if len(names) > Settings.MAX_NAMES_SHOWN else ""
        )
        message += f" (available: {shown})"
    else:
        message += " (the module exports nothing)"

    return message
