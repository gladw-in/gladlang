"""Built-in: WRITE_FILE (write or append UTF-8 text to a file inside the module root)."""

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings


class BuiltInFunctionWriteFile:
    __slots__ = ()

    def _execute_write_file(
        self, arguments, call_context, calling_context, interpreter
    ):
        result = RuntimeResult()
        if not 2 <= len(arguments) <= 3:
            return self._fail(
                call_context, "WRITE_FILE expects 2 or 3 arguments (path, text, append)"
            )

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "WRITE_FILE", call_context, separator_rule="file"
        )

        if error:
            return result.failure(error)

        text, error = self._string_argument(
            arguments[1], "Text argument to WRITE_FILE", call_context
        )

        if error:
            return result.failure(error)

        try:
            data = text.encode(Settings.SOURCE_ENCODING)
        except UnicodeEncodeError:
            return self._fail(call_context, "WRITE_FILE: text is not valid UTF-8")

        append = len(arguments) == 3 and arguments[2].is_true()
        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]

        error = self._write_file_data(
            path, data, append, "WRITE_FILE", display, call_context
        )

        if error:
            return result.failure(error)

        return result.success(Number.null.copy())
