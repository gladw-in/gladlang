"""Process built-in routes – EXIT, EPRINT, ENV, and CLEAR."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchProcess:
    __slots__ = ()

    def _route_process(self, arguments, interpreter, call_context, calling_context):
        if self.name == "EXIT":
            return self._execute_exit(arguments, call_context, calling_context)
        elif self.name == "EPRINT":
            return self._execute_eprint(arguments, call_context, calling_context)
        elif self.name == "ENV":
            return self._execute_env(arguments, call_context, calling_context)
        elif self.name == "CLEAR":
            return self._execute_clear(arguments, call_context, calling_context)

        return NOT_ROUTED
