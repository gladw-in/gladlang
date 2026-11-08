"""Built-ins: INSERT, POP and DELETE (in-place changes to a List or Dict length)."""

from gladlang.core.util.error_text import type_label
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.dict import Dict
from gladlang.values.primitives.list import List
from gladlang.values.primitives.number import Number


class BuiltInFunctionCollectionMutation:
    __slots__ = ()

    def _execute_insert(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["list", "index", "value"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        target, index, value = arguments
        if not isinstance(target, List):
            return self._fail(
                call_context,
                f"First argument to INSERT must be a List, got {type_label(target)}",
            )

        _, error = target.insert_element_at(index, value)
        if error:
            return result.failure(error)

        return result.success(Number.null.copy())

    def _execute_pop(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        if not 1 <= len(arguments) <= 2:
            return self._fail(
                call_context, "POP expects 1 or 2 arguments (list, index)"
            )

        target = arguments[0]
        if not isinstance(target, List):
            return self._fail(
                call_context,
                f"First argument to POP must be a List, got {type_label(target)}",
            )

        index = arguments[1] if len(arguments) == 2 else Number(-1)
        removed, error = target.pop_element_at(index)
        if error:
            return result.failure(error)

        return result.success(removed)

    def _execute_delete(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["dict", "key"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        target, key = arguments
        if not isinstance(target, Dict):
            return self._fail(
                call_context,
                f"First argument to DELETE must be a Dict, got {type_label(target)}",
            )

        removed, error = target.delete_element_at(key)
        if error:
            return result.failure(error)

        return result.success(removed)
