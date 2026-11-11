"""BuiltInFunction – implements native functions like INPUT, STR, INT, FLOAT, BOOL, LEN."""

from .apply_function import BuiltInFunctionApply
from .args_function import BuiltInFunctionArgs
from .arguments import BuiltInFunctionArguments
from .bool_function import BuiltInFunctionBool
from .calendar_time import BuiltInFunctionCalendarTime
from .char_codes import BuiltInFunctionCharCodes
from .class_name import BuiltInFunctionClassName
from .clear_function import BuiltInFunctionClear
from .collection_mutation import BuiltInFunctionCollectionMutation
from .core import BuiltInFunctionCore
from .dispatch import BuiltInFunctionDispatch
from .env_function import BuiltInFunctionEnv
from .eval_function import BuiltInFunctionEval
from .files import BuiltInFunctionFiles
from .float_function import BuiltInFunctionFloat
from .flush_function import BuiltInFunctionFlush
from .input_string import BuiltInFunctionInputString
from .int_function import BuiltInFunctionInt
from .len_function import BuiltInFunctionLen
from .number_checks import BuiltInFunctionNumberChecks
from .printf import BuiltInFunctionPrintf
from .process import BuiltInFunctionProcess
from .random import BuiltInFunctionRandom
from .read_stdin import BuiltInFunctionReadStdin
from .reflection import BuiltInFunctionReflection
from .system import BuiltInFunctionSystem
from .time import BuiltInFunctionTime


class BuiltInFunction(
    BuiltInFunctionDispatch,
    BuiltInFunctionInputString,
    BuiltInFunctionInt,
    BuiltInFunctionFloat,
    BuiltInFunctionBool,
    BuiltInFunctionLen,
    BuiltInFunctionPrintf,
    BuiltInFunctionTime,
    BuiltInFunctionCalendarTime,
    BuiltInFunctionRandom,
    BuiltInFunctionCollectionMutation,
    BuiltInFunctionCharCodes,
    BuiltInFunctionReflection,
    BuiltInFunctionProcess,
    BuiltInFunctionEnv,
    BuiltInFunctionClear,
    BuiltInFunctionFiles,
    BuiltInFunctionSystem,
    BuiltInFunctionApply,
    BuiltInFunctionClassName,
    BuiltInFunctionArgs,
    BuiltInFunctionEval,
    BuiltInFunctionNumberChecks,
    BuiltInFunctionFlush,
    BuiltInFunctionReadStdin,
    BuiltInFunctionArguments,
    BuiltInFunctionCore,
):
    __slots__ = ()


__all__ = ["BuiltInFunction"]
