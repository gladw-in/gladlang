"""Checks for STRFTIME."""

import time

from gladlang.core.util.settings import Settings

from ..cli_support import expect_equal
from .outcome import evaluate, patched
from .time_native_support import (
    TIMESTAMPS,
    _expect_error,
    _glad_string,
    _reference_strftime,
)


def _strftime_matches_the_system_clock():
    formats = (
        "%Y-%m-%d %H:%M:%S",
        "%y%m%d",
        "%A %B %j %%",
        "%a %b %d %I %p",
        "plain text",
        "",
        "%H:%M é 日本 😀",
    )
    for timestamp in TIMESTAMPS:
        parts = time.localtime(timestamp)
        for format_string in formats:
            source = f"PRINT STRFTIME({timestamp!r}, {_glad_string(format_string)})"
            outcome = evaluate(source)
            expect_equal(outcome.python_exception, None, f"{source}: no exception")
            expect_equal(outcome.error, None, f"{source}: {outcome.describe()}")
            expect_equal(
                outcome.stdout,
                _reference_strftime(format_string, parts),
                f"STRFTIME({timestamp!r}, {format_string!r})",
            )


def _strftime_accepts_every_portable_directive():
    directives = "aAbBcdHIjmMpSUwWxXyYzZ%"
    format_string = " ".join(f"%{name}" for name in directives)
    parts = time.localtime(1_700_000_000)
    outcome = evaluate(f"PRINT STRFTIME(1700000000, {_glad_string(format_string)})")
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, time.strftime(format_string, parts), "all directives")

    for name in directives:
        single = evaluate(f'PRINT STRFTIME(1700000000, "%{name}")')
        expect_equal(single.error, None, f"%{name}: {single.describe()}")
        expect_equal(single.stdout, time.strftime(f"%{name}", parts), f"%{name}")


def _strftime_agrees_with_local_time():
    source = (
        "LET stamp = 1700000000\n"
        "LET p = LOCAL_TIME(stamp)\n"
        'LET text = STRFTIME(stamp, "%Y-%m-%d %H:%M:%S")\n'
        'LET built = SPRINTF("%d-%s-%s %s:%s:%s", p["year"],'
        ' STRFTIME(stamp, "%m"), STRFTIME(stamp, "%d"),'
        ' STRFTIME(stamp, "%H"), STRFTIME(stamp, "%M"), STRFTIME(stamp, "%S"))\n'
        "PRINTLN text == built\n"
        'PRINTLN STRFTIME(stamp, "%j") == STR(p["yearday"]) OR '
        'STRFTIME(stamp, "%j") == "0" + STR(p["yearday"])\n'
    )
    outcome = evaluate(source)
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "1\n1\n", "STRFTIME and LOCAL_TIME agree")


def _strftime_enforces_its_limits():
    limit = Settings.MAX_STRFTIME_FORMAT_LENGTH
    exact = evaluate(f'PRINT LEN(STRFTIME(0, "x" * {limit}))')
    expect_equal(exact.stdout, str(limit), "a format of exactly the limit")
    _expect_error(
        f'STRFTIME(0, "x" * {limit + 1})',
        f"STRFTIME format exceeds maximum allowed length ({limit:,} chars)",
        "one character over the format limit",
    )

    with patched(Settings, MAX_STRING_SIZE=5):
        _expect_error(
            'STRFTIME(0, "%Y-%m-%d")',
            "STRFTIME result exceeds maximum allowed size (5 chars)",
            "result limit",
        )
        ok = evaluate('PRINT STRFTIME(0, "%Y")')
        expect_equal(len(ok.stdout), 4, "a result within the limit")
