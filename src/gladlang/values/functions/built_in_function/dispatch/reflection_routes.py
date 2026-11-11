"""Reflection built-in routes – GETATTR, SETATTR, and ATTRS."""

from .not_routed import NOT_ROUTED


class BuiltInFunctionDispatchReflection:
    __slots__ = ()

    def _route_reflection(self, arguments, interpreter, call_context, calling_context):
        if self.name == "GETATTR":
            return self._execute_getattr(arguments, call_context, calling_context)
        elif self.name == "SETATTR":
            return self._execute_setattr(arguments, call_context, calling_context)
        elif self.name == "ATTRS":
            return self._execute_attrs(arguments, call_context, calling_context)

        return NOT_ROUTED
