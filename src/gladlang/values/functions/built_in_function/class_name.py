"""Built-in: CLASS_NAME (the name of an instance's class as a String)."""

from gladlang.core.util.error_text import type_label
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.string import String


class BuiltInFunctionClassName:
    __slots__ = ()

    def _execute_class_name(self, arguments, call_context, calling_context):
        from gladlang.values.classes.instance_ import Instance

        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["instance"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        instance = arguments[0]
        if not isinstance(instance, Instance):
            return self._fail(
                call_context,
                f"Argument to CLASS_NAME must be an Instance, got {type_label(instance)}",
            )

        return result.success(String(instance.class_reference.name))
