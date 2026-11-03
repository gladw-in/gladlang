"""Syntax error tokens – describe the token found where something else was expected."""

from .operators import OPERATOR_SYMBOLS
from gladlang.core.util.settings import Settings

TOKEN_WORDS = {
    "GL_EOF": "end of file",
    "GL_STRING": "a string",
    "GL_INT": "a number",
    "GL_FLOAT": "a number",
    "GL_LPAREN": "'('",
    "GL_RPAREN": "')'",
    "GL_LSQUARE": "'['",
    "GL_RSQUARE": "']'",
    "GL_LBRACE": "'{'",
    "GL_RBRACE": "'}'",
    "GL_COMMA": "','",
    "GL_DOT": "'.'",
    "GL_COLON": "':'",
    "GL_SEMI": "';'",
    "GL_EQ": "'='",
    "GL_QMARK": "'?'",
}


def describe_token(token):
    token_type = getattr(token, "type", None)
    if token_type in TOKEN_WORDS:
        return TOKEN_WORDS[token_type]

    value = getattr(token, "value", None)
    if isinstance(value, str) and value:
        return f"'{value[: Settings.MAX_TOKEN_DISPLAY]}'"

    if token_type in OPERATOR_SYMBOLS:
        return f"'{OPERATOR_SYMBOLS[token_type]}'"

    return str(token_type).replace("GL_", "").lower()


def add_found_token(error, token):
    details = getattr(error, "details", None)
    if (
        isinstance(details, str)
        and details.startswith("Expected ")
        and ", found " not in details
        and token is not None
    ):
        error.details = f"{details}, found {describe_token(token)}"

    return error
