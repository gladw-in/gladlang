"""Collection built-in routes – INSERT, POP, DELETE, and UNICODE."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchCollection:
    __slots__ = ()

    def _route_collection(self, arguments, interpreter, call_context, calling_context):
        if self.name == "INSERT":
            return self._execute_insert(arguments, call_context, calling_context)
        elif self.name == "POP":
            return self._execute_pop(arguments, call_context, calling_context)
        elif self.name == "DELETE":
            return self._execute_delete(arguments, call_context, calling_context)
        elif self.name == "UNICODE":
            return self._execute_unicode(arguments, call_context, calling_context)

        return NOT_ROUTED
