"""Built-in: DELETE_FILE (remove a file inside the module root)."""

import os

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings


class BuiltInFunctionDeleteFile:
    __slots__ = ()

    def _execute_delete_file(
        self, arguments, call_context, calling_context, interpreter
    ):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0],
            interpreter,
            "DELETE_FILE",
            call_context,
            separator_rule="file",
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]
        if not os.path.isfile(path):
            return self._fail(
                call_context, f"DELETE_FILE: '{display}' is not an existing file"
            )

        try:
            os.remove(path)
        except OSError as os_error:
            return self._fail(
                call_context,
                f"DELETE_FILE: cannot delete '{display}': {os_error.strerror}",
            )

        return result.success(Number.null.copy())
