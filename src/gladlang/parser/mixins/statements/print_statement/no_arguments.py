"""PRINT / PRINTLN without arguments – detects the bare form and builds its empty node."""

from gladlang.core.constants import GL_EOF, GL_KEYWORD
from gladlang.parser.ast import PrintNode

from .keywords import NON_EXPRESSION_KEYWORDS


class StatementsPrintNoArguments:
    def _print_has_no_arguments(self):
        token = self.current_token
        return token.type == GL_EOF or (
            token.type == GL_KEYWORD and token.value in NON_EXPRESSION_KEYWORDS
        )

    def _print_without_arguments(self, result, is_println, keyword_position):
        return result.success(
            PrintNode(
                [],
                should_newline=is_println,
                position_start=keyword_position,
                position_end=keyword_position,
            )
        )
