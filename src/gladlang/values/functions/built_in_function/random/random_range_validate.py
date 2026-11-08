"""Argument validation for RANDOM_RANGE: argument_count, type, and finiteness checks."""

import math

from gladlang.core.util.error_text import type_label
from gladlang.core.errors import RuntimeError
from gladlang.values.primitives.number import Number


class BuiltInFunctionRandomRangeValidate:
    __slots__ = ()

    def _validate_random_range_arguments(self, arguments, call_context):
        if len(arguments) != 2:
            return (
                None,
                None,
                RuntimeError(
                    self.position_start,
                    self.position_end,
                    "RANDOM_RANGE expects two arguments (start, stop)",
                    call_context,
                ),
            )

        first_argument, second_argument = arguments[0], arguments[1]
        if any(
            not isinstance(value, Number) or getattr(value, "_is_null", False)
            for value in (first_argument, second_argument)
        ):
            return (
                None,
                None,
                RuntimeError(
                    self.position_start,
                    self.position_end,
                    f"Both arguments to RANDOM_RANGE must be Numbers, got "
                    f"{type_label(first_argument)} and {type_label(second_argument)}",
                    call_context,
                ),
            )

        for value in (first_argument.value, second_argument.value):
            if isinstance(value, float) and not math.isfinite(value):
                return (
                    None,
                    None,
                    RuntimeError(
                        self.position_start,
                        self.position_end,
                        "Arguments to RANDOM_RANGE must be finite numbers (not inf or nan)",
                        call_context,
                    ),
                )

        try:
            start = int(first_argument.value)
            stop = int(second_argument.value)
        except (ValueError, TypeError, OverflowError):
            return (
                None,
                None,
                RuntimeError(
                    self.position_start,
                    self.position_end,
                    "Arguments to RANDOM_RANGE must be convertible to integers",
                    call_context,
                ),
            )

        if start >= stop:
            return (
                None,
                None,
                RuntimeError(
                    self.position_start,
                    self.position_end,
                    f"start must be less than stop (got start={start}, stop={stop})",
                    call_context,
                ),
            )

        return start, stop, None
