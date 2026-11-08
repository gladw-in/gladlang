"""STRFTIME directive checks – only the supported % directives are allowed."""

STRFTIME_DIRECTIVES = frozenset("aAbBcdHIjmMpSUwWxXyYzZ%")


class BuiltInFunctionCalendarTimeStrftimeDirectives:
    __slots__ = ()

    def _strftime_directive_error(self, format_string, call_context):
        position = format_string.find("%")

        while position != -1:
            directive = format_string[position + 1 : position + 2]

            if directive not in STRFTIME_DIRECTIVES:
                shown = f"%{directive}" if directive else "%"
                return self._error(
                    call_context,
                    f"STRFTIME: unsupported directive '{shown}' "
                    f"(supported: {self._strftime_directive_list()})",
                )

            position = format_string.find("%", position + 2)

        return None

    def _strftime_directive_list(self):
        return " ".join(f"%{name}" for name in sorted(STRFTIME_DIRECTIVES))
