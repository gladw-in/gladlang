"""Safe file opening for the file built-ins – regular files only, never through symlinks."""

import os
import stat
from gladlang.core.util.settings import Settings

OPEN_FLAGS = (
    getattr(os, "O_NOFOLLOW", 0)
    | getattr(os, "O_BINARY", 0)
    | getattr(os, "O_NONBLOCK", 0)
)


class BuiltInFunctionFilesSandboxOpenFile:
    __slots__ = ()

    def _open_regular_file(self, path, flags, handle_mode, label, display, context):
        try:
            descriptor = os.open(path, flags | OPEN_FLAGS, Settings.NEW_FILE_MODE)
        except OSError as os_error:
            if os.path.lexists(path) and not os.path.isfile(path):
                return None, self._error(
                    context, f"{label}: '{display}' is not a regular file"
                )

            return None, self._error(
                context, f"{label}: cannot open '{display}': {os_error.strerror}"
            )

        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            os.close(descriptor)
            return None, self._error(
                context, f"{label}: '{display}' is not a regular file"
            )

        return os.fdopen(descriptor, handle_mode), None
