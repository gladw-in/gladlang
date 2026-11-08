"""STRFTIME built-in function – formatted local time for a timestamp."""

import time

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.string import String


class BuiltInFunctionCalendarTimeStrftime:
    __slots__ = ()

    def _execute_strftime(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["timestamp", "format"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        parts, error = self._local_time_parts(
            arguments[0], "STRFTIME", "Timestamp argument to STRFTIME", call_context
        )

        if error:
            return result.failure(error)

        format_string, error = self._string_argument(
            arguments[1], "Format argument to STRFTIME", call_context
        )

        if error:
            return result.failure(error)

        if len(format_string) > Settings.MAX_STRFTIME_FORMAT_LENGTH:
            return self._fail(
                call_context,
                f"STRFTIME format exceeds maximum allowed length "
                f"({Settings.MAX_STRFTIME_FORMAT_LENGTH:,} chars)",
            )

        error = self._strftime_directive_error(format_string, call_context)
        if error:
            return result.failure(error)

        if "\x00" in format_string:
            return self._fail(call_context, "STRFTIME: invalid format string")

        try:
            pieces = []
            position = 0
            while position < len(format_string):
                percent = format_string.find("%", position)
                if percent == -1:
                    pieces.append(format_string[position:])
                    break

                pieces.append(format_string[position:percent])
                pieces.append(
                    time.strftime(format_string[percent : percent + 2], parts)
                )
                position = percent + 2

            text = "".join(pieces)
        except (ValueError, OverflowError, UnicodeError):
            return self._fail(call_context, "STRFTIME: invalid format string")

        if len(text) > Settings.MAX_STRING_SIZE:
            return self._fail(
                call_context,
                f"STRFTIME result exceeds maximum allowed size "
                f"({Settings.MAX_STRING_SIZE:,} chars)",
            )

        try:
            text.encode(Settings.SOURCE_ENCODING)
        except UnicodeEncodeError:
            text = self._text_from_system(text)

        return result.success(String(text))
