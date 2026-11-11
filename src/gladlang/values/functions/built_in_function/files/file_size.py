"""Built-in: FILE_SIZE (size in bytes of a regular file inside the module root)."""

import os
import stat

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings


class BuiltInFunctionFileSize:
    __slots__ = ()

    def _execute_file_size(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "FILE_SIZE", call_context, separator_rule="file"
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]

        try:
            file_status = os.stat(path)
        except OSError as os_error:
            return self._fail(
                call_context,
                f"FILE_SIZE: cannot get the size of '{display}': {os_error.strerror}",
            )

        if not stat.S_ISREG(file_status.st_mode):
            return self._fail(
                call_context, f"FILE_SIZE: '{display}' is not a regular file"
            )

        return result.success(Number(file_status.st_size))
