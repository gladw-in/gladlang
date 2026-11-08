"""PRINTF and SPRINTF built-in functions – formatted string output with %s, %d, %f, and %%."""

from .core import BuiltInFunctionPrintfCore
from .format_specification import BuiltInFunctionPrintfFormatSpecification
from .sprintf import BuiltInFunctionPrintfSprintf
from .validate import BuiltInFunctionPrintfValidate


class BuiltInFunctionPrintf(
    BuiltInFunctionPrintfCore,
    BuiltInFunctionPrintfFormatSpecification,
    BuiltInFunctionPrintfSprintf,
    BuiltInFunctionPrintfValidate,
):
    __slots__ = ()


__all__ = ["BuiltInFunctionPrintf"]
