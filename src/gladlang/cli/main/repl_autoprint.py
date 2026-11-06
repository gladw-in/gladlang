"""Check if a REPL result should be printed."""

import re
import sys

STATEMENT_PREFIXES = (
    "LET ",
    "LET[",
    "FINAL ",
    "ENUM ",
    "FUNC ",
    "CLASS ",
    "ENDFUNC",
    "ENDCLASS",
    "ENDENUM",
    "ENDIF",
    "ENDWHILE",
    "ENDFOR",
    "ENDTRY",
    "ENDSWITCH",
    "IF ",
    "ELSE",
    "WHILE ",
    "FOR ",
    "SWITCH ",
    "TRY",
    "THROW ",
    "RETURN",
    "BREAK",
    "CONTINUE",
    "PRINT",
    "PRINTLN",
    "PUBLIC ",
    "PRIVATE ",
    "PROTECTED ",
    "STATIC ",
    "SUPER",
)


def maybe_print_result(source_text, value):
    lines_without_comments = [
        line for line in source_text.splitlines() if re.sub(r"#.*", "", line).strip()
    ]

    if not lines_without_comments:
        return

    if len(lines_without_comments) != 1:
        return

    stripped_line = re.sub(r"#.*", "", lines_without_comments[0]).strip()

    is_assignment = bool(
        re.match(
            r"^[A-Za-z_][A-Za-z0-9_.]*(\s*\[.+?\])*\s*(\+|-|\*|/|%|\*\*|//|&|\||\^|<<|>>)?=(?!=)",
            stripped_line,
        )
    )

    is_increment = bool(
        re.match(
            r"^((\+\+|--)\s*[A-Za-z_][A-Za-z0-9_.]*(\s*\[.+?\])*"
            r"|[A-Za-z_][A-Za-z0-9_.]*(\s*\[.+?\])*\s*(\+\+|--))$",
            stripped_line,
        )
    )

    is_statement = any(
        stripped_line.startswith(prefix) for prefix in STATEMENT_PREFIXES
    )

    if is_statement or is_assignment or is_increment:
        return

    if getattr(value, "_is_null", False):
        return

    sys.stdout.write(str(value) + "\n")
