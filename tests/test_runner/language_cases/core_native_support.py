"""Shared helpers for the core built-in checks."""

from ..cli_support import expect_equal, expect_in
from .outcome import evaluate


def _expect_output(source, expected, label):
    outcome = evaluate(source)
    expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
    expect_equal(outcome.error, None, f"{label}: {outcome.describe()}")
    expect_equal(outcome.stdout, expected, label)


def _expect_error(source, fragment, label):
    outcome = evaluate(source)
    expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
    expect_in(fragment, outcome.error or "", label)


def _glad_string(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _nested_eval(levels):
    source = "1"
    for _ in range(levels):
        source = "EVAL(" + _glad_string(source) + ")"

    return source
