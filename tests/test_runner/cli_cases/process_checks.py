"""Checks for the EXIT, EPRINT, and ENV built-ins."""

import os
from contextlib import contextmanager

from ..cli_support import expect_equal, run_cli
from .support import _ok

ENV_NAME = "GLADLANG_TEST_ENV_VALUE"
UNSET_NAME = "GLADLANG_TEST_ENV_UNSET"

EXIT_CASES = [
    ("default code", 'PRINT "before"\nEXIT()\nPRINT "after"', 0, "before"),
    ("custom code, stdout flushed", 'PRINT "partial"\nEXIT(7)', 7, "partial"),
    ("not catchable", 'TRY\n EXIT(3)\nCATCH e\n PRINT "caught"\nENDTRY', 3, ""),
    ("skips finally", 'TRY\n EXIT(5)\nFINALLY\n PRINT "finally"\nENDTRY', 5, ""),
    (
        "nested tail calls",
        "FUNC f()\n RETURN EXIT(4)\nENDFUNC\nFUNC g()\n RETURN f()\nENDFUNC\ng()",
        4,
        "",
    ),
]

BAD_EXIT_ARGUMENTS = [
    ("256", "EXIT code must be between 0 and 255, got 256"),
    ("-1", "EXIT code must be between 0 and 255, got -1"),
    ("1.5", "Argument to EXIT must be an integer"),
    ('"x"', "Argument to EXIT must be a Number, got String"),
    ("NULL", "Argument to EXIT must be a Number, got NULL"),
    ("1, 2", "EXIT takes at most 1 argument (code)"),
]


@contextmanager
def _environment(name, value):
    saved = os.environ.get(name)
    if value is None:
        os.environ.pop(name, None)
    else:
        os.environ[name] = value

    try:
        yield
    finally:
        if saved is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = saved


def _exit_codes():
    for label, source, code, output in EXIT_CASES:
        result = run_cli([source])
        expect_equal(result.returncode, code, f"EXIT {label}: {result.describe()}")
        expect_equal(result.stdout, output, f"EXIT {label}: stdout")
        expect_equal(result.stderr, "", f"EXIT {label}: stderr")


def _exit_rejects_bad_arguments():
    for argument, message in BAD_EXIT_ARGUMENTS:
        source = f"TRY\n EXIT({argument})\nCATCH e\n PRINT e\nENDTRY"
        result = run_cli([source])
        _ok(result, f"EXIT({argument})")
        expect_equal(result.stdout, message, f"EXIT({argument}) message")


def _os_exit_ends_the_program():
    for code in (0, 3):
        result = run_cli(
            [f'IMPORT os_exit FROM "os.glad"\nPRINT "a"\nos_exit({code})\nPRINT "b"']
        )
        expect_equal(result.returncode, code, f"os_exit({code}): {result.describe()}")
        expect_equal(result.stdout, "a", f"os_exit({code}) stops the program")
        expect_equal(result.stderr, "", f"os_exit({code}) stderr")


def _testing_finish_ends_the_program():
    rule = "-" * 40
    cases = (
        (
            'FUNC t()\n  test_assert(1, "m")\nENDFUNC\n'
            'test_run("a", t)\ntest_finish()\nPRINT "after"',
            0,
            f"PASS   a\n{rule}\nAll 1 tests passed\n",
        ),
        (
            'FUNC t()\n  test_assert(0, "m")\nENDFUNC\n'
            'test_run("a", t)\ntest_finish()\nPRINT "after"',
            1,
            f"FAIL   a\n       m: condition is not true\n{rule}\n0 passed, 1 failed (of 1)\n  - a\n",
        ),
    )
    for body, code, output in cases:
        result = run_cli(
            ['IMPORT test_assert, test_run, test_finish FROM "testing.glad"\n' + body]
        )
        expect_equal(result.returncode, code, f"test_finish: {result.describe()}")
        expect_equal(result.stdout, output, f"test_finish ({code}) stdout")
        expect_equal(result.stderr, "", f"test_finish ({code}) stderr")


def _eprint_writes_to_stderr():
    result = run_cli(['PRINTLN "out"\nEPRINT("err")\nEPRINT(42)\nEPRINT([1, "a"])'])
    expect_equal(result.returncode, 0, f"EPRINT exit code ({result.describe()})")
    expect_equal(result.stdout, "out\n", "EPRINT leaves stdout alone")
    expect_equal(result.stderr, 'err\n42\n[1, "a"]\n', "EPRINT stderr")


def _env_reads_variables():
    source = (
        f'PRINTLN ENV("{ENV_NAME}")\n'
        f'PRINTLN ENV("{UNSET_NAME}")\n'
        f'PRINTLN ENV("{UNSET_NAME}", "fallback")'
    )
    with _environment(UNSET_NAME, None), _environment(ENV_NAME, "caf\u00e9 value"):
        result = run_cli([source])

    _ok(result, "ENV")
    expect_equal(result.stdout, "caf\u00e9 value\nnull\nfallback\n", "ENV output")
