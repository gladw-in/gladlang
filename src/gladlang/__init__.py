"""GladLang public API – exposes the run() function, global scope factory, and version."""

from .version import __version__

__all__ = ["run", "get_fresh_global_scope", "__version__"]

_LAZY_EXPORTS = {
    "run": ".core.util.runner",
    "get_fresh_global_scope": ".core.util.global_scope",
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
