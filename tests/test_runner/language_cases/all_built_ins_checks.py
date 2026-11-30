"""One explicit behavior check for every built-in function, plus a guard that no built-in lacks one."""

from ..cli_support import expect_equal, expect_in, expect_true, temporary_directory
from .all_built_ins_support import SPECIAL, _built_in_names, _run
from .all_built_ins_table import TABLE


def _every_built_in_has_a_check():
    names = _built_in_names()
    covered = set(TABLE) | SPECIAL
    expect_equal(sorted(names - covered), [], "built-ins with no explicit check")
    expect_equal(sorted(covered - names), [], "checks for built-ins that do not exist")
    expect_true(len(names) >= 50, f"expected at least 50 built-ins, found {len(names)}")


def _every_built_in_works_and_fails_cleanly():
    for name, (successes, failures) in sorted(TABLE.items()):
        for source, expected in successes:
            with temporary_directory() as directory:
                outcome = _run(directory, source)

            label = f"{name} success: {source!r}"
            expect_equal(
                outcome.python_exception, None, f"{label}: no Python exception"
            )
            expect_equal(outcome.error, None, f"{label}: {outcome.describe()}")
            expect_equal(outcome.stdout, expected, label)

        for source, fragment in failures:
            with temporary_directory() as directory:
                outcome = _run(directory, source)

            label = f"{name} failure: {source!r}"
            expect_equal(
                outcome.python_exception, None, f"{label}: no Python exception"
            )
            expect_in(fragment, outcome.error or "", label)


def _every_built_in_rejects_the_wrong_number_of_arguments():
    exact_counts = {
        name: count
        for name, count in {
            "APPLY": 2,
            "ATTRS": 1,
            "UNICODE": 1,
            "CLASS_NAME": 1,
            "DELETE": 2,
            "DELETE_FILE": 1,
            "EVAL": 1,
            "FILE_EXISTS": 1,
            "FILE_SIZE": 1,
            "FLUSH": 0,
            "GETATTR": 2,
            "INSERT": 3,
            "ISINFINITY": 1,
            "ISNAN": 1,
            "IS_DIR": 1,
            "LOCAL_TIME": 1,
            "MKDIR": 1,
            "READ_BYTES": 1,
            "READ_STDIN": 0,
            "RENAME": 2,
            "SETATTR": 3,
            "STRFTIME": 2,
            "ARGS": 0,
        }.items()
    }
    with temporary_directory() as directory:
        for name, count in sorted(exact_counts.items()):
            for given in (count + 1,) + ((count - 1,) if count else ()):
                arguments = ", ".join(["1"] * given)
                outcome = _run(directory, f"{name}({arguments})")
                label = f"{name} called with {given} argument(s)"
                expect_equal(outcome.python_exception, None, f"{label}: no exception")
                expect_in(
                    f"Incorrect argument count for '{name}'. Expected {count}, got {given}",
                    outcome.error or "",
                    label,
                )
