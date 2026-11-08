"""Built-ins: EXIT (terminate the process) and EPRINT (write a line to stderr)."""

import sys

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number
from gladlang.values.primitives.string import String
from gladlang.core.util.settings import Settings


class BuiltInFunctionProcess:
    __slots__ = ()

    def _execute_exit(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        if len(arguments) > 1:
            return self._fail(call_context, "EXIT takes at most 1 argument (code)")

        code = 0
        if arguments:
            code, error = self._integer_argument(
                arguments[0], "Argument to EXIT", call_context
            )

            if error:
                return result.failure(error)

            if not 0 <= code <= Settings.MAX_EXIT_CODE:
                return self._fail(
                    call_context,
                    f"EXIT code must be between 0 and {Settings.MAX_EXIT_CODE}, got {code}",
                )

        sys.stdout.flush()
        sys.stderr.flush()
        raise SystemExit(code)

    def _execute_eprint(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["value"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        value = arguments[0]
        text = value.value if isinstance(value, String) else str(value)

        sys.stdout.flush()
        sys.stderr.write(text + "\n")
        sys.stderr.flush()

        return result.success(Number.null.copy())
