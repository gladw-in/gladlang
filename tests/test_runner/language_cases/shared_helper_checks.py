"""Checks for tests/modules/check_helpers.glad, including the failure paths."""

from pathlib import Path

from ..cli_support import expect_equal
from .outcome import evaluate

TESTS_DIR = Path(__file__).resolve().parents[2]

HEADER = (
    'IMPORT check, must_raise, must_raise_prefix FROM "./modules/check_helpers.glad"\n'
)


def _run(body):
    return evaluate(HEADER + body, TESTS_DIR / "_shared_helper_probe.glad")


def _check_reports_pass_and_fail():
    outcome = _run(
        'check("truthy number", 1)\n'
        'check("falsy zero", 0)\n'
        'check("falsy null", NULL)\n'
        'check("truthy string", "x")\n'
        'check("empty list is falsy", [])\n'
    )
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, "no error")
    expect_equal(
        outcome.stdout,
        "PASS: truthy number\n"
        "FAIL: falsy zero\n"
        "FAIL: falsy null\n"
        "PASS: truthy string\n"
        "FAIL: empty list is falsy\n",
        "check output",
    )


def _must_raise_reports_pass_and_fail():
    outcome = _run(
        'must_raise("division", FUNC() RETURN 1 / 0 ENDFUNC)\n'
        'must_raise("no error", FUNC() RETURN 1 ENDFUNC)\n'
        'must_raise("throws text", FUNC() THROW "boom" ENDFUNC)\n'
    )
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, "no error")
    expect_equal(
        outcome.stdout,
        "PASS: division -> Division by zero\n"
        "FAIL: no error did not raise\n"
        "PASS: throws text -> boom\n",
        "must_raise output",
    )


def _must_raise_prefix_reports_pass_and_fail():
    outcome = _run(
        'must_raise_prefix("right start", FUNC() THROW "disk error: gone" ENDFUNC, "disk error")\n'
        'must_raise_prefix("wrong start", FUNC() THROW "other" ENDFUNC, "disk error")\n'
        'must_raise_prefix("no error", FUNC() RETURN 1 ENDFUNC, "disk error")\n'
        'must_raise_prefix("message shorter than the prefix", FUNC() THROW "d" ENDFUNC, "disk error")\n'
    )
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.error, None, "no error")
    expect_equal(
        outcome.stdout,
        "PASS: right start -> disk error...\n"
        "FAIL: wrong start wrong message: other\n"
        "FAIL: no error did not raise\n"
        "FAIL: message shorter than the prefix wrong message: d\n",
        "must_raise_prefix output",
    )


def _helpers_keep_going_after_a_failure():
    outcome = _run(
        'check("first", 0)\n'
        'must_raise("second", FUNC() RETURN 1 ENDFUNC)\n'
        'check("third", 1)\n'
    )
    expect_equal(
        outcome.stdout,
        "FAIL: first\nFAIL: second did not raise\nPASS: third\n",
        "later checks still run",
    )
