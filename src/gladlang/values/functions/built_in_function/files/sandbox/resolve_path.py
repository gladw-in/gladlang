"""Path resolution for the file built-ins – confines a path argument to the module root."""

import os

from gladlang.core.util.settings import Settings


class BuiltInFunctionFilesSandboxResolvePath:
    __slots__ = ()

    def _resolve_file_path(
        self,
        argument,
        interpreter,
        label,
        call_context,
        allow_root=False,
        separator_rule="entry",
    ):
        if not Settings.FILE_ACCESS_ENABLED:
            return None, self._error(call_context, "File access is disabled")

        text, error = self._string_argument(
            argument, f"Path argument to {label}", call_context
        )

        if error:
            return None, error

        if not text or "\x00" in text:
            return None, self._error(
                call_context, f"{label} path must be a non-empty string without NUL"
            )

        if os.path.isabs(text):
            return None, self._error(
                call_context, f"{label}: absolute paths are not allowed"
            )

        root = os.path.realpath(interpreter.module_root)
        candidate = os.path.normpath(os.path.join(root, text))
        resolved = os.path.realpath(candidate)

        if not self._is_inside(root, resolved):
            return None, self._error(
                call_context,
                f"{label}: path '{text[: Settings.MAX_ERROR_NAME_DISPLAY]}' escapes the module root",
            )

        if resolved == root and not allow_root:
            return None, self._error(
                call_context, f"{label}: path must name an entry inside the module root"
            )

        current = root
        for part in os.path.relpath(candidate, root).split(os.sep):
            if part == os.curdir:
                continue

            current = os.path.join(current, part)

            if os.path.islink(current):
                return None, self._error(
                    call_context,
                    f"Access denied: '{text[: Settings.MAX_ERROR_NAME_DISPLAY]}' is a symbolic link",
                )

        error = self._trailing_separator_error(
            text, resolved, label, separator_rule, call_context
        )
        if error:
            return None, error

        return resolved, None
