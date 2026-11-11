"""File built-ins – READ_FILE, WRITE_FILE, DELETE_FILE, LIST_DIR, FILE_EXISTS, IS_DIR, FILE_SIZE, MKDIR, RENAME, READ_BYTES, and WRITE_BYTES, confined to the module root."""

from .delete_file import BuiltInFunctionDeleteFile
from .file_exists import BuiltInFunctionFileExists
from .file_size import BuiltInFunctionFileSize
from .is_dir import BuiltInFunctionIsDir
from .list_dir import BuiltInFunctionListDir
from .mkdir import BuiltInFunctionMkdir
from .read_bytes import BuiltInFunctionReadBytes
from .read_file import BuiltInFunctionReadFile
from .rename import BuiltInFunctionRename
from .sandbox import BuiltInFunctionFilesSandbox
from .write_bytes import BuiltInFunctionWriteBytes
from .write_file import BuiltInFunctionWriteFile


class BuiltInFunctionFiles(
    BuiltInFunctionReadFile,
    BuiltInFunctionWriteFile,
    BuiltInFunctionDeleteFile,
    BuiltInFunctionListDir,
    BuiltInFunctionFileExists,
    BuiltInFunctionIsDir,
    BuiltInFunctionFileSize,
    BuiltInFunctionMkdir,
    BuiltInFunctionRename,
    BuiltInFunctionReadBytes,
    BuiltInFunctionWriteBytes,
    BuiltInFunctionFilesSandbox,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionFiles"]
