"""Calendar time built-ins – LOCAL_TIME (broken-down local time) and STRFTIME (formatted local time)."""

from .local_time import BuiltInFunctionCalendarTimeLocalTime
from .strftime import BuiltInFunctionCalendarTimeStrftime
from .strftime_directives import BuiltInFunctionCalendarTimeStrftimeDirectives
from .time_parts import BuiltInFunctionCalendarTimeParts


class BuiltInFunctionCalendarTime(
    BuiltInFunctionCalendarTimeLocalTime,
    BuiltInFunctionCalendarTimeStrftime,
    BuiltInFunctionCalendarTimeStrftimeDirectives,
    BuiltInFunctionCalendarTimeParts,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionCalendarTime"]
