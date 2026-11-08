"""Built-in: GETATTR (read an instance, class, or enum member by dynamic name)."""

from gladlang.core.util.error_text import suggest_member
from gladlang.runtime.runtime_result import RuntimeResult


class BuiltInFunctionGetAttr:
    __slots__ = ()

    def _execute_getattr(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["target", "name"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        target, token, error = self._reflection_request(
            arguments, "GETATTR", call_context
        )

        if error:
            return result.failure(error)

        value, error = target.get_attribute(token, call_context)
        if error:
            suggest_member(error, target, token.value)
            return result.failure(self._shorten_error(error))

        return result.success(value)
