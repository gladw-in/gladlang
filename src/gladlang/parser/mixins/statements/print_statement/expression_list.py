"""PRINT / PRINTLN argument list – one expression followed by any number of comma-separated ones."""

from gladlang.core.constants import GL_COMMA


class StatementsPrintExpressionList:
    def _parse_print_expression_list(self, result, expressions):
        first_expression = result.register(self.expression())
        if result.error:
            return result

        expressions.append(first_expression)

        while self.current_token.type == GL_COMMA:
            result.register_advancement()
            self.advance()
            expressions.append(result.register(self.expression()))
            if result.error:
                return result

        return None
