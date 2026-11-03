"""Operator tables and helpers – symbols, comparison types, and NULL-rejecting types."""

OPERATOR_SYMBOLS = {
    "GL_PLUS": "+",
    "GL_MINUS": "-",
    "GL_MUL": "*",
    "GL_DIV": "/",
    "GL_MOD": "%",
    "GL_FLOORDIV": "//",
    "GL_POW": "**",
    "GL_EE": "==",
    "GL_NE": "!=",
    "GL_LT": "<",
    "GL_GT": ">",
    "GL_LTE": "<=",
    "GL_GTE": ">=",
    "GL_BIT_AND": "&",
    "GL_BIT_OR": "|",
    "GL_BIT_XOR": "^",
    "GL_LSHIFT": "<<",
    "GL_RSHIFT": ">>",
}

COMPARISON_TYPES = frozenset({"GL_EE", "GL_NE", "GL_LT", "GL_GT", "GL_LTE", "GL_GTE"})

NULL_REJECTING_TYPES = frozenset(
    {
        "GL_PLUS",
        "GL_MINUS",
        "GL_MUL",
        "GL_DIV",
        "GL_MOD",
        "GL_FLOORDIV",
        "GL_POW",
        "GL_BIT_AND",
        "GL_BIT_OR",
        "GL_BIT_XOR",
        "GL_LSHIFT",
        "GL_RSHIFT",
    }
)


def operator_symbol(operator):
    value = getattr(operator, "value", None)
    if value is not None and isinstance(value, str):
        return value

    token_type = operator_type(operator)
    return OPERATOR_SYMBOLS.get(token_type, str(token_type))


def operator_type(operator):
    return getattr(operator, "type", operator)
