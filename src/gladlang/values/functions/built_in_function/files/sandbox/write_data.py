"""Safe file writing for the file built-ins – size-limited writes and appends."""

import os

from gladlang.core.util.settings import Settings


class BuiltInFunctionFilesSandboxWriteData:
    __slots__ = ()

    def _write_file_data(self, path, data, append, label, display, context):
        if len(data) > Settings.MAX_FILE_BYTES:
            return self._error(context, self._file_size_message(label, len(data)))

        flags = os.O_WRONLY | os.O_CREAT | (os.O_APPEND if append else os.O_TRUNC)
        handle, error = self._open_regular_file(
            path, flags, "ab" if append else "wb", label, display, context
        )

        if error:
            return error

        with handle:
            if append:
                total = os.fstat(handle.fileno()).st_size + len(data)
                if total > Settings.MAX_FILE_BYTES:
                    return self._error(context, self._file_size_message(label, total))

            try:
                handle.write(data)
            except OSError as os_error:
                return self._error(
                    context,
                    f"{label}: cannot write '{display}': {os_error.strerror}",
                )

        return None

    def _file_size_message(self, label, size):
        return (
            f"{label}: result ({size:,} bytes) exceeds the maximum file size "
            f"({Settings.MAX_FILE_BYTES:,} bytes)"
        )
