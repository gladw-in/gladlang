"""Global modules folder checks."""

import os
from pathlib import Path

from ..cli_support import (
    expect_equal,
    expect_in,
    expect_startswith,
    expect_true,
    make_symlink,
    temporary_directory,
    working_directory,
)
from .module_path_checks import _module_layout
from .outcome import evaluate, patched


def _shipped_modules(root):
    return sorted(
        os.path.relpath(os.path.join(directory, name), root).replace(os.sep, "/")
        for directory, _subdirectories, names in os.walk(root)
        for name in names
        if name.endswith(".glad")
    )


def _global_layout(directory):
    root = _module_layout(directory)
    global_root = directory / "global"
    global_root.mkdir()
    (global_root / "g.glad").write_text("EXPORT LET g = 1\n", encoding="utf-8")
    (global_root / "ok.glad").write_text("EXPORT LET ok = 2\n", encoding="utf-8")
    (directory / "global_outside.glad").write_text(
        "EXPORT LET x = 3\n", encoding="utf-8"
    )
    return root, global_root


def _resolve_global(source, root, global_root, importing_directory=None):
    from gladlang.runtime.modules.path_security import resolve_module_path

    result = resolve_module_path(
        source,
        str(importing_directory or root),
        str(root),
        None,
        None,
        None,
        global_root=str(global_root) if global_root is not None else None,
    )

    return (result.error.details if result.error else None), (
        None if result.error else result.value
    )


def _global_modules_ship_with_the_package():
    from gladlang.runtime.modules.global_modules import global_modules_root

    root = global_modules_root()
    expect_true(root is not None, "the global modules folder exists")
    expect_true(os.path.isdir(root), "it is a directory")
    expect_true(len(_shipped_modules(root)) > 0, "it contains .glad modules")


def _every_global_module_loads():
    from gladlang.runtime.modules.global_modules import global_modules_root

    root = global_modules_root()
    failures = []
    with temporary_directory() as directory:
        for module in _shipped_modules(root):
            outcome = evaluate(
                f'IMPORT * AS loaded FROM "{module}"\nPRINTLN "ok"\n',
                directory / "main.glad",
            )
            if outcome.python_exception or outcome.error or outcome.stdout != "ok\n":
                failures.append(f"{module}: {outcome.describe()}")

    expect_equal(failures, [], "every global module imports cleanly")


def _locator():
    from gladlang.runtime.modules import global_modules

    return global_modules._locate_global_modules.__wrapped__


def _no_sources(**replacements):
    from gladlang.runtime.modules import global_modules

    sources = {
        "_override_directories": lambda: [],
        "_executable_directories": lambda: [],
        "_checkout_directories": lambda: [],
        "_data_directories": lambda: [],
    }
    sources.update(replacements)
    return patched(global_modules, **sources)


def _locator_uses_the_environment_override():
    import unittest.mock

    with temporary_directory() as directory:
        (directory / "custom").mkdir()
        with unittest.mock.patch.dict(
            os.environ, {"GLADLANG_MODULES": str(directory / "custom")}
        ):
            from gladlang.runtime.modules import global_modules

            expect_equal(
                global_modules._override_directories(),
                [os.path.abspath(directory / "custom")],
                "override is read from the environment",
            )

        with unittest.mock.patch.dict(os.environ, {"GLADLANG_MODULES": "  "}):
            from gladlang.runtime.modules import global_modules

            expect_equal(global_modules._override_directories(), [], "blank override")


def _locator_prefers_the_override_over_everything():
    with temporary_directory() as directory:
        for name in ("override", "beside", "checkout", "data"):
            (directory / name).mkdir()

        with _no_sources(
            _override_directories=lambda: [str(directory / "override")],
            _executable_directories=lambda: [str(directory / "beside")],
            _checkout_directories=lambda: [str(directory / "checkout")],
            _data_directories=lambda: [str(directory / "data")],
        ):
            expect_equal(
                _locator()(), os.path.realpath(directory / "override"), "override"
            )

        with _no_sources(
            _override_directories=lambda: [str(directory / "missing")],
            _executable_directories=lambda: [str(directory / "beside")],
            _checkout_directories=lambda: [str(directory / "checkout")],
            _data_directories=lambda: [str(directory / "data")],
        ):
            expect_equal(
                _locator()(),
                os.path.realpath(directory / "beside"),
                "a missing override falls through to the executable folder",
            )

        with _no_sources(
            _checkout_directories=lambda: [str(directory / "checkout")],
            _data_directories=lambda: [str(directory / "data")],
        ):
            expect_equal(
                _locator()(), os.path.realpath(directory / "checkout"), "checkout"
            )

        with _no_sources(_data_directories=lambda: [str(directory / "data")]):
            expect_equal(_locator()(), os.path.realpath(directory / "data"), "data")

        with _no_sources():
            expect_equal(_locator()(), None, "nothing found")


def _locator_finds_the_folder_next_to_a_compiled_executable():
    from types import SimpleNamespace

    from gladlang.runtime.modules import global_modules

    with temporary_directory() as directory:
        (directory / "app" / "modules").mkdir(parents=True)
        global_modules.__compiled__ = SimpleNamespace(
            containing_dir=str(directory / "app")
        )
        try:
            expect_equal(global_modules._is_frozen(), True, "compiled build detected")
            expect_equal(
                os.path.join(str(directory / "app"), "modules")
                in global_modules._executable_directories(),
                True,
                "folder next to the executable is a candidate",
            )
            expect_equal(
                global_modules._checkout_directories(), [], "no checkout lookup"
            )
            expect_equal(global_modules._data_directories(), [], "no pip lookup")
        finally:
            del global_modules.__compiled__

        expect_equal(global_modules._executable_directories(), [], "not compiled")


def _locator_ignores_the_working_directory():
    with temporary_directory() as directory:
        (directory / "modules").mkdir()
        with working_directory(directory), _no_sources():
            expect_equal(_locator()(), None, "a modules folder in the cwd is ignored")


def _locator_finds_the_pip_data_folder():
    import sysconfig

    with temporary_directory() as directory:
        data_root = directory / "prefix"
        (data_root / "share" / "gladlang" / "modules").mkdir(parents=True)
        with patched(sysconfig, get_path=lambda name, scheme=None: str(data_root)):
            from gladlang.runtime.modules import global_modules

            found = global_modules._data_directories()

        expect_equal(
            os.path.join(str(data_root), "share", "gladlang", "modules") in found,
            True,
            "share/gladlang/modules under the data path",
        )


def _locator_finds_the_checkout_folder():
    with temporary_directory() as directory:
        package = directory / "repo" / "src" / "gladlang"
        package.mkdir(parents=True)
        (directory / "repo" / "modules").mkdir()
        (directory / "repo" / "pyproject.toml").write_text("", encoding="utf-8")
        with _patched_package_directory(package):
            from gladlang.runtime.modules import global_modules

            found = global_modules._checkout_directories()

        expect_equal(
            found,
            [os.path.join(str(directory / "repo"), "modules")],
            "top-level folder of a source checkout",
        )


def _locator_ignores_unrelated_folders():
    with temporary_directory() as directory:
        (directory / "modules").mkdir()
        package = directory / "site-packages" / "gladlang"
        package.mkdir(parents=True)
        from gladlang.runtime.modules import global_modules

        with _patched_package_directory(package):
            expect_equal(global_modules._checkout_directories(), [], "not in src")

        package = directory / "src" / "gladlang"
        package.mkdir(parents=True)
        with _patched_package_directory(package):
            expect_equal(
                global_modules._checkout_directories(), [], "src without pyproject"
            )


def _patched_package_directory(package_directory):
    from gladlang.runtime.modules import global_modules

    return patched(global_modules, _package_directory=lambda: str(package_directory))


def _global_module_key_prefix_is_recognised():
    from gladlang.runtime.modules.global_modules import is_global_module_key

    expect_equal(is_global_module_key("@modules/math.glad"), True, "global key")
    expect_equal(is_global_module_key("math.glad"), False, "local key")
    expect_equal(is_global_module_key(None), False, "not a string")


def _global_bare_name_resolves():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        error, value = _resolve_global("g.glad", root, global_root)
        expect_equal(error, None, "no error")
        expect_equal(value[1], "@modules/g.glad", "global cache key")
        expect_equal(
            Path(value[0]).resolve(),
            (global_root / "g.glad").resolve(),
            "points into the global folder",
        )


def _global_lookup_is_off_without_a_global_root():
    with temporary_directory() as directory:
        root, _global_root = _global_layout(directory)
        error, _value = _resolve_global("g.glad", root, None)
        expect_startswith(error, "Module not found: ", "no global folder")


def _global_local_file_wins():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        error, value = _resolve_global("ok.glad", root, global_root)
        expect_equal(error, None, "no error")
        expect_equal(value[1], "ok.glad", "the local file is chosen")


def _global_not_used_for_relative_paths():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        for source in ("./g.glad", "../g.glad"):
            error, _value = _resolve_global(source, root, global_root)
            expect_true(error is not None, f"{source} is not a global lookup")


def _global_path_stays_inside_the_global_root():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        error, _value = _resolve_global(
            "x/../../global_outside.glad", root, global_root
        )
        expect_equal(
            error,
            "Import path 'x/../../global_outside.glad' escapes the module root",
            "dot segments cannot leave the global folder",
        )


def _global_symlink_escape_is_blocked():
    with temporary_directory() as directory:
        root, global_root = _global_layout(directory)
        make_symlink(global_root / "link.glad", directory / "global_outside.glad")
        error, _value = _resolve_global("link.glad", root, global_root)
        expect_true(error is not None, "symlink out of the global folder")


def _global_import_runs_through_the_interpreter():
    with temporary_directory() as directory:
        _root, global_root = _global_layout(directory)
        with patched_global_root(global_root):
            outcome = evaluate(
                'IMPORT g FROM "g.glad"\nPRINTLN g\n', directory / "main.glad"
            )

        expect_equal(outcome.python_exception, None, "no Python exception")
        expect_equal(outcome.error, None, "no error")
        expect_equal(outcome.stdout, "1\n", "value from the global module")


def _global_module_can_import_its_siblings():
    with temporary_directory() as directory:
        _root, global_root = _global_layout(directory)
        (global_root / "a.glad").write_text(
            'IMPORT v FROM "./b.glad"\nIMPORT v AS w FROM "b.glad"\n'
            "EXPORT LET total = v + w\n",
            encoding="utf-8",
        )
        (global_root / "b.glad").write_text("EXPORT LET v = 21\n", encoding="utf-8")
        with patched_global_root(global_root):
            outcome = evaluate(
                'IMPORT total FROM "a.glad"\nPRINTLN total\n',
                directory / "main.glad",
            )

        expect_equal(outcome.error, None, "no error")
        expect_equal(outcome.stdout, "42\n", "siblings resolve inside the folder")


def _global_module_cannot_leave_the_global_root():
    with temporary_directory() as directory:
        _root, global_root = _global_layout(directory)
        (global_root / "a.glad").write_text(
            'IMPORT x FROM "../global_outside.glad"\nEXPORT LET y = x\n',
            encoding="utf-8",
        )
        with patched_global_root(global_root):
            outcome = evaluate(
                'IMPORT y FROM "a.glad"\nPRINTLN y\n', directory / "main.glad"
            )

        expect_equal(outcome.python_exception, None, "no Python exception")
        expect_in("escapes the module root", outcome.error or "", "confined")


def _global_and_local_modules_do_not_share_a_cache_entry():
    with temporary_directory() as directory:
        _root, global_root = _global_layout(directory)
        (directory / "m.glad").write_text(
            'EXPORT LET who = "local"\n', encoding="utf-8"
        )
        (global_root / "m.glad").write_text(
            'EXPORT LET who = "global"\n', encoding="utf-8"
        )
        (global_root / "g2.glad").write_text(
            'IMPORT who AS inner FROM "./m.glad"\nEXPORT LET inner_who = inner\n',
            encoding="utf-8",
        )
        source = (
            'IMPORT who FROM "./m.glad"\n'
            'IMPORT inner_who FROM "g2.glad"\n'
            'PRINTLN who + " " + inner_who\n'
        )
        with patched_global_root(global_root):
            outcome = evaluate(source, directory / "main.glad")

        expect_equal(outcome.error, None, "no error")
        expect_equal(outcome.stdout, "local global\n", "two different modules")


def _global_missing_folder_is_reported_as_not_found():
    with temporary_directory() as directory:
        with patched_global_root(None):
            outcome = evaluate('IMPORT g FROM "g.glad"\n', directory / "main.glad")

        expect_equal(outcome.python_exception, None, "no Python exception")
        expect_in("Module not found: 'g.glad'", outcome.error or "", "not found")


def patched_global_root(global_root):
    from gladlang.runtime.modules import global_modules

    return patched(
        global_modules,
        global_modules_root=lambda: None if global_root is None else str(global_root),
    )
