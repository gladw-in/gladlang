"""Built-in: FLUSH (write out any buffered standard output)."""

import sys

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class BuiltInFunctionFlush:
    __slots__ = ()

    def _execute_flush(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments([], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        try:
            sys.stdout.flush()
        except (OSError, ValueError) as flush_error:
            return self._fail(
                call_context, f"FLUSH: cannot flush output: {flush_error}"
            )

        return result.success(Number.null.copy())
