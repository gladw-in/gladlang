"""Built-in: MKDIR (create one new directory inside the module root)."""

import os

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings


class BuiltInFunctionMkdir:
    __slots__ = ()

    def _execute_mkdir(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "MKDIR", call_context
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]

        try:
            os.mkdir(path)
        except FileExistsError:
            return self._fail(call_context, f"MKDIR: '{display}' already exists")
        except OSError as os_error:
            return self._fail(
                call_context,
                f"MKDIR: cannot create '{display}': {os_error.strerror}",
            )

        return result.success(Number.null.copy())
