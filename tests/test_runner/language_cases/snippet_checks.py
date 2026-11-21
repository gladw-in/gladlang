"""Checks for the source line and caret shown under errors."""

from ..cli_support import expect_equal, expect_in, expect_true, temporary_directory
from .outcome import evaluate


def _error_for(source):
    with temporary_directory() as directory:
        outcome = evaluate(source, directory / "main.glad")
    expect_equal(outcome.python_exception, None, "no Python exception")
    return outcome.error or ""


def _runtime_error_shows_the_failing_expression():
    error = _error_for("LET a = 1\nPRINTLN [1] - 1\n")
    expect_in("line 2, in <test>\n", error, "frame line")
    expect_in(
        "    PRINTLN [1] - 1\n            ^^^^^^^", error, "caret under the expression"
    )


def _snippet_strips_indentation_and_tabs():
    error = _error_for("\tPRINTLN [1] - 1\n")
    expect_in(
        "    PRINTLN [1] - 1\n            ^^^^^^^", error, "tab indentation removed"
    )
    spaced = _error_for("      PRINTLN [1] - 1\n")
    expect_in(
        "    PRINTLN [1] - 1\n            ^^^^^^^", spaced, "space indentation removed"
    )


def _every_traceback_frame_has_its_own_snippet():
    source = "FUNC f(x)\n  RETURN x - [1]\nENDFUNC\nPRINTLN f(2)\n"
    error = _error_for(source)
    expect_in("    PRINTLN f(2)\n            ^^^^\n", error, "call site frame")
    expect_in("    RETURN x - [1]\n", error, "failing frame source")
    expect_true(
        error.index("PRINTLN f(2)") < error.index("RETURN x - [1]"), "outer frame first"
    )


def _syntax_errors_show_the_offending_line():
    error = _error_for("PRINTLN (1 + 2\nPRINTLN 3\n")
    expect_in("main.glad, line 1\n", error, "location")
    expect_in(
        "    PRINTLN (1 + 2\n            ^^^^^^",
        error,
        "caret under the open paren expression",
    )


def _end_of_input_errors_point_at_the_last_line():
    error = _error_for("PRINTLN [1, 2\n\n\n")
    expect_in("found end of file", error, "message")
    expect_in("    PRINTLN [1, 2\n", error, "last non-blank line is shown")
    expect_in("^", error, "caret present")


def _lexer_errors_show_the_illegal_character():
    error = _error_for("LET x = 5 $ 3\n")
    expect_in("    LET x = 5 $ 3\n              ^", error, "caret under the character")


def _crlf_sources_do_not_leak_carriage_returns():
    error = _error_for("LET a = 1\r\nPRINTLN [1] - 1\r\n")
    expect_true("\r" not in error, "no carriage return in the snippet")
    expect_in("    PRINTLN [1] - 1\n            ^^^^^^^", error, "snippet")


def _long_lines_are_trimmed_around_the_error():
    source = "PRINTLN [" + "0, " * 80 + "0] - 1\n"
    error = _error_for(source)
    snippet_lines = [line for line in error.splitlines() if line.startswith("    ")]
    expect_true(len(snippet_lines) >= 2, "snippet present")
    expect_true(
        all(len(line) <= 140 for line in snippet_lines), "snippet width is bounded"
    )
    expect_in("...", error, "trimming is shown")
    expect_in(
        "PRINTLN [0, 0", error, "the start of the failing expression stays visible"
    )


def _control_characters_are_not_echoed():
    error = _error_for('PRINTLN "\x1b[31m" - 1\n')
    expect_true("\x1b" not in error, "no raw escape character in the output")
    expect_in(
        '    PRINTLN "?[31m" - 1\n',
        error,
        "the escape character is shown as a placeholder",
    )
    expect_in("^^^^", error, "the caret line is still drawn")


def _source_registry_is_bounded_and_deduplicated():
    from gladlang.core.errors import source_registry
    from gladlang.core.util.settings import Settings

    registry = source_registry.SourceRegistry
    first = registry.register("LET unique_a = 1\nLET unique_b = 2\n")
    expect_equal(
        registry.register("LET unique_a = 1\nLET unique_b = 2\n"),
        first,
        "same text, same id",
    )
    expect_equal(registry.line(first, 1), "LET unique_b = 2", "second line")
    expect_equal(registry.line(first, 5), None, "line past the end")
    expect_equal(registry.line(first, -1), None, "negative line")
    expect_equal(
        registry.register("x" * (Settings.MAX_SINGLE_CHARACTERS + 1)),
        None,
        "oversize source",
    )

    for index in range(Settings.MAX_SOURCES + 40):
        registry.register(f"LET bounded_{index} = {index}\n")

    expect_true(
        len(registry._by_text) <= Settings.MAX_SOURCES,
        "entry count stays bounded",
    )
    expect_equal(registry.line(first, 0), None, "oldest source is evicted")
