"""Fresh global scope factory – initialises a new symbol table with built-in values."""

import math

from gladlang.runtime.symbol_table import SymbolTable
from gladlang.values.classes.type_ import Type
from gladlang.values.functions.built_in_function import BuiltInFunction
from gladlang.values.primitives.number import Number


def get_fresh_global_scope():
    scope = SymbolTable()

    scope.set("NULL", Number.null.copy(), as_final=True)
    scope.set("FALSE", Number.false.copy(), as_final=True)
    scope.set("TRUE", Number.true.copy(), as_final=True)

    scope.set("INFINITY", Number(math.inf), as_final=True)
    scope.set("NAN", Number(math.nan), as_final=True)

    scope.set("Number", Type("Number"), as_final=True)
    scope.set("String", Type("String"), as_final=True)
    scope.set("List", Type("List"), as_final=True)
    scope.set("Dict", Type("Dict"), as_final=True)
    scope.set("Enum", Type("Enum"), as_final=True)
    scope.set("Function", Type("Function"), as_final=True)
    scope.set("Object", Type("Object"), as_final=True)

    scope.set("INPUT", BuiltInFunction("INPUT"), as_final=True)
    scope.set("STR", BuiltInFunction("STR"), as_final=True)
    scope.set("INT", BuiltInFunction("INT"), as_final=True)
    scope.set("FLOAT", BuiltInFunction("FLOAT"), as_final=True)
    scope.set("BOOL", BuiltInFunction("BOOL"), as_final=True)

    scope.set("LEN", BuiltInFunction("LEN"), as_final=True)
    scope.set("LENGTH", BuiltInFunction("LEN"), as_final=True)

    scope.set("PRINTF", BuiltInFunction("PRINTF"), as_final=True)
    scope.set("SPRINTF", BuiltInFunction("SPRINTF"), as_final=True)

    scope.set("TIME", BuiltInFunction("TIME"), as_final=True)
    scope.set("TIME_SECONDS", BuiltInFunction("TIME_SECONDS"), as_final=True)
    scope.set("TIME_MILLIS", BuiltInFunction("TIME_MILLIS"), as_final=True)
    scope.set("TIME_NANOS", BuiltInFunction("TIME_NANOS"), as_final=True)
    scope.set("MONOTONIC_TIME", BuiltInFunction("MONOTONIC_TIME"), as_final=True)
    scope.set("LOCAL_TIME", BuiltInFunction("LOCAL_TIME"), as_final=True)
    scope.set("STRFTIME", BuiltInFunction("STRFTIME"), as_final=True)

    scope.set("RANDOM", BuiltInFunction("RANDOM"), as_final=True)
    scope.set("RANDOM_FLOAT", BuiltInFunction("RANDOM_FLOAT"), as_final=True)
    scope.set("RANDOM_RANGE", BuiltInFunction("RANDOM_RANGE"), as_final=True)

    scope.set("DELAY", BuiltInFunction("DELAY"), as_final=True)

    scope.set("INSERT", BuiltInFunction("INSERT"), as_final=True)
    scope.set("POP", BuiltInFunction("POP"), as_final=True)
    scope.set("DELETE", BuiltInFunction("DELETE"), as_final=True)

    scope.set("UNICODE", BuiltInFunction("UNICODE"), as_final=True)

    scope.set("CLASS_NAME", BuiltInFunction("CLASS_NAME"), as_final=True)
    scope.set("APPLY", BuiltInFunction("APPLY"), as_final=True)
    scope.set("EVAL", BuiltInFunction("EVAL"), as_final=True)

    scope.set("ISNAN", BuiltInFunction("ISNAN"), as_final=True)
    scope.set("ISINFINITY", BuiltInFunction("ISINFINITY"), as_final=True)

    scope.set("GETATTR", BuiltInFunction("GETATTR"), as_final=True)
    scope.set("SETATTR", BuiltInFunction("SETATTR"), as_final=True)
    scope.set("ATTRS", BuiltInFunction("ATTRS"), as_final=True)

    scope.set("EXIT", BuiltInFunction("EXIT"), as_final=True)
    scope.set("EPRINT", BuiltInFunction("EPRINT"), as_final=True)
    scope.set("ENV", BuiltInFunction("ENV"), as_final=True)
    scope.set("CLEAR", BuiltInFunction("CLEAR"), as_final=True)
    scope.set("ARGS", BuiltInFunction("ARGS"), as_final=True)
    scope.set("FLUSH", BuiltInFunction("FLUSH"), as_final=True)
    scope.set("READ_STDIN", BuiltInFunction("READ_STDIN"), as_final=True)

    scope.set("READ_FILE", BuiltInFunction("READ_FILE"), as_final=True)
    scope.set("WRITE_FILE", BuiltInFunction("WRITE_FILE"), as_final=True)
    scope.set("DELETE_FILE", BuiltInFunction("DELETE_FILE"), as_final=True)
    scope.set("LIST_DIR", BuiltInFunction("LIST_DIR"), as_final=True)
    scope.set("FILE_EXISTS", BuiltInFunction("FILE_EXISTS"), as_final=True)
    scope.set("IS_DIR", BuiltInFunction("IS_DIR"), as_final=True)
    scope.set("FILE_SIZE", BuiltInFunction("FILE_SIZE"), as_final=True)
    scope.set("MKDIR", BuiltInFunction("MKDIR"), as_final=True)
    scope.set("RENAME", BuiltInFunction("RENAME"), as_final=True)
    scope.set("READ_BYTES", BuiltInFunction("READ_BYTES"), as_final=True)
    scope.set("WRITE_BYTES", BuiltInFunction("WRITE_BYTES"), as_final=True)

    return scope
