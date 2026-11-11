"""File built-in routes – READ_FILE, WRITE_FILE, DELETE_FILE, LIST_DIR, FILE_EXISTS, IS_DIR, FILE_SIZE, MKDIR, RENAME, READ_BYTES, and WRITE_BYTES."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchFile:
    __slots__ = ()

    def _route_file(self, arguments, interpreter, call_context, calling_context):
        if self.name == "READ_FILE":
            return self._execute_read_file(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "WRITE_FILE":
            return self._execute_write_file(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "DELETE_FILE":
            return self._execute_delete_file(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "LIST_DIR":
            return self._execute_list_dir(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "FILE_EXISTS":
            return self._execute_file_exists(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "IS_DIR":
            return self._execute_is_dir(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "FILE_SIZE":
            return self._execute_file_size(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "MKDIR":
            return self._execute_mkdir(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "RENAME":
            return self._execute_rename(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "READ_BYTES":
            return self._execute_read_bytes(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "WRITE_BYTES":
            return self._execute_write_bytes(
                arguments, call_context, calling_context, interpreter
            )

        return NOT_ROUTED
