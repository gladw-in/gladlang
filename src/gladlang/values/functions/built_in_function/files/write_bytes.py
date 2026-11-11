"""Built-in: WRITE_BYTES (write or append a List of byte values to a file inside the module root)."""

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.list import List
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings

MAX_BYTE_VALUE = 255


class BuiltInFunctionWriteBytes:
    __slots__ = ()

    def _execute_write_bytes(
        self, arguments, call_context, calling_context, interpreter
    ):
        result = RuntimeResult()
        if not 2 <= len(arguments) <= 3:
            return self._fail(
                call_context,
                "WRITE_BYTES expects 2 or 3 arguments (path, bytes, append)",
            )

        path, error = self._resolve_file_path(
            arguments[0],
            interpreter,
            "WRITE_BYTES",
            call_context,
            separator_rule="file",
        )

        if error:
            return result.failure(error)

        data, error = self._bytes_from_list(arguments[1], call_context)

        if error:
            return result.failure(error)

        append = len(arguments) == 3 and arguments[2].is_true()
        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]

        error = self._write_file_data(
            path, data, append, "WRITE_BYTES", display, call_context
        )

        if error:
            return result.failure(error)

        return result.success(Number.null.copy())

    def _bytes_from_list(self, argument, call_context):
        if not isinstance(argument, List):
            return None, self._error(
                call_context, "Bytes argument to WRITE_BYTES must be a List"
            )

        data = bytearray()
        for index, element in enumerate(argument.elements):
            if type(element) is Number and type(element.value) is int:
                if 0 <= element.value <= MAX_BYTE_VALUE:
                    data.append(element.value)
                    continue

            byte_value, error = self._integer_argument(
                element, f"WRITE_BYTES byte at index {index}", call_context
            )

            if error:
                return None, error

            if not 0 <= byte_value <= MAX_BYTE_VALUE:
                return None, self._error(
                    call_context,
                    f"WRITE_BYTES byte at index {index} must be between 0 and "
                    f"{MAX_BYTE_VALUE}",
                )

            data.append(byte_value)

        return bytes(data), None
