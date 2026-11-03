"""Length text – describe how many elements or characters a list or string has."""


def length_text(length, noun="list"):
    if length == 0:
        return f"the {noun} is empty"

    return (
        f"the {noun} has {length} element{'s' if length != 1 else ''}"
        if noun == "list"
        else f"the {noun} has {length} character{'s' if length != 1 else ''}"
    )
