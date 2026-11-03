"""Bounded registry of source texts so errors can show the offending line after the AST drops its source."""

import threading
from collections import OrderedDict
from gladlang.core.util.settings import Settings


class SourceRegistry:
    _lock = threading.Lock()
    _by_text = OrderedDict()
    _by_id = {}
    _next_id = 1
    _total_characters = 0

    def register(text):
        if not isinstance(text, str) or len(text) > Settings.MAX_SINGLE_CHARACTERS:
            return None

        with SourceRegistry._lock:
            existing = SourceRegistry._by_text.get(text)
            if existing is not None:
                SourceRegistry._by_text.move_to_end(text)
                return existing

            source_id = SourceRegistry._next_id
            SourceRegistry._next_id += 1
            SourceRegistry._by_text[text] = source_id
            SourceRegistry._by_id[source_id] = text
            SourceRegistry._total_characters += len(text)
            SourceRegistry._evict()

            return source_id

    def _evict():
        while len(SourceRegistry._by_text) > 1 and (
            len(SourceRegistry._by_text) > Settings.MAX_SOURCES
            or SourceRegistry._total_characters > Settings.MAX_TOTAL_CHARACTERS
        ):
            old_text, old_id = SourceRegistry._by_text.popitem(last=False)
            SourceRegistry._by_id.pop(old_id, None)
            SourceRegistry._total_characters -= len(old_text)

    def line(source_id, line_index):
        if source_id is None or line_index is None or line_index < 0:
            return None

        with SourceRegistry._lock:
            text = SourceRegistry._by_id.get(source_id)

        if text is None:
            return None

        start = 0
        for _ in range(line_index):
            start = text.find("\n", start)
            if start == -1:
                return None
            start += 1

        end = text.find("\n", start)
        line = text[start:] if end == -1 else text[start:end]

        return line.rstrip("\r")
