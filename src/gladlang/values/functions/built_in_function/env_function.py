"""Built-in: ENV (read an environment variable)."""

import os

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.values.primitives.string import String


class BuiltInFunctionEnv:
    __slots__ = ()

    def _execute_env(self, arguments, call_context, calling_context):
        if not Settings.ENV_ACCESS_ENABLED:
            return self._fail(call_context, "Environment access is disabled")

        result = RuntimeResult()
        if not 1 <= len(arguments) <= 2:
            return self._fail(
                call_context, "ENV expects 1 or 2 arguments (name, default)"
            )

        name, error = self._string_argument(
            arguments[0], "Argument to ENV", call_context
        )

        if error:
            return result.failure(error)

        if not name:
            return self._fail(call_context, "ENV name must not be empty")

        try:
            value = os.environ.get(name)
        except ValueError:
            return self._fail(call_context, "ENV name contains invalid characters")

        if value is None:
            return result.success(
                arguments[1] if len(arguments) == 2 else Number.null.copy()
            )

        value = self._text_from_system(value)

        if len(value) > Settings.MAX_STRING_SIZE:
            return self._fail(
                call_context,
                f"ENV value exceeds maximum allowed size "
                f"({Settings.MAX_STRING_SIZE:,} chars)",
            )

        return result.success(String(value))
