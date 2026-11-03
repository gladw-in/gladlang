"""Type labels – turn a runtime value into a short name for error messages."""


def type_label(value):
    from gladlang.values.classes.class_ import Class
    from gladlang.values.classes.instance_ import Instance
    from gladlang.values.classes.type_ import Type
    from gladlang.values.enums.enum import Enum
    from gladlang.values.enums.enum_member import EnumMember
    from gladlang.values.functions.base_function import BaseFunction
    from gladlang.values.primitives.dict import Dict
    from gladlang.values.primitives.list import List
    from gladlang.values.primitives.number import Number
    from gladlang.values.primitives.string import String

    if getattr(value, "_is_null", False):
        return "NULL"

    if isinstance(value, Number):
        return "Number"

    if isinstance(value, String):
        return "String"

    if isinstance(value, List):
        return "List"

    if isinstance(value, Dict):
        return "Dict"

    if isinstance(value, Class):
        return f"Class '{value.name}'"

    if isinstance(value, Instance):
        return f"Instance of '{value.class_reference.name}'"

    if isinstance(value, Enum):
        return f"Enum '{value.name}'"

    if isinstance(value, EnumMember):
        return f"Enum member '{value.enum_name}.{value.member_name}'"

    if isinstance(value, Type):
        return f"Type '{value.name}'"

    if isinstance(value, BaseFunction):
        return "Function"

    return type(value).__name__
