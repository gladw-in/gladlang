"""General built-in routes – INPUT, STR, INT, FLOAT, BOOL, LEN, PRINTF, SPRINTF, APPLY, EVAL, CLASS_NAME, ARGS, ISNAN, ISINFINITY, FLUSH, and READ_STDIN."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchGeneral:
    __slots__ = ()

    def _route_general(self, arguments, interpreter, call_context, calling_context):
        if self.name == "INPUT":
            return self._execute_input(arguments, call_context)
        elif self.name == "STR":
            return self._execute_str(arguments, call_context, calling_context)
        elif self.name == "INT":
            return self._execute_int(arguments, call_context, calling_context)
        elif self.name == "FLOAT":
            return self._execute_float(arguments, call_context, calling_context)
        elif self.name == "BOOL":
            return self._execute_bool(arguments, call_context, calling_context)
        elif self.name == "LEN":
            return self._execute_len(arguments, call_context, calling_context)
        elif self.name == "PRINTF":
            return self._execute_printf(arguments, call_context, calling_context)
        elif self.name == "SPRINTF":
            return self._execute_sprintf(arguments, call_context, calling_context)
        elif self.name == "APPLY":
            return self._execute_apply(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "EVAL":
            return self._execute_eval(
                arguments, call_context, calling_context, interpreter
            )
        elif self.name == "CLASS_NAME":
            return self._execute_class_name(arguments, call_context, calling_context)
        elif self.name == "ARGS":
            return self._execute_args(arguments, call_context, calling_context)
        elif self.name == "ISNAN":
            return self._execute_isnan(arguments, call_context, calling_context)
        elif self.name == "ISINFINITY":
            return self._execute_isinfinity(arguments, call_context, calling_context)
        elif self.name == "FLUSH":
            return self._execute_flush(arguments, call_context, calling_context)
        elif self.name == "READ_STDIN":
            return self._execute_read_stdin(arguments, call_context, calling_context)

        return NOT_ROUTED
