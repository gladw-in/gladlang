"""Recursive string representation for List with cycle detection."""

from gladlang.values.primitives.string import String


class ListToString:
    __slots__ = ()

    def to_string(self, visited):
        from gladlang.values.primitives.dict import Dict
        from gladlang.values.primitives.list import List

        if self in visited:
            return "[...]"

        if visited.remaining <= 0:
            return "..."

        visited.remaining -= 2
        visited.append(self)

        def format_value(item):
            if visited.remaining <= 0:
                return ""

            if isinstance(item, (List, Dict)):
                return item.to_string(visited)

            if isinstance(item, String):
                escaped = item.value.replace("\\", "\\\\").replace('"', '\\"')
                text = f'"{escaped}"'
            else:
                text = repr(item)

            visited.remaining -= len(text)
            return text

        result_string = (
            f'[{", ".join([format_value(element) for element in self.elements])}]'
        )

        visited.pop()
        return result_string
