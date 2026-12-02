"""Utility functions for runtime – final helpers, binding, global scope, memory, source detachment, REPL helpers, runner, and locking."""

__all__ = [
    "get_fresh_global_scope",
    "set_memory_limit",
    "detach_value",
    "detach_source_from_node",
    "run",
    "strip_double_quoted",
    "is_complete",
    "NoLock",
]

_LAZY_EXPORTS = {
    "get_fresh_global_scope": ".global_scope",
    "set_memory_limit": ".memory",
    "detach_value": ".source_detach",
    "detach_source_from_node": ".source_detach",
    "run": ".runner",
    "strip_double_quoted": ".repl_helpers",
    "is_complete": ".repl_helpers",
    "NoLock": ".locking",
}


def __getattr__(name):
    module_name = _LAZY_EXPORTS.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    from importlib import import_module

    value = getattr(import_module(module_name, __name__), name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(globals()) | set(_LAZY_EXPORTS))
