"""PRINT / PRINTLN with a parenthesized argument list, as in PRINT(a, b)."""

from gladlang.core.constants import GL_RPAREN
from gladlang.core.errors import InvalidSyntaxError


class StatementsPrintParenthesized:
    def _parse_print_parenthesized(self, result, expressions):
        open_parentheses_position = self.current_token.position_start.copy()
        result.register_advancement()
        self.advance()

        if self.current_token.type != GL_RPAREN:
            failure = self._parse_print_expression_list(result, expressions)
            if failure is not None:
                return failure

        if self.current_token.type != GL_RPAREN:
            return result.failure(
                InvalidSyntaxError(
                    open_parentheses_position,
                    self.current_token.position_end,
                    "Expected ')'",
                )
            )

        result.register_advancement()
        self.advance()
        return None
