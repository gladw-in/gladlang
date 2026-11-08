"""Shared helpers for built-in functions: failure results and argument validation."""

from gladlang.core.util.error_text import type_label
from gladlang.core.errors import RuntimeError
from gladlang.core.util.numbers import require_integer_number
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.values.primitives.string import String


class BuiltInFunctionArguments:
    __slots__ = ()

    def _error(self, call_context, message):
        return RuntimeError(
            self.position_start,
            self.position_end,
            message,
            call_context,
        )

    def _fail(self, call_context, message):
        return RuntimeResult().failure(self._error(call_context, message))

    def _number_argument(self, argument, label, call_context):
        if not isinstance(argument, Number) or getattr(argument, "_is_null", False):
            return None, self._error(
                call_context, f"{label} must be a Number, got {type_label(argument)}"
            )

        return argument.value, None

    def _integer_argument(self, argument, label, call_context):
        if not isinstance(argument, Number) or getattr(argument, "_is_null", False):
            return None, self._error(
                call_context, f"{label} must be a Number, got {type_label(argument)}"
            )

        return require_integer_number(
            argument.value,
            self.position_start,
            self.position_end,
            call_context,
            label,
        )

    def _text_from_system(self, text):
        return "".join(
            "\ufffd" if "\ud800" <= char <= "\udfff" else char for char in text
        )

    def _string_argument(self, argument, label, call_context):
        if not isinstance(argument, String):
            return None, self._error(
                call_context, f"{label} must be a String, got {type_label(argument)}"
            )

        return argument.value, None
