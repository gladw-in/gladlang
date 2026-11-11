"""Built-in: READ_FILE (read a UTF-8 text file inside the module root)."""

import os

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.string import String


class BuiltInFunctionReadFile:
    __slots__ = ()

    def _execute_read_file(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "READ_FILE", call_context, separator_rule="file"
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]
        handle, error = self._open_regular_file(
            path, os.O_RDONLY, "rb", "READ_FILE", display, call_context
        )

        if error:
            return result.failure(error)

        with handle:
            try:
                data = handle.read(Settings.MAX_FILE_BYTES + 1)
            except OSError as os_error:
                return self._fail(
                    call_context,
                    f"READ_FILE: cannot read '{display}': {os_error.strerror}",
                )

        if len(data) > Settings.MAX_FILE_BYTES:
            return self._fail(
                call_context,
                f"READ_FILE: '{display}' exceeds the maximum file size "
                f"({Settings.MAX_FILE_BYTES:,} bytes)",
            )

        try:
            text = data.decode(Settings.SOURCE_ENCODING)
        except UnicodeDecodeError:
            return self._fail(
                call_context, f"READ_FILE: '{display}' is not valid UTF-8"
            )

        if len(text) > Settings.MAX_STRING_SIZE:
            return self._fail(
                call_context, f"READ_FILE: '{display}' exceeds the maximum string size"
            )

        return result.success(String(text))
