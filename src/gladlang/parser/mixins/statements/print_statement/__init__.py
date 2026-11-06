"""PRINT / PRINTLN statement parsing package."""

from .expression_list import StatementsPrintExpressionList
from .lookahead import StatementsPrintLookahead
from .no_arguments import StatementsPrintNoArguments
from .parenthesized import StatementsPrintParenthesized
from .parse import StatementsPrintParse

__all__ = ["StatementsPrint"]


class StatementsPrint(
    StatementsPrintLookahead,
    StatementsPrintNoArguments,
    StatementsPrintExpressionList,
    StatementsPrintParenthesized,
    StatementsPrintParse,
):
    pass
