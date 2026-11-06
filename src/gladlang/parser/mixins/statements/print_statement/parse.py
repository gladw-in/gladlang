"""PRINT / PRINTLN statement parser."""

from gladlang.core.constants import GL_LPAREN
from gladlang.parser.ast import PrintNode
from gladlang.parser.parse_result import ParseResult


class StatementsPrintParse:
    def _parse_print_statement(self):
        result = ParseResult()

        is_println = self.current_token.value == "PRINTLN"
        keyword_position = self.current_token.position_start.copy()
        result.register_advancement()
        self.advance()

        if self._print_has_no_arguments():
            return self._print_without_arguments(result, is_println, keyword_position)

        expressions = []

        if (
            self.current_token.type == GL_LPAREN
            and self._next_call_has_top_level_comma()
        ):
            failure = self._parse_print_parenthesized(result, expressions)
        else:
            failure = self._parse_print_expression_list(result, expressions)

        if failure is not None:
            return failure

        if not expressions:
            return self._print_without_arguments(result, is_println, keyword_position)

        return result.success(PrintNode(expressions, should_newline=is_println))
