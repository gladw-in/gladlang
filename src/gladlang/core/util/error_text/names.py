"""Undefined name errors – list visible names and suggest a close match."""

import difflib
from gladlang.core.util.settings import Settings


def visible_names(symbol_table):
    names = set()
    scope = symbol_table
    steps = 0

    while scope is not None and steps < Settings.MAX_SCOPE_LOOKUP_STEPS:
        names.update(scope.symbols)
        scope = scope.parent
        steps += 1

    return names


def undefined_name_message(name, symbol_table):
    message = f"'{name}' is not defined"
    if symbol_table is None:
        return message

    candidates = [
        candidate
        for candidate in visible_names(symbol_table)
        if candidate.isidentifier()
    ]
    close = difflib.get_close_matches(name, candidates, n=1, cutoff=0.6)

    if not close:
        lowered = {candidate.lower(): candidate for candidate in candidates}
        match = lowered.get(name.lower())
        close = [match] if match and match != name else []

    if close:
        message += f" (did you mean '{close[0]}'?)"

    return message
