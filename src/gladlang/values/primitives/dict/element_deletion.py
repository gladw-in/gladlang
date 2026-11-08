"""Dict key removal: delete_element_at."""

from gladlang.core.errors import RuntimeError
from gladlang.core.util.error_text import type_label
from gladlang.core.util.int_text import int_to_str
from gladlang.values.primitives.number import Number
from gladlang.values.primitives.string import String
from gladlang.core.util.settings import Settings


class DictElementDeletion:
    __slots__ = ()

    def _deletion_key_text(self, key):
        if getattr(key, "_is_null", False):
            return "null"

        return int_to_str(key.value)[: Settings.MAX_ERROR_NAME_DISPLAY]

    def delete_element_at(self, key):
        if not isinstance(key, (Number, String)):
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                f"Key must be a Number or String, got {type_label(key)}",
                self.context,
            )

        value = self.elements.pop(self._make_key(key), None)
        if value is None:
            return None, RuntimeError(
                self.position_start,
                self.position_end,
                f"Key '{self._deletion_key_text(key)}' not found",
                self.context,
            )

        return value, None
