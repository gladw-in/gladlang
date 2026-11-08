"""Built-ins: ISNAN and ISINFINITY (test a Number for the non-finite values NAN and INFINITY)."""

import math

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number


class BuiltInFunctionNumberChecks:
    __slots__ = ()

    def _execute_isnan(self, arguments, call_context, calling_context):
        return self._execute_number_check(
            arguments, call_context, calling_context, "ISNAN", math.isnan
        )

    def _execute_isinfinity(self, arguments, call_context, calling_context):
        return self._execute_number_check(
            arguments, call_context, calling_context, "ISINFINITY", math.isinf
        )

    def _execute_number_check(
        self, arguments, call_context, calling_context, label, predicate
    ):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["value"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        value, error = self._number_argument(
            arguments[0], f"Argument to {label}", call_context
        )

        if error:
            return result.failure(error)

        matches = isinstance(value, float) and predicate(value)
        return result.success((Number.true if matches else Number.false).copy())
