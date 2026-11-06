"""Parser mixin for standalone EXPORT name [AS alias], ... re-export statements."""

from gladlang.parser.ast import ReExportNode
from gladlang.parser.parse_result import ParseResult


class StatementsReExport:
    def _parse_reexport_statement(self, position_start):
        result = ParseResult()
        parsed_names = result.register(self._parse_reexport_names())

        if result.error:
            return result

        re_export_names, position_end = parsed_names

        return result.success(
            ReExportNode(
                re_export_names,
                position_start,
                position_end,
            )
        )
