"""Shared prelude and runner for the edge-case checks."""

from ..cli_support import temporary_directory
from .outcome import evaluate

PRELUDE = (
    "CLASS Base\n"
    " FUNC Base()\n"
    "  THIS.x = 1\n"
    " ENDFUNC\n"
    " FUNC who()\n"
    '  RETURN "base"\n'
    " ENDFUNC\n"
    "ENDCLASS\n"
    "CLASS Kid INHERITS Base\n"
    " FUNC Kid()\n"
    "  SUPER()\n"
    "  THIS.y = 2\n"
    "  FINAL THIS.id = 7\n"
    " ENDFUNC\n"
    ' STATIC FINAL tag = "t"\n'
    " STATIC LET count = 0\n"
    " PRIVATE FUNC hidden()\n"
    "  RETURN 1\n"
    " ENDFUNC\n"
    " FUNC peek()\n"
    '  RETURN GETATTR(THIS, "hidden")()\n'
    " ENDFUNC\n"
    "ENDCLASS\n"
    "LET k = NEW Kid()\n"
    "FUNC zero()\n RETURN 0\nENDFUNC\n"
    "FUNC one(a)\n RETURN a\nENDFUNC\n"
    "FUNC grow(l)\n INSERT(l, 0, 99)\n RETURN LEN(l)\nENDFUNC\n"
    "ENUM Dir\n UP\n DOWN\nENDENUM\n"
)


def _run(source):
    with temporary_directory() as directory:
        return evaluate(PRELUDE + source, directory / "main.glad")
