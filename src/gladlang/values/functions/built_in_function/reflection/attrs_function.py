"""Built-in: ATTRS (list the member names the caller can read from a target)."""

from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.list import List
from gladlang.values.primitives.string import String


class BuiltInFunctionAttrs:
    __slots__ = ()

    def _execute_attrs(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments(["target"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        target, error = self._reflection_target(arguments[0], "ATTRS", call_context)
        if error:
            return result.failure(error)

        names = []
        for name in dict.fromkeys(self._candidate_attribute_names(target)):
            token, error = self._member_token(name, call_context)
            if error:
                continue

            if target.get_attribute(token, call_context)[1] is None:
                names.append(String(name))

        listing = List(names)
        listing.set_context(call_context).set_position(
            self.position_start, self.position_end
        )

        return result.success(listing)
