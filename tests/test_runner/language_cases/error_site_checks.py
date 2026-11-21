"""One check per group that triggers error sites no other test reaches.

Every row is (name, source, expected message fragment). Rows in RUNTIME_CASES also carry the
Settings values to lower (so size and depth limits are cheap to hit) and the module files to
write next to main.glad.
"""

from ..cli_support import expect_equal, expect_in, temporary_directory
from .error_site_lexer_cases import GENERATED, LEXER_CASES
from .error_site_parser_cases import PARSER_CASES
from .error_site_runtime_cases import EXTRA_RUNTIME_CASES, RUNTIME_CASES
from .outcome import evaluate


def _source(name, source):
    return GENERATED[name]() if source == "<GENERATED>" else source


def _run_syntax_cases(cases):
    for name, source, fragment in cases:
        with temporary_directory() as directory:
            outcome = evaluate(_source(name, source), directory / "main.glad")
        expect_equal(outcome.python_exception, None, f"{name}: no Python exception")
        expect_in(fragment, outcome.error or "", name)


def _lexer_errors_are_reported():
    _run_syntax_cases(LEXER_CASES)


def _parser_errors_are_reported():
    _run_syntax_cases(PARSER_CASES)


def _runtime_limits_and_definitions_are_reported():
    from gladlang.core.util.settings import Settings

    for name, source, fragment, overrides, files in RUNTIME_CASES + EXTRA_RUNTIME_CASES:
        saved = {key: getattr(Settings, key) for key in overrides}
        try:
            for key, value in overrides.items():
                setattr(Settings, key, value)

            with temporary_directory() as directory:
                for filename, text in files.items():
                    (directory / filename).write_text(text, encoding="utf-8")

                outcome = evaluate(source, directory / "main.glad")
        finally:
            for key, value in saved.items():
                setattr(Settings, key, value)

        expect_equal(outcome.python_exception, None, f"{name}: no Python exception")
        expect_in(fragment, outcome.error or "", name)
