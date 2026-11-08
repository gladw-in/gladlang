"""Built-in: UNICODE (String to code point, or code point to String)."""

from gladlang.core.util.error_text import type_label
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.values.primitives.string import String

MAX_CODE_POINT = 0x10FFFF
SURROGATES = range(0xD800, 0xE000)


class BuiltInFunctionCharCodes:
    __slots__ = ()

    def _execute_unicode(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["value"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        argument = arguments[0]

        if isinstance(argument, String):
            return self._unicode_code_point(argument, result, call_context)

        if isinstance(argument, Number) and not getattr(argument, "_is_null", False):
            return self._unicode_character(argument, result, call_context)

        return self._fail(
            call_context,
            f"Argument to UNICODE must be a String or a Number, "
            f"got {type_label(argument)}",
        )

    def _unicode_code_point(self, argument, result, call_context):
        text = argument.value

        if len(text) != 1:
            return self._fail(
                call_context,
                f"UNICODE expects a String of exactly one character, "
                f"got {len(text)} characters",
            )

        return result.success(Number(ord(text)))

    def _unicode_character(self, argument, result, call_context):
        code, error = self._integer_argument(
            argument, "Argument to UNICODE", call_context
        )

        if error:
            return result.failure(error)

        if not 0 <= code <= MAX_CODE_POINT or code in SURROGATES:
            return self._fail(
                call_context,
                "UNICODE code must be a Unicode code point (0 to 1114111, excluding "
                "surrogates 55296 to 57343)",
            )

        return result.success(String(chr(code)))
