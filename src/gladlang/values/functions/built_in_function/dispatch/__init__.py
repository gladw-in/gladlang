"""Built-in function dispatch – routes execute() by function name to the matching handler."""

from .collection_routes import BuiltInFunctionDispatchCollection
from .execute import BuiltInFunctionDispatchExecute
from .file_routes import BuiltInFunctionDispatchFile
from .general_routes import BuiltInFunctionDispatchGeneral
from .process_routes import BuiltInFunctionDispatchProcess
from .random_routes import BuiltInFunctionDispatchRandom
from .reflection_routes import BuiltInFunctionDispatchReflection
from .time_routes import BuiltInFunctionDispatchTime


class BuiltInFunctionDispatch(
    BuiltInFunctionDispatchExecute,
    BuiltInFunctionDispatchGeneral,
    BuiltInFunctionDispatchTime,
    BuiltInFunctionDispatchRandom,
    BuiltInFunctionDispatchCollection,
    BuiltInFunctionDispatchReflection,
    BuiltInFunctionDispatchProcess,
    BuiltInFunctionDispatchFile,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionDispatch"]
