"""Type comparisons: IS identity, EQ equality, and the INSTANCEOF operand-type error."""

from gladlang.core.errors import RuntimeError
from gladlang.values.primitives.number import Number


class TypeComparisons:
    __slots__ = ()

    def _is_same_type(self, other):
        from gladlang.values.classes.type_ import Type

        return self is other or (isinstance(other, Type) and self.name == other.name)

    def get_comparison_is(self, other):
        same = 1 if self._is_same_type(other) else 0
        return Number(same).set_context(self.context), None

    def get_comparison_eq(self, other, visited=None):
        from gladlang.values.classes.type_ import Type

        if isinstance(other, Type):
            same = 1 if self._is_same_type(other) else 0
            return Number(same).set_context(self.context), None

        return None, self._illegal(other)

    def get_comparison_instanceof(self, other):
        from gladlang.values.classes.class_ import Class
        from gladlang.values.classes.type_ import Type

        if isinstance(other, (Type, Class)):
            message = (
                f"Left operand of INSTANCEOF cannot be a Type (got Type '{self.name}'); "
                "use a value, not a type name, on the left"
            )
        else:
            message = "Right operand of INSTANCEOF must be a Class or Type"

        return None, RuntimeError(
            self.position_start,
            self.position_end,
            message,
            self.context,
        )
