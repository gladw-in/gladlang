"""Built-in: IS_DIR (whether a path inside the module root is a directory)."""

import os

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class BuiltInFunctionIsDir:
    __slots__ = ()

    def _execute_is_dir(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0],
            interpreter,
            "IS_DIR",
            call_context,
            allow_root=True,
            separator_rule=None,
        )

        if error:
            return result.failure(error)

        is_directory = os.path.isdir(path)
        return result.success((Number.true if is_directory else Number.false).copy())
