"""Resolves an IMPORT source string to an absolute path confined to the module root or the global modules folder."""

import os

from gladlang.core.errors import RuntimeError
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.core.util.settings import Settings


def _is_inside(root_path, real_path):
    try:
        return os.path.commonpath([root_path, real_path]) == root_path
    except ValueError:
        return False


def _is_bare(source_path):
    first_segment = source_path.replace("\\", "/").split("/", 1)[0]
    return first_segment not in (".", "..")


def _strip_extension(source_path):
    if source_path.lower().endswith(Settings.SOURCE_EXTENSION):
        return source_path[: -len(Settings.SOURCE_EXTENSION)]
    return source_path


def _locate_module_file(candidate_path, has_extension):
    if has_extension and os.path.isfile(candidate_path):
        return candidate_path

    stem = _strip_extension(candidate_path)

    if not has_extension and os.path.isfile(stem + Settings.SOURCE_EXTENSION):
        return stem + Settings.SOURCE_EXTENSION

    folders = [stem]
    if has_extension:
        folders.append(candidate_path)

    for folder in folders:
        index_path = os.path.join(folder, Settings.INDEX_FILENAME)
        if os.path.isdir(folder) and os.path.isfile(index_path):
            return index_path

    return None


def _cache_key(root_path, real_path, prefix=""):
    return prefix + os.path.relpath(real_path, root_path).replace(os.sep, "/")


def resolve_module_path(
    source_path,
    importing_directory,
    module_root,
    position_start,
    position_end,
    error_context,
    global_root=None,
):
    result = RuntimeResult()

    if not isinstance(source_path, str) or source_path == "":
        return result.failure(
            RuntimeError(
                position_start,
                position_end,
                "Import path must be a non-empty string",
                error_context,
            )
        )

    if "\x00" in source_path:
        return result.failure(
            RuntimeError(
                position_start,
                position_end,
                "Invalid import path",
                error_context,
            )
        )

    if os.path.isabs(source_path):
        return result.failure(
            RuntimeError(
                position_start,
                position_end,
                "Absolute import paths are not allowed",
                error_context,
            )
        )

    has_extension = source_path.lower().endswith(Settings.SOURCE_EXTENSION)

    module_root_path = os.path.realpath(module_root)
    global_root_path = os.path.realpath(global_root) if global_root else None
    key_prefix = (
        Settings.GLOBAL_MODULE_KEY_PREFIX
        if module_root_path == global_root_path
        else ""
    )

    candidate_path = os.path.normpath(os.path.join(importing_directory, source_path))

    located_path = _locate_module_file(candidate_path, has_extension)
    real_candidate_path = os.path.realpath(located_path or candidate_path)
    inside_root = _is_inside(module_root_path, real_candidate_path)

    if inside_root and located_path is not None:
        return result.success(
            (
                located_path,
                _cache_key(module_root_path, real_candidate_path, key_prefix),
            )
        )

    if (
        global_root_path is not None
        and module_root_path != global_root_path
        and _is_bare(source_path)
    ):
        global_candidate_path = os.path.normpath(
            os.path.join(global_root_path, source_path)
        )
        global_located_path = _locate_module_file(global_candidate_path, has_extension)
        real_global_path = os.path.realpath(
            global_located_path or global_candidate_path
        )

        if _is_inside(global_root_path, real_global_path) and global_located_path:
            return result.success(
                (
                    global_located_path,
                    _cache_key(
                        global_root_path,
                        real_global_path,
                        Settings.GLOBAL_MODULE_KEY_PREFIX,
                    ),
                )
            )

    if not has_extension and located_path is None:
        return result.failure(
            RuntimeError(
                position_start,
                position_end,
                f"Import path '{source_path}' must point to a '.glad' file",
                error_context,
            )
        )

    if not inside_root:
        return result.failure(
            RuntimeError(
                position_start,
                position_end,
                f"Import path '{source_path}' escapes the module root",
                error_context,
            )
        )

    return result.failure(
        RuntimeError(
            position_start,
            position_end,
            f"Module not found: '{source_path}'",
            error_context,
        )
    )
