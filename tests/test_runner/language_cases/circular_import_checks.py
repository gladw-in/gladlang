"""Checks for circular import reporting."""

from ..cli_support import expect_equal, expect_in, temporary_directory
from .outcome import evaluate


def _write(directory, name, text):
    (directory / name).write_text(text, encoding="utf-8")


def _circular_named_import_names_the_cycle():
    with temporary_directory() as directory:
        _write(directory, "a.glad", 'IMPORT y FROM "./b.glad"\nEXPORT LET x = 1\n')
        _write(directory, "b.glad", 'IMPORT x FROM "./a.glad"\nEXPORT LET y = 2\n')
        outcome = evaluate(
            'IMPORT x FROM "./a.glad"\nPRINTLN x\n', directory / "main.glad"
        )
        expect_equal(outcome.python_exception, None, "no Python exception")
        error = outcome.error or ""
        expect_in(
            "Circular import: module 'a.glad' is still loading", error, "headline"
        )
        expect_in("has not exported 'x' yet", error, "which name")
        expect_in("import cycle: a.glad -> b.glad -> a.glad", error, "cycle path")


def _missing_export_is_not_reported_as_circular():
    with temporary_directory() as directory:
        _write(directory, "m.glad", "EXPORT LET present = 1\n")
        outcome = evaluate('IMPORT absent FROM "./m.glad"\n', directory / "main.glad")
        error = outcome.error or ""
        expect_in("has no export 'absent'", error, "plain missing export")
        expect_equal("Circular" in error, False, "not mislabelled as circular")


def _namespace_cycles_still_load():
    with temporary_directory() as directory:
        _write(
            directory,
            "a.glad",
            'IMPORT * AS B FROM "./b.glad"\nEXPORT FUNC fa()\n  RETURN 1\nENDFUNC\n',
        )
        _write(
            directory,
            "b.glad",
            'IMPORT * AS A FROM "./a.glad"\nEXPORT FUNC fb()\n  RETURN 2\nENDFUNC\n',
        )
        outcome = evaluate(
            'IMPORT * AS A FROM "./a.glad"\nPRINTLN A.fa()\n', directory / "main.glad"
        )
        expect_equal(
            outcome.error, None, f"namespace cycle loads: {outcome.describe()}"
        )
        expect_equal(outcome.stdout, "1\n", "namespace cycle output")
