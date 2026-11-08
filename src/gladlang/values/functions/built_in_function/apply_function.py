"""Built-in: APPLY (call a function with the elements of a List as its arguments)."""

from gladlang.core.util.error_text import type_label
from gladlang.values.functions.base_function import BaseFunction
from gladlang.values.primitives.list import List
from gladlang.runtime.runtime_result import RuntimeResult


class BuiltInFunctionApply:
    __slots__ = ()

    def _execute_apply(self, arguments, call_context, calling_context, interpreter):
        from gladlang.values.classes.class_ import Class

        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["function", "arguments"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        function, argument_list = arguments
        if not isinstance(function, BaseFunction) or isinstance(function, Class):
            return self._fail(
                call_context,
                "First argument to APPLY must be a function, "
                f"got {type_label(function)}",
            )

        if not isinstance(argument_list, List):
            return self._fail(
                call_context,
                "Second argument to APPLY must be a List, "
                f"got {type_label(argument_list)}",
            )

        if function.context is None:
            function = function.copy()
            function.set_context(call_context)

        function = function.set_position(self.position_start, self.position_end)

        return function.execute(list(argument_list.elements), interpreter, call_context)
