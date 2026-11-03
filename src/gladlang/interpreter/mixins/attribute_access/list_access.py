"""Visitors for subscript read and write (including compound assignment)."""

from gladlang.core.util.error_text import (
    explain_binary,
    explain_index,
    null_left_operand_error,
)
from gladlang.runtime.runtime_result import RuntimeResult


class InterpreterListAccess:
    def visit_ListAccessNode(self, node, context):
        result = RuntimeResult()

        list_value = result.register(self.visit(node.list_node, context))
        if result.error:
            return result

        index_value = result.register(self.visit(node.index_node, context))
        if result.error:
            return result

        element, error = list_value.get_element_at(index_value)
        if error:
            explain_index(error, list_value, index_value, node=node)
            error.position_start = node.position_start
            error.position_end = node.position_end
            return result.failure(error)

        return result.success(
            element.set_position(node.position_start, node.position_end)
        )

    def visit_ListSetNode(self, node, context):
        result = RuntimeResult()

        list_value = result.register(self.visit(node.list_node, context))
        if result.error:
            return result

        index_value = result.register(self.visit(node.index_node, context))
        if result.error:
            return result

        if node.compound_operator is not None:
            old_value, error = list_value.get_element_at(index_value)
            if error:
                explain_index(error, list_value, index_value, node=node)
                error.position_start = node.position_start
                error.position_end = node.position_end
                return result.failure(error)

            right_hand_side_value = result.register(
                self.visit(node.value_node, context)
            )

            if result.error:
                return result

            operator = self._binary_operator_dispatch.get(node.compound_operator)
            error = null_left_operand_error(
                node.compound_operator,
                old_value,
                right_hand_side_value,
                node.position_start,
                node.position_end,
                context,
            )
            if error:
                return result.failure(error)

            value_to_set, error = operator(old_value, right_hand_side_value)
            if error:
                explain_binary(
                    error, node.compound_operator, old_value, right_hand_side_value
                )
                return result.failure(error)
        else:
            value_to_set = result.register(self.visit(node.value_node, context))
            if result.error:
                return result

        new_value, error = list_value.set_element_at(index_value, value_to_set)
        if error:
            explain_index(error, list_value, index_value, writing=True, node=node)
            error.position_start = node.position_start
            error.position_end = node.position_end
            return result.failure(error)

        return result.success(new_value)
