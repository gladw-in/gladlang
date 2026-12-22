"""Folder import checks: a folder with an index.glad can be imported by its name."""

from ..cli_support import expect_equal, make_symlink, temporary_directory
from .global_module_checks import (
    _global_layout,
    _resolve_global,
    patched_global_root,
)
from .module_path_checks import _module_layout, _resolve
from .outcome import evaluate


def _folder_layout(directory):
    root = _module_layout(directory)
    (root / "pkg").mkdir()
    (root / "pkg" / "index.glad").write_text(
        'IMPORT part FROM "./part.glad"\nEXPORT part\n', encoding="utf-8"
    )
    (root / "pkg" / "part.glad").write_text("EXPORT LET part = 42\n", encoding="utf-8")
    (root / "dup").mkdir()
    (root / "dup" / "index.glad").write_text("EXPORT LET w = 1\n", encoding="utf-8")
    (root / "dup.glad").write_text("EXPORT LET w = 2\n", encoding="utf-8")
    (root / "empty").mkdir()
    return root


def _folder_name_resolves_to_its_index():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        error, value = _resolve("pkg", root)
        expect_equal(error, None, "no error")
        expect_equal(value[1], "pkg/index.glad", "cache key is the index file")
        expect_equal(_resolve("./pkg", root)[1][1], "pkg/index.glad", "with ./")
        expect_equal(_resolve("pkg/", root)[1][1], "pkg/index.glad", "trailing slash")


def _folder_with_extension_falls_back_to_its_index():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        expect_equal(
            _resolve("pkg.glad", root)[1][1],
            "pkg/index.glad",
            "pkg.glad finds pkg/index.glad when there is no pkg.glad",
        )
        expect_equal(
            _resolve("pkg/index.glad", root)[1][1],
            "pkg/index.glad",
            "the index can still be named directly",
        )


def _a_real_file_wins_over_a_folder_of_the_same_name():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        expect_equal(_resolve("dup.glad", root)[1][1], "dup.glad", "dup.glad")
        expect_equal(_resolve("dup", root)[1][1], "dup.glad", "dup")
        expect_equal(
            _resolve("dup/index.glad", root)[1][1], "dup/index.glad", "explicit index"
        )


def _a_folder_without_an_index_is_rejected():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        expect_equal(
            _resolve("empty", root)[0],
            "Import path 'empty' must point to a '.glad' file",
            "no index.glad",
        )
        expect_equal(
            _resolve("nothing", root)[0],
            "Import path 'nothing' must point to a '.glad' file",
            "no such folder",
        )


def _a_folder_cannot_leave_the_root():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        (directory / "outside" / "index.glad").write_text(
            "EXPORT LET x = 1\n", encoding="utf-8"
        )
        expect_equal(
            _resolve("../outside", root)[0],
            "Import path '../outside' escapes the module root",
            "folder outside the root",
        )
        make_symlink(root / "linked", directory / "outside")
        expect_equal(
            _resolve("linked", root)[0],
            "Import path 'linked' escapes the module root",
            "symlinked folder pointing outside the root",
        )


def _folder_import_runs_through_the_interpreter():
    with temporary_directory() as directory:
        root = _folder_layout(directory)
        source = (
            'IMPORT * AS a FROM "./pkg"\n'
            'IMPORT * AS b FROM "./pkg.glad"\n'
            'IMPORT part FROM "pkg/index.glad"\n'
            "PRINTLN a.part\n"
            "PRINTLN b.part\n"
            "PRINTLN part\n"
            "PRINTLN a IS b\n"
        )
        outcome = evaluate(source, root / "main.glad")
        expect_equal(outcome.python_exception, None, "no Python exception")
        expect_equal(outcome.error, None, "no error")
        expect_equal(
            outcome.stdout, "42\n42\n42\n1\n", "all three spellings load one module"
        )


def _global_folder_resolves_by_bare_name():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        (global_root / "lib").mkdir()
        (global_root / "lib" / "index.glad").write_text(
            "EXPORT LET lib = 7\n", encoding="utf-8"
        )
        for spelling in ("lib", "lib.glad"):
            error, value = _resolve_global(spelling, root, global_root)
            expect_equal(error, None, f"{spelling}: no error")
            expect_equal(value[1], "@modules/lib/index.glad", f"{spelling}: key")

        with patched_global_root(global_root):
            outcome = evaluate(
                'IMPORT lib FROM "lib"\nPRINTLN lib\n', directory / "main.glad"
            )

        expect_equal(outcome.error, None, "no error")
        expect_equal(outcome.stdout, "7\n", "value from the global folder")


FOLDER_IMPORT_CHECKS = [
    ("folder_name_resolves_to_index", _folder_name_resolves_to_its_index),
    (
        "folder_with_extension_falls_back",
        _folder_with_extension_falls_back_to_its_index,
    ),
    ("folder_file_wins_over_folder", _a_real_file_wins_over_a_folder_of_the_same_name),
    ("folder_without_index_rejected", _a_folder_without_an_index_is_rejected),
    ("folder_cannot_leave_the_root", _a_folder_cannot_leave_the_root),
    ("folder_import_through_interpreter", _folder_import_runs_through_the_interpreter),
    ("folder_global_bare_name", _global_folder_resolves_by_bare_name),
]
