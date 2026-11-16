"""Regression checks for text and diagnostics from LIST_DIR, ENV, and ATTRS."""

import os
import subprocess
import sys

import gladlang

from ..cli_support import (
    expect_equal,
    expect_in,
    make_symlink,
    temporary_directory,
)
from .outcome import evaluate


def _run(directory, source):
    return evaluate(source, directory / "main.glad")


def _list_dir_never_returns_surrogates():
    with temporary_directory() as directory:
        try:
            with open(os.path.join(os.fsencode(directory), b"bad\xff.txt"), "wb"):
                pass
        except (OSError, ValueError):
            return

        source = (
            'FOR n IN LIST_DIR(".")\n'
            '    WRITE_FILE("copy.txt", n)\n'
            "ENDFOR\n"
            'PRINTLN LEN(LIST_DIR("."))'
        )
        outcome = _run(directory, source)
        expect_equal(outcome.error, None, f"surrogate-free names: {outcome.describe()}")
        expect_equal(outcome.python_exception, None, "no Python exception")


def _env_never_returns_surrogates():
    name = b"GLADLANG_TEST_BAD_ENV"
    try:
        os.environb[name] = b"a\xffb"
    except (OSError, ValueError, AttributeError):
        return

    try:
        with temporary_directory() as directory:
            source = (
                'WRITE_FILE("out.txt", ENV("GLADLANG_TEST_BAD_ENV"))\n'
                'PRINTLN LEN(ENV("GLADLANG_TEST_BAD_ENV"))'
            )
            outcome = _run(directory, source)
            expect_equal(
                outcome.error, None, f"surrogate-free env: {outcome.describe()}"
            )
            expect_equal(outcome.stdout, "3\n", "invalid byte becomes one character")
    finally:
        del os.environb[name]


def _builtin_lists_report_error_locations():
    with temporary_directory() as directory:
        outcome = _run(directory, 'WRITE_FILE("a.txt", "x")\r\nPOP(LIST_DIR("."), 99)')
        expect_in("out of bounds", outcome.error or "", "error message")
        expect_in("line 2", outcome.error or "", "error has a location")


def _attrs_lists_statics_before_methods():
    with temporary_directory() as directory:
        source = (
            "CLASS Base\n"
            "    STATIC LET b_static = 1\n"
            "    PUBLIC FUNC b_method()\n        RETURN 1\n    ENDFUNC\n"
            "ENDCLASS\n"
            "CLASS Derived INHERITS Base\n"
            "    STATIC LET d_static = 2\n"
            "    PUBLIC FUNC d_method()\n        RETURN 2\n    ENDFUNC\n"
            "ENDCLASS\n"
            "PRINTLN ATTRS(NEW Derived())"
        )
        outcome = _run(directory, source)
        expect_equal(outcome.error, None, f"attrs order: {outcome.describe()}")
        expect_equal(
            outcome.stdout,
            '["d_static", "b_static", "d_method", "b_method"]\n',
            "statics, then methods",
        )


def _file_natives_refuse_symlinks_mid_path():
    with temporary_directory() as directory:
        root = directory / "root"
        (root / "real").mkdir(parents=True)
        (root / "real" / "n.txt").write_text("nested", encoding="utf-8")
        make_symlink(root / "alias", root / "real")
        for statement in ('READ_FILE("alias/n.txt")', 'LIST_DIR("alias")'):
            outcome = _run(root, statement)
            expect_equal(outcome.python_exception, None, f"{statement}: no crash")
            expect_in("symbolic link", outcome.error or "", statement)


def _access_switches_follow_environment_variables():
    source_root = os.path.dirname(os.path.dirname(os.path.abspath(gladlang.__file__)))
    code = (
        "from gladlang.core.util.settings import Settings;"
        "print(Settings.FILE_ACCESS_ENABLED, Settings.ENV_ACCESS_ENABLED)"
    )
    for extra, expected in (
        ({}, "False False\n"),
        ({"GLADLANG_FILE_ACCESS": "1"}, "True False\n"),
        ({"GLADLANG_ENV_ACCESS": "1"}, "False True\n"),
        ({"GLADLANG_FILE_ACCESS": "0"}, "False False\n"),
    ):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GLADLANG_")}
        env.update(extra, PYTHONPATH=source_root)
        completed = subprocess.run(
            [sys.executable, "-c", code], env=env, capture_output=True, text=True
        )
        expect_equal(completed.stdout, expected, f"switches {extra}")
