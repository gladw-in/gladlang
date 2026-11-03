"""Recursive string representation for Dict with cycle detection."""

from gladlang.core.util.int_text import int_to_str
from gladlang.values.primitives.string import String


class DictToString:
    __slots__ = ()

    def to_string(self, visited):
        from gladlang.values.primitives.dict import Dict
        from gladlang.values.primitives.list import List

        if self in visited:
            return "{...}"

        if visited.remaining <= 0:
            return "..."

        visited.remaining -= 2
        visited.append(self)
        key_value_pairs = []

        for key, value in self.elements.items():
            if visited.remaining <= 0:
                break

            if isinstance(value, (List, Dict)):
                value_string = value.to_string(visited)
            else:
                if isinstance(value, String):
                    escaped = value.value.replace("\\", "\\\\").replace('"', '\\"')
                    value_string = f'"{escaped}"'
                else:
                    value_string = repr(value)

                visited.remaining -= len(value_string)

            if (
                isinstance(key, tuple)
                and len(key) == 2
                and key[0]
                in (
                    "__null__",
                    "__false__",
                )
            ):
                if key[0] == "__null__":
                    key_string = "null"
                else:
                    key_string = "true" if key[1] else "false"
            elif isinstance(key, str):
                key_string = f'"{key}"'
            else:
                key_string = int_to_str(key)

            visited.remaining -= len(key_string)
            key_value_pairs.append(f"{key_string}: {value_string}")

        result_string = f"{{{', '.join(key_value_pairs)}}}"
        visited.pop()
        return result_string
