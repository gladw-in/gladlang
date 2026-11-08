"""Reflection built-ins – GETATTR, SETATTR, and ATTRS for instances, classes, and enums."""

from .attrs_function import BuiltInFunctionAttrs
from .attrs_names import BuiltInFunctionAttrsNames
from .getattr_function import BuiltInFunctionGetAttr
from .setattr_function import BuiltInFunctionSetAttr
from .target import BuiltInFunctionReflectionTarget


class BuiltInFunctionReflection(
    BuiltInFunctionGetAttr,
    BuiltInFunctionSetAttr,
    BuiltInFunctionAttrs,
    BuiltInFunctionAttrsNames,
    BuiltInFunctionReflectionTarget,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionReflection"]
