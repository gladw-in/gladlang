"""Built-in: ARGS (the command-line arguments passed to the script, as a List of Strings)."""

from gladlang.core.util.script_arguments import get_script_arguments
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.list import List
from gladlang.values.primitives.string import String


class BuiltInFunctionArgs:
    __slots__ = ()

    def _execute_args(self, arguments, call_context, calling_context):
        result = RuntimeResult()
        result.register(
            self.check_arguments([], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        script_arguments = List(
            [String(self._text_from_system(text)) for text in get_script_arguments()]
        )

        script_arguments.set_context(call_context).set_position(
            self.position_start, self.position_end
        )

        return result.success(script_arguments)
