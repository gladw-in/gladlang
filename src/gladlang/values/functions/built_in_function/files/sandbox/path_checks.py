"""Path checks for the file built-ins – trailing separators and root containment."""

import os
from gladlang.core.util.settings import Settings


class BuiltInFunctionFilesSandboxPathChecks:
    __slots__ = ()

    def _trailing_separator_error(self, text, resolved, label, rule, call_context):
        separators = tuple(sep for sep in ("/", os.sep, os.altsep) if sep)
        if rule is None or not text.endswith(separators):
            return None

        names_a_file = rule == "file" or os.path.lexists(resolved)
        if names_a_file and not os.path.isdir(resolved):
            return self._error(
                call_context,
                f"{label}: '{text[: Settings.MAX_ERROR_NAME_DISPLAY]}' ends with a path separator "
                "but is not a directory",
            )

        return None

    def _is_inside(self, root, resolved):
        try:
            return os.path.commonpath([root, resolved]) == root
        except ValueError:
            return False
