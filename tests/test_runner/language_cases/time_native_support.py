"""Shared data and helpers for the time built-in checks."""

import time

from ..cli_support import expect_equal, expect_in
from .outcome import evaluate

TIMESTAMPS = (0, 86_399, 951_782_400, 1_700_000_000, 1_700_000_000.75, 2_000_000_000)

FIELD_NAMES = (
    "year",
    "month",
    "day",
    "hour",
    "minute",
    "second",
    "weekday",
    "yearday",
)


def _expect_error(source, fragment, label):
    outcome = evaluate(source)
    expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
    expect_in(fragment, outcome.error or "", label)


def _glad_string(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _reference_strftime(format_string, parts):
    pieces = []
    position = 0
    while position < len(format_string):
        percent = format_string.find("%", position)
        if percent == -1:
            pieces.append(format_string[position:])
            break

        pieces.append(format_string[position:percent])
        pieces.append(time.strftime(format_string[percent : percent + 2], parts))
        position = percent + 2

    return "".join(pieces)
