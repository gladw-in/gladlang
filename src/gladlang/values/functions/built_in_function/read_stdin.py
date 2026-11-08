"""Built-in: READ_STDIN (read all remaining standard input as one String)."""

import sys

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.string import String


class BuiltInFunctionReadStdin:
    __slots__ = ()

    def _execute_read_stdin(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments([], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        try:
            text = sys.stdin.read(Settings.MAX_STRING_SIZE + 1)
        except UnicodeDecodeError:
            return self._fail(call_context, "READ_STDIN: input is not valid UTF-8")
        except (OSError, ValueError) as read_error:
            return self._fail(
                call_context, f"READ_STDIN: cannot read input: {read_error}"
            )

        if len(text) > Settings.MAX_STRING_SIZE:
            return self._fail(
                call_context,
                f"READ_STDIN exceeds maximum allowed size "
                f"({Settings.MAX_STRING_SIZE:,} chars)",
            )

        try:
            text.encode(Settings.SOURCE_ENCODING)
        except UnicodeEncodeError:
            text = self._text_from_system(text)

        return result.success(String(text))
