"""Tracks the remaining string-size budget while rendering nested lists and dicts."""

from gladlang.core.util.settings import Settings


class ToStringBudget(list):
    __slots__ = ("remaining",)

    def __init__(self):
        super().__init__()
        self.remaining = Settings.MAX_STRING_SIZE + 1
