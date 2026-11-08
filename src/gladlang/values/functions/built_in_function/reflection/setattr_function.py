"""Built-in: SETATTR (assign an instance or class member by dynamic name)."""

from gladlang.core.util.error_text import suggest_member
from gladlang.runtime.runtime_result import RuntimeResult


class BuiltInFunctionSetAttr:
    __slots__ = ()

    def _execute_setattr(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["target", "name", "value"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        target, token, error = self._reflection_request(
            arguments, "SETATTR", call_context
        )

        if error:
            return result.failure(error)

        assigned, error = target.set_attribute(token, arguments[2], call_context)
        if error:
            suggest_member(error, target, token.value)
            return result.failure(self._shorten_error(error))

        return result.success(assigned)
