"""Built-in: FILE_EXISTS (whether a file or directory exists inside the module root)."""

import os

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class BuiltInFunctionFileExists:
    __slots__ = ()

    def _execute_file_exists(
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
            "FILE_EXISTS",
            call_context,
            allow_root=True,
            separator_rule=None,
        )

        if error:
            return result.failure(error)

        exists = os.path.exists(path)
        if exists and arguments[0].value.endswith(("/", os.sep, os.altsep or "/")):
            exists = os.path.isdir(path)

        return result.success((Number.true if exists else Number.false).copy())
