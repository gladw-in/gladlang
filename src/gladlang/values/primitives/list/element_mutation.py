"""List in-place length changes: insert_element_at and pop_element_at."""

from gladlang.core.errors import RuntimeError
from gladlang.core.util.error_text import length_text, type_label
from gladlang.core.util.int_text import int_to_str
from gladlang.core.util.numbers import require_integer_number
from gladlang.core.util.settings import Settings
from gladlang.values.primitives.number import Number


class ListElementMutation:
    __slots__ = ()

    def _mutation_position(self, index, upper_bound):
        if not isinstance(index, Number) or getattr(index, "_is_null", False):
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                f"List index must be a Number, got {type_label(index)}",
                self.context,
            )

        index_value, error = require_integer_number(
            index.value,
            index.position_start,
            index.position_end,
            self.context,
            "List index",
        )

        if error:
            return None, error

        size = len(self.elements)
        if not -size <= index_value < upper_bound:
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                f"List index {int_to_str(index.value)} out of bounds "
                f"({length_text(len(self.elements))})",
                self.context,
            )

        return (index_value + size if index_value < 0 else index_value), None

    def insert_element_at(self, index, value):
        position, error = self._mutation_position(index, len(self.elements) + 1)
        if error:
            return None, error

        if len(self.elements) >= Settings.MAX_LIST_SIZE:
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                f"List size limit ({Settings.MAX_LIST_SIZE:,} elements) reached. "
                "Cannot insert more elements.",
                self.context,
            )

        self.elements.insert(position, value)
        return value, None

    def pop_element_at(self, index):
        if not self.elements:
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                "Cannot pop from an empty list",
                self.context,
            )

        position, error = self._mutation_position(index, len(self.elements))
        if error:
            return None, error

        return self.elements.pop(position), None
