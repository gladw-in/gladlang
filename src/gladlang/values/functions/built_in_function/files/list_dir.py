"""Built-in: LIST_DIR (sorted entry names of a directory inside the module root)."""

import os

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.list import List
from gladlang.values.primitives.string import String


class BuiltInFunctionListDir:
    __slots__ = ()

    def _execute_list_dir(self, arguments, call_context, calling_context, interpreter):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["path"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        path, error = self._resolve_file_path(
            arguments[0], interpreter, "LIST_DIR", call_context, allow_root=True
        )

        if error:
            return result.failure(error)

        display = arguments[0].value[: Settings.MAX_ERROR_NAME_DISPLAY]
        names = []

        try:
            with os.scandir(path) as entries:
                for entry in entries:
                    if len(names) >= Settings.MAX_LIST_SIZE:
                        return self._fail(
                            call_context,
                            f"LIST_DIR: '{display}' has more than "
                            f"{Settings.MAX_LIST_SIZE:,} entries",
                        )

                    names.append(self._text_from_system(entry.name))
        except OSError as os_error:
            return self._fail(
                call_context,
                f"LIST_DIR: cannot list '{display}': {os_error.strerror}",
            )

        listing = List([String(name) for name in sorted(names)])
        listing.set_context(call_context).set_position(
            self.position_start, self.position_end
        )

        return result.success(listing)
