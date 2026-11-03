"""Visitor for call expressions: evaluates the callee and arguments, then executes."""

from gladlang.core.util.error_text import explain_call
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.functions.base_function import BaseFunction
from gladlang.values.classes.class_ import Class


class InterpreterCall:
    def visit_CallNode(self, node, context):
        result = RuntimeResult()

        callee = result.register(self.visit(node.node_to_call, context))
        if result.error:
            return result

        return self._call_value(callee, node, context)

    def _call_value(self, callee, node, context):
        result = RuntimeResult()

        if callee.context is None or isinstance(callee, Class):
            callee = callee.copy()
            callee.set_context(context)

        callee = callee.set_position(node.position_start, node.position_end)

        arguments = []
        for argument_node in node.argument_nodes:
            arguments.append(result.register(self.visit(argument_node, context)))
            if result.error:
                return result

        return_value = result.register(callee.execute(arguments, self, context))
        if result.error:
            if not isinstance(callee, BaseFunction):
                explain_call(result.error, callee, node)

            return result

        return result.success(return_value)
