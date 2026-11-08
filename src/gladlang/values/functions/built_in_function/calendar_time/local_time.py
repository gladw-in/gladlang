"""LOCAL_TIME built-in function – broken-down local time for a timestamp."""

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.dict import Dict
from gladlang.values.primitives.number import Number


class BuiltInFunctionCalendarTimeLocalTime:
    __slots__ = ()

    def _execute_local_time(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(
                ["timestamp"], arguments, calling_context=calling_context
            )
        )

        if result.error:
            return result

        parts, error = self._local_time_parts(
            arguments[0], "LOCAL_TIME", "Argument to LOCAL_TIME", call_context
        )

        if error:
            return result.failure(error)

        fields = {
            "year": Number(parts.tm_year),
            "month": Number(parts.tm_mon),
            "day": Number(parts.tm_mday),
            "hour": Number(parts.tm_hour),
            "minute": Number(parts.tm_min),
            "second": Number(parts.tm_sec),
            "weekday": Number(parts.tm_wday),
            "yearday": Number(parts.tm_yday),
            "dst": (Number.true if parts.tm_isdst > 0 else Number.false).copy(),
        }

        local_time = Dict(fields)
        local_time.set_context(call_context).set_position(
            self.position_start, self.position_end
        )

        return result.success(local_time)
