"""Shared validation for the reflection built-ins: the target value and member name."""

from gladlang.core.util.error_text import type_label
from gladlang.core.constants import KEYWORDS
from gladlang.core.constants.token_types import GL_IDENTIFIER
from gladlang.lexer.token import Token
from gladlang.core.util.settings import Settings


class BuiltInFunctionReflectionTarget:
    __slots__ = ()

    def _reflection_target(self, argument, function_name, call_context):
        from gladlang.values.classes.class_ import Class
        from gladlang.values.classes.instance_ import Instance
        from gladlang.values.enums.enum import Enum

        if isinstance(argument, (Instance, Class, Enum)):
            return argument, None

        return None, self._error(
            call_context,
            f"First argument to {function_name} must be an Instance, Class, or Enum, "
            f"got {type_label(argument)}",
        )

    def _shorten_error(self, error, limit=None):
        if limit is None:
            limit = Settings.MAX_ERROR_DETAIL_LENGTH

        details = getattr(error, "details", None)
        if isinstance(details, str) and len(details) > limit:
            error.details = details[:limit] + "..."

        return error

    def _member_token(self, name, call_context):
        if not name.isidentifier() or name in KEYWORDS:
            return None, self._error(
                call_context,
                f"Invalid attribute name '{name[: Settings.MAX_ERROR_NAME_DISPLAY]}'",
            )

        return Token(GL_IDENTIFIER, name, self.position_start, self.position_end), None

    def _reflection_request(self, arguments, function_name, call_context):
        target, error = self._reflection_target(
            arguments[0], function_name, call_context
        )

        if error:
            return None, None, error

        name, error = self._string_argument(
            arguments[1], "Attribute name", call_context
        )

        if error:
            return None, None, error

        token, error = self._member_token(name, call_context)
        return target, token, error
