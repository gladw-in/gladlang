"""Sandbox for the file built-ins – confines paths to the module root, opens and writes files safely."""

from .open_file import BuiltInFunctionFilesSandboxOpenFile
from .path_checks import BuiltInFunctionFilesSandboxPathChecks
from .resolve_path import BuiltInFunctionFilesSandboxResolvePath
from .write_data import BuiltInFunctionFilesSandboxWriteData


class BuiltInFunctionFilesSandbox(
    BuiltInFunctionFilesSandboxResolvePath,
    BuiltInFunctionFilesSandboxPathChecks,
    BuiltInFunctionFilesSandboxOpenFile,
    BuiltInFunctionFilesSandboxWriteData,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionFilesSandbox"]
