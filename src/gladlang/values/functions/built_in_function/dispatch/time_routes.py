"""Time built-in routes – TIME, TIME_SECONDS, TIME_MILLIS, TIME_NANOS, MONOTONIC_TIME, LOCAL_TIME, STRFTIME, and DELAY."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchTime:
    __slots__ = ()

    def _route_time(self, arguments, interpreter, call_context, calling_context):
        if self.name == "TIME":
            return self._execute_time(arguments, call_context, calling_context)
        elif self.name == "TIME_SECONDS":
            return self._execute_time_seconds(arguments, call_context, calling_context)
        elif self.name == "TIME_MILLIS":
            return self._execute_time_millis(arguments, call_context, calling_context)
        elif self.name == "TIME_NANOS":
            return self._execute_time_nanos(arguments, call_context, calling_context)
        elif self.name == "MONOTONIC_TIME":
            return self._execute_monotonic_time(
                arguments, call_context, calling_context
            )
        elif self.name == "LOCAL_TIME":
            return self._execute_local_time(arguments, call_context, calling_context)
        elif self.name == "STRFTIME":
            return self._execute_strftime(arguments, call_context, calling_context)
        elif self.name == "DELAY":
            return self._execute_delay(arguments, call_context, calling_context)

        return NOT_ROUTED
