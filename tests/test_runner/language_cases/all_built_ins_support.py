"""Shared prelude and helpers for the all-built-ins checks."""

from gladlang.core.util.global_scope import get_fresh_global_scope
from gladlang.values.functions.built_in_function import BuiltInFunction

from .outcome import evaluate

PRELUDE = (
    "CLASS P\n"
    " FUNC P(a)\n"
    "  THIS.a = a\n"
    "  THIS.b = 2\n"
    " ENDFUNC\n"
    " FUNC hi()\n"
    "  RETURN 1\n"
    " ENDFUNC\n"
    "ENDCLASS\n"
    "LET p = NEW P(1)\n"
    "ENUM Color\n"
    " RED\n"
    " GREEN\n"
    "ENDENUM\n"
)

SPECIAL = frozenset({"ARGS", "ENV", "EPRINT", "EXIT", "INPUT", "READ_STDIN"})


def _built_in_names():
    symbols = get_fresh_global_scope().symbols
    return {
        name for name, value in symbols.items() if isinstance(value, BuiltInFunction)
    }


def _run(directory, source):
    return evaluate(PRELUDE + source, directory / "main.glad")
