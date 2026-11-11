"""Built-in: READ_BYTES (read a file inside the module root as a List of byte values)."""

import os

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.list import List
from gladlang.values.primitives.number import Number


class BuiltInFunctionReadBytes:
    __slots__ = ()

    def _execute_read_bytes(
        self, arguments, call_context, calling_context, interpreter
    ):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "READ_BYTES", call_context, separator_rule="file"
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]
        handle, error = self._open_regular_file(
            path, os.O_RDONLY, "rb", "READ_BYTES", display, call_context
        )

        if error:
            return result.failure(error)

        read_limit = min(Settings.MAX_FILE_BYTES, Settings.MAX_LIST_SIZE)
        with handle:
            try:
                data = handle.read(read_limit + 1)
            except OSError as os_error:
                return self._fail(
                    call_context,
                    f"READ_BYTES: cannot read '{display}': {os_error.strerror}",
                )

        if len(data) > Settings.MAX_FILE_BYTES:
            return self._fail(
                call_context,
                f"READ_BYTES: '{display}' exceeds the maximum file size "
                f"({Settings.MAX_FILE_BYTES:,} bytes)",
            )

        if len(data) > Settings.MAX_LIST_SIZE:
            return self._fail(
                call_context,
                f"READ_BYTES: '{display}' exceeds the maximum list size "
                f"({Settings.MAX_LIST_SIZE:,} elements)",
            )

        byte_values = List([Number(byte) for byte in data])
        byte_values.set_context(call_context).set_position(
            self.position_start, self.position_end
        )

        return result.success(byte_values)
