"""Renders the source line and a caret underline for an error position."""

from .source_registry import SourceRegistry
from gladlang.core.util.settings import Settings


def _clean(text):
    return "".join(
        " " if character == "\t" else (character if character.isprintable() else "?")
        for character in text
    )


def render_snippet(position_start, position_end, indent="    "):
    source_id = getattr(position_start, "source_id", None)
    if source_id is None:
        return ""

    line_index = position_start.line
    raw_line = SourceRegistry.line(source_id, line_index)
    column_offset = position_start.column
    at_end_of_input = False

    if raw_line is not None and not raw_line.strip():
        for step in range(1, Settings.MAX_LOOKBACK_LINES + 1):
            earlier = SourceRegistry.line(source_id, line_index - step)
            if earlier is None:
                break

            if earlier.strip():
                raw_line = earlier
                column_offset = len(earlier.rstrip())
                at_end_of_input = True
                break

    if raw_line is None or not raw_line.strip():
        return ""

    line = _clean(raw_line)
    leading = len(line) - len(line.lstrip(" "))
    display = line[leading:].rstrip()
    column = max(0, column_offset - leading)

    same_line = (
        not at_end_of_input
        and position_end is not None
        and position_end.line == position_start.line
        and position_end.column > position_start.column
    )
    length = (
        position_end.column - position_start.column
        if same_line
        else max(1, len(display) - column)
    )

    if column > len(display) or (column == len(display) and not at_end_of_input):
        column = max(0, len(display) - 1)
        length = 1

    prefix = ""
    suffix = ""
    if len(display) > Settings.MAX_DISPLAY_WIDTH:
        cut = max(0, column - Settings.CONTEXT_BEFORE)
        window = display[cut : cut + Settings.MAX_DISPLAY_WIDTH]
        prefix = "..." if cut > 0 else ""
        suffix = "..." if cut + Settings.MAX_DISPLAY_WIDTH < len(display) else ""
        display = window
        column = column - cut + len(prefix)

    length = max(1, min(length, len(display) - (column - len(prefix))))

    return (
        f"{indent}{prefix}{display}{suffix}\n" f"{indent}{' ' * column}{'^' * length}\n"
    )
