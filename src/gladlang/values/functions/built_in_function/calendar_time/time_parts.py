"""Local time parts – turn a timestamp argument into a validated struct_time."""

import math
import time


class BuiltInFunctionCalendarTimeParts:
    __slots__ = ()

    def _local_time_parts(self, argument, function_name, label, call_context):
        timestamp, error = self._number_argument(argument, label, call_context)
        if error:
            return None, error

        if isinstance(timestamp, float) and not math.isfinite(timestamp):
            return None, self._error(
                call_context, f"{label} must be a finite number (not inf or nan)"
            )

        try:
            return time.localtime(timestamp), None
        except (OverflowError, OSError, ValueError):
            return None, self._error(
                call_context,
                f"{function_name}: timestamp is out of range for local time",
            )
