"""Built-in: RENAME (move or rename a file or directory inside the module root)."""

import os

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.core.util.settings import Settings


class BuiltInFunctionRename:
    __slots__ = ()

    def _execute_rename(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["source", "destination"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        source, error = self._resolve_file_path(
            arguments[0], interpreter, "RENAME", call_context
        )

        if error:
            return result.failure(error)

        destination, error = self._resolve_file_path(
            arguments[1], interpreter, "RENAME", call_context
        )

        if error:
            return result.failure(error)

        source_display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]
        destination_display = arguments[1].value[: Settings.MAX_ERROR_NAME_DISPLAY]

        if not os.path.lexists(source):
            return self._fail(
                call_context, f"RENAME: '{source_display}' does not exist"
            )

        if os.path.lexists(destination) and not self._is_same_entry(
            source, destination
        ):
            return self._fail(
                call_context, f"RENAME: '{destination_display}' already exists"
            )

        requested_name = os.path.basename(
            arguments[1].value.replace("\\", "/").rstrip("/")
        )
        if requested_name and os.path.normcase(
            os.path.basename(destination)
        ) == os.path.normcase(requested_name):
            destination = os.path.join(os.path.dirname(destination), requested_name)

        try:
            os.rename(source, destination)
        except OSError as os_error:
            return self._fail(
                call_context,
                f"RENAME: cannot rename '{source_display}' to "
                f"'{destination_display}': {os_error.strerror}",
            )

        return result.success(Number.null.copy())

    def _is_same_entry(self, source, destination):
        try:
            return os.path.samefile(source, destination)
        except OSError:
            return False
