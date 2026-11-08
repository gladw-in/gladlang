"""Candidate member names for ATTRS: fields, methods, and static members."""


class BuiltInFunctionAttrsNames:
    __slots__ = ()

    def _candidate_attribute_names(self, target):
        from gladlang.values.classes.instance_ import Instance
        from gladlang.values.enums.enum import Enum

        if isinstance(target, Enum):
            return list(target.elements_dictionary)

        if isinstance(target, Instance):
            mro = target.class_reference.mro
            fields = [
                self._demangle_private_name(name, mro)
                for name in target.symbol_table.symbols
            ]

            return fields + self._class_member_names(mro)

        return self._class_member_names(target.mro)

    def _class_member_names(self, mro):
        constructor_names = {current_class.name for current_class in mro}

        names = []
        for current_class in mro:
            names.extend(current_class.static_symbol_table.symbols)

        for current_class in mro:
            names.extend(
                name for name in current_class.methods if name not in constructor_names
            )

        return names

    def _demangle_private_name(self, name, mro):
        for current_class in mro:
            prefix = f"_{current_class.name}__"
            if name.startswith(prefix):
                return name[len(prefix) :]

        return name
