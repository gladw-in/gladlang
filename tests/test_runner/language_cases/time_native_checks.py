"""Checks for the LOCAL_TIME, STRFTIME, and MONOTONIC_TIME built-ins."""

import time

from ..cli_support import expect_equal
from .outcome import evaluate
from .time_native_support import FIELD_NAMES, TIMESTAMPS, _expect_error


def _local_time_matches_the_system_clock():
    for timestamp in TIMESTAMPS:
        parts = time.localtime(timestamp)
        expected = [
            parts.tm_year,
            parts.tm_mon,
            parts.tm_mday,
            parts.tm_hour,
            parts.tm_min,
            parts.tm_sec,
            parts.tm_wday,
            parts.tm_yday,
        ]
        fields = ", ".join(f'parts["{name}"]' for name in FIELD_NAMES)
        source = (
            f"LET parts = LOCAL_TIME({timestamp!r})\n"
            f"PRINTLN [{fields}]\n"
            'PRINTLN parts["dst"]\n'
            "PRINTLN LEN(parts)\n"
        )
        outcome = evaluate(source)
        expect_equal(outcome.python_exception, None, f"{timestamp}: no exception")
        expect_equal(outcome.error, None, f"{timestamp}: {outcome.describe()}")
        expected_dst = "1" if parts.tm_isdst > 0 else "0"
        expect_equal(
            outcome.stdout,
            f"{expected}\n{expected_dst}\n9\n",
            f"LOCAL_TIME({timestamp!r})",
        )


def _local_time_returns_a_usable_dict():
    source = (
        "LET parts = LOCAL_TIME(1700000000)\n"
        'PRINTLN parts["year"] >= 2023\n'
        'PRINTLN parts["month"] >= 1 AND parts["month"] <= 12\n'
        'PRINTLN parts["weekday"] >= 0 AND parts["weekday"] <= 6\n'
        'PRINTLN parts["yearday"] >= 1 AND parts["yearday"] <= 366\n'
        'parts["year"] = 1\n'
        'PRINTLN LOCAL_TIME(1700000000)["year"] >= 2023\n'
    )
    outcome = evaluate(source)
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "1\n1\n1\n1\n1\n", "fields and independence")


def _time_functions_reject_bad_arguments():
    cases = [
        ('LOCAL_TIME("x")', "Argument to LOCAL_TIME must be a Number"),
        ("LOCAL_TIME(NULL)", "Argument to LOCAL_TIME must be a Number"),
        ("LOCAL_TIME([1])", "Argument to LOCAL_TIME must be a Number"),
        ("LOCAL_TIME(INFINITY)", "Argument to LOCAL_TIME must be a finite number"),
        ("LOCAL_TIME(-INFINITY)", "Argument to LOCAL_TIME must be a finite number"),
        ("LOCAL_TIME(NAN)", "Argument to LOCAL_TIME must be a finite number"),
        ("LOCAL_TIME(10 ** 30)", "LOCAL_TIME: timestamp is out of range"),
        ("LOCAL_TIME(1e30)", "LOCAL_TIME: timestamp is out of range"),
        ("LOCAL_TIME(-(10 ** 30))", "LOCAL_TIME: timestamp is out of range"),
        (
            "LOCAL_TIME()",
            "Incorrect argument count for 'LOCAL_TIME'. Expected 1, got 0",
        ),
        ("LOCAL_TIME(1, 2)", "Expected 1, got 2"),
        ('STRFTIME("x", "%Y")', "Timestamp argument to STRFTIME must be a Number"),
        ('STRFTIME(NULL, "%Y")', "Timestamp argument to STRFTIME must be a Number"),
        ('STRFTIME(NAN, "%Y")', "Timestamp argument to STRFTIME must be a finite"),
        ('STRFTIME(10 ** 30, "%Y")', "STRFTIME: timestamp is out of range"),
        ("STRFTIME(0, 5)", "Format argument to STRFTIME must be a String"),
        ("STRFTIME(0, NULL)", "Format argument to STRFTIME must be a String"),
        ("STRFTIME(0)", "Incorrect argument count for 'STRFTIME'. Expected 2, got 1"),
        ('STRFTIME(0, "%Y", 1)', "Expected 2, got 3"),
        ('STRFTIME(0, "a" + UNICODE(0) + "b")', "STRFTIME: invalid format string"),
        ('STRFTIME(0, "%Q")', "STRFTIME: unsupported directive '%Q'"),
        ('STRFTIME(0, "%")', "STRFTIME: unsupported directive '%'"),
        ('STRFTIME(0, "abc%")', "STRFTIME: unsupported directive '%'"),
        ('STRFTIME(0, "%%%")', "STRFTIME: unsupported directive '%'"),
        ('STRFTIME(0, "%F")', "STRFTIME: unsupported directive '%F'"),
        ('STRFTIME(0, "%T")', "STRFTIME: unsupported directive '%T'"),
        ('STRFTIME(0, "%-d")', "STRFTIME: unsupported directive '%-'"),
        ('STRFTIME(0, "%Ey")', "STRFTIME: unsupported directive '%E'"),
        ('STRFTIME(0, "%s")', "STRFTIME: unsupported directive '%s'"),
    ]
    for statement, fragment in cases:
        _expect_error(statement, fragment, statement)


def _monotonic_never_goes_backwards():
    source = (
        "LET first = MONOTONIC_TIME()\n"
        "LET second = MONOTONIC_TIME()\n"
        "PRINTLN second >= first\n"
        "PRINTLN first >= 0\n"
        'PRINTLN STR(first) != ""\n'
        "LET start = MONOTONIC_TIME()\n"
        "DELAY(0.05)\n"
        "PRINTLN MONOTONIC_TIME() - start >= 0.03\n"
    )
    outcome = evaluate(source)
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "1\n1\n1\n1\n", "MONOTONIC_TIME readings")

    _expect_error(
        "MONOTONIC_TIME(1)",
        "MONOTONIC_TIME takes no arguments",
        "MONOTONIC_TIME arguments",
    )
