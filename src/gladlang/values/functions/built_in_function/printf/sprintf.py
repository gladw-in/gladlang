"""SPRINTF built-in function – PRINTF formatting that returns a String instead of printing."""

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.string import String


class BuiltInFunctionPrintfSprintf:
    __slots__ = ()

    def _execute_sprintf(self, arguments, call_context, calling_context):
        result = RuntimeResult()

        format_string, argument_values, error = self._validate_printf_arguments(
            arguments, call_context
        )

        if error:
            return result.failure(error)

        output, error = self._build_printf_output(
            format_string, argument_values, call_context
        )

        if error:
            return result.failure(error)

        return result.success(String(output))
