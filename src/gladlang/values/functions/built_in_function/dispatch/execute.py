"""Dispatches execute() by built-in function name to the appropriate route and handler."""

from gladlang.core.errors import RuntimeError
from gladlang.runtime.runtime_result import RuntimeResult

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchExecute:
    __slots__ = ()

    def execute(self, arguments, interpreter, calling_context=None):
        call_context = calling_context or self.context

        for route in (
            self._route_general,
            self._route_time,
            self._route_random,
            self._route_collection,
            self._route_reflection,
            self._route_process,
            self._route_file,
        ):
            result = route(arguments, interpreter, call_context, calling_context)
            if result is not NOT_ROUTED:
                return result

        return RuntimeResult().failure(
            RuntimeError(
                self.position_start,
                self.position_end,
                f"Unknown built-in function '{self.name}'",
                call_context,
            )
        )
