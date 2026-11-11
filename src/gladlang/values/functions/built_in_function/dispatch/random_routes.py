"""Random built-in routes – RANDOM, RANDOM_FLOAT, and RANDOM_RANGE."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchRandom:
    __slots__ = ()

    def _route_random(self, arguments, interpreter, call_context, calling_context):
        if self.name == "RANDOM":
            return self._execute_random(arguments, call_context, calling_context)
        elif self.name == "RANDOM_FLOAT":
            return self._execute_random_float(arguments, call_context, calling_context)
        elif self.name == "RANDOM_RANGE":
            return self._execute_random_range(arguments, call_context, calling_context)

        return NOT_ROUTED
