"""Built-in: EVAL (run GladLang code from a String in a child scope of the caller)."""

from gladlang.core.util.settings import Settings
from gladlang.runtime.runtime_result import RuntimeResult
from gladlang.values.primitives.number import Number

EVAL_CONTEXT_NAME = "<eval>"


class BuiltInFunctionEval:
    __slots__ = ()

    def _execute_eval(self, arguments, call_context, calling_context, interpreter):
        from gladlang.core.util.source_detach import detach_source_from_node
        from gladlang.lexer.lexer import Lexer
        from gladlang.parser.parser import Parser
        from gladlang.runtime.context import Context
        from gladlang.runtime.symbol_table import SymbolTable

        result = RuntimeResult()
        result.register(
            self.check_arguments(["source"], arguments, calling_context=calling_context)
        )

        if result.error:
            return result

        source, error = self._string_argument(
            arguments[0], "Argument to EVAL", call_context
        )

        if error:
            return result.failure(error)

        if (
            len(source.encode(Settings.SOURCE_ENCODING, errors="replace"))
            > Settings.MAX_SOURCE_BYTES
        ):
            return self._fail(
                call_context,
                f"EVAL source exceeds maximum allowed size "
                f"({Settings.MAX_SOURCE_BYTES:,} bytes)",
            )

        if self._eval_depth(call_context) >= Settings.MAX_EVAL_DEPTH:
            return self._fail(
                call_context,
                f"EVAL nesting exceeds the maximum depth ({Settings.MAX_EVAL_DEPTH})",
            )

        tokens, error = Lexer(EVAL_CONTEXT_NAME, source).make_tokens()
        if error:
            return self._fail(call_context, self._eval_syntax_message(error))

        try:
            ast = Parser(tokens).parse()
        except RecursionError:
            return self._fail(
                call_context,
                "EVAL: expression too complex (maximum recursion depth exceeded "
                "during parsing)",
            )

        if ast.error:
            return self._fail(call_context, self._eval_syntax_message(ast.error))

        if ast.node is None:
            return result.success(Number.null.copy())

        detach_source_from_node(ast.node)

        eval_context = Context(
            EVAL_CONTEXT_NAME,
            parent=call_context,
            parent_entry_position=self.position_start,
        )

        eval_context.symbol_table = SymbolTable(call_context.symbol_table)

        try:
            eval_result = interpreter.visit(ast.node, eval_context)
        except RecursionError:
            return self._fail(call_context, "EVAL: code is too deeply recursive")

        if eval_result.error:
            return result.failure(eval_result.error)

        value = eval_result.value
        return result.success(value if value is not None else Number.null.copy())

    def _eval_depth(self, context):
        depth = 0
        steps = 0

        while context is not None and steps <= Settings.MAX_CONTEXT_DEPTH:
            if context.display_name == EVAL_CONTEXT_NAME:
                depth += 1

            context = (
                context.logical_parent
                if context.is_function_call_context
                else context.parent
            )

            steps += 1

        return depth

    def _eval_syntax_message(self, error):
        message = f"EVAL: {error.error_name}: {error.details}"
        position = error.position_start

        if position is not None:
            message += f" (line {position.line + 1}, column {position.column + 1})"

        return message
