"""Locates the global modules folder: an explicit override, the folder next to the executable, a source checkout's top-level folder, or the folder installed by pip (in that order)."""

import os
import shutil
import sys
import sysconfig
from functools import lru_cache

from gladlang.core.util.settings import Settings


def _package_directory():
    import gladlang

    return os.path.dirname(os.path.abspath(gladlang.__file__))


def _is_frozen():
    return "__compiled__" in globals() or bool(getattr(sys, "frozen", False))


def _override_directories():
    value = os.environ.get(Settings.GLOBAL_MODULES_ENV, "").strip()
    return [os.path.abspath(value)] if value else []


def _program_path():
    program = sys.argv[0] if sys.argv else ""
    if not program:
        return None

    if os.sep in program or (os.altsep and os.altsep in program):
        return os.path.realpath(program)

    found = shutil.which(program)
    return os.path.realpath(found) if found else None


def _executable_directories():
    if not _is_frozen():
        return []

    directories = []
    compiled = globals().get("__compiled__")
    containing_directory = getattr(compiled, "containing_dir", None)
    if containing_directory:
        directories.append(containing_directory)

    program = _program_path()
    if program:
        directories.append(os.path.dirname(program))

    directories.append(os.path.dirname(os.path.abspath(sys.executable)))

    return [
        os.path.join(directory, Settings.GLOBAL_MODULES_DIRNAME)
        for directory in directories
    ]


def _checkout_directories():
    if _is_frozen():
        return []

    source_directory = os.path.dirname(_package_directory())
    if os.path.basename(source_directory) != "src":
        return []

    repository_directory = os.path.dirname(source_directory)
    if not os.path.isfile(os.path.join(repository_directory, "pyproject.toml")):
        return []

    return [os.path.join(repository_directory, Settings.GLOBAL_MODULES_DIRNAME)]


def _data_directories():
    if _is_frozen():
        return []

    schemes = [None]
    try:
        schemes.append(sysconfig.get_preferred_scheme("user"))
    except (AttributeError, KeyError, ValueError):
        pass

    directories = []
    for scheme in schemes:
        try:
            base = (
                sysconfig.get_path("data")
                if scheme is None
                else sysconfig.get_path("data", scheme)
            )
        except (KeyError, ValueError):
            continue

        if base:
            directories.append(os.path.join(base, *Settings.GLOBAL_MODULES_DATA_PARTS))

    return directories


@lru_cache(maxsize=1)
def _locate_global_modules():
    for source in (
        _override_directories,
        _executable_directories,
        _checkout_directories,
        _data_directories,
    ):
        for candidate in source():
            if os.path.isdir(candidate):
                return os.path.realpath(candidate)

    return None


def global_modules_root():
    return _locate_global_modules()


def is_global_module_key(cache_key):
    return isinstance(cache_key, str) and cache_key.startswith(
        Settings.GLOBAL_MODULE_KEY_PREFIX
    )
