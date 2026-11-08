"""Built-in: CLEAR (clear the terminal screen, like cls or clear)."""

from gladlang.core.util.terminal import clear_terminal
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class BuiltInFunctionClear:
    __slots__ = ()

    def _execute_clear(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments([], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        clear_terminal()

        return result.success(Number.null.copy())
