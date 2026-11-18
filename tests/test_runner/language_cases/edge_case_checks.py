"""Edge-case checks for every built-in: boundaries, empty and huge inputs, odd types, and aliasing."""

from ..cli_support import expect_equal, expect_in
from .edge_case_failures import FAILURES
from .edge_case_successes import SUCCESSES
from .edge_case_support import _run


def _success_edge_cases_produce_the_expected_output():
    for source, expected in SUCCESSES:
        outcome = _run(source)
        label = f"edge case {source!r}"
        expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
        expect_equal(outcome.error, None, f"{label}: {outcome.describe()}")
        expect_equal(outcome.stdout, expected, label)


def _failure_edge_cases_report_clear_errors():
    for source, fragment in FAILURES:
        outcome = _run(source)
        label = f"edge failure {source!r}"
        expect_equal(outcome.python_exception, None, f"{label}: no Python exception")
        expect_in(fragment, outcome.error or "", label)


def _printf_and_sprintf_agree_on_every_edge():
    formats = [
        '"%d|%d", 3.9, -7',
        '"%f|%f", 3, 0.5',
        '"%.0f %.0f %.0f %.0f", 0.5, 1.5, 2.5, 3.5',
        '"%.2f|%.3f", 2.675, 1',
        '"%%%%|%d%%", 50',
        '"%d|%d|%s", TRUE, NULL, NULL',
        '"%s", "a", "extra"',
        '"a%"',
        '""',
        '"%s%s%s", "x" * 100, [1], {"a": 1}',
        '"\u00e9%s\U0001f600", "\u00fc"',
    ]
    for arguments in formats:
        printed = _run(f"PRINTF({arguments})")
        returned = _run(f"PRINT SPRINTF({arguments})")
        expect_equal(printed.error, None, f"PRINTF({arguments}): {printed.describe()}")
        expect_equal(
            returned.stdout, printed.stdout, f"SPRINTF matches PRINTF: {arguments}"
        )


def _random_built_ins_cover_their_whole_range():
    outcome = _run(
        "LET seen = [0, 0, 0]\n"
        "FOR (LET i = 0; i < 600; i++)\n"
        " LET r = RANDOM_RANGE(0, 3)\n"
        " seen[r] = seen[r] + 1\n"
        "ENDFOR\n"
        "PRINTLN seen[0] > 0 AND seen[1] > 0 AND seen[2] > 0, seen[0] + seen[1] + seen[2]\n"
        "LET floats = []\n"
        "LET ints = []\n"
        "FOR (LET i = 0; i < 400; i++)\n"
        " INSERT(floats, 0, RANDOM_FLOAT())\n"
        " INSERT(ints, 0, RANDOM())\n"
        "ENDFOR\n"
        "LET all_in_range = TRUE\n"
        "LET high_bit = FALSE\n"
        "FOR f IN floats\n"
        " IF f < 0 OR f >= 1 THEN all_in_range = FALSE ENDIF\n"
        "ENDFOR\n"
        "FOR n IN ints\n"
        " IF n < 0 OR n >= 4294967296 THEN all_in_range = FALSE ENDIF\n"
        " IF n >= 2147483648 THEN high_bit = TRUE ENDIF\n"
        "ENDFOR\n"
        "PRINTLN all_in_range, high_bit, floats[0] != floats[1] OR floats[1] != floats[2]"
    )
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(
        outcome.stdout, "1 600\n1 1 1\n", "random values stay in range and vary"
    )


def _list_and_dict_built_ins_work_in_place_for_every_alias():
    outcome = _run(
        "LET shared = [1, 2, 3]\n"
        "LET alias = shared\n"
        "INSERT(alias, 0, 0)\n"
        "POP(shared)\n"
        "PRINTLN shared, alias, shared == alias\n"
        "LET table = {1: 1, 2: 2}\n"
        "LET other = table\n"
        "DELETE(other, 1)\n"
        "PRINTLN table, LEN(table)\n"
        "FUNC mutate(a, d)\n INSERT(a, 0, 9)\n DELETE(d, 2)\nENDFUNC\n"
        "mutate(shared, table)\n"
        "PRINTLN shared, table"
    )
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(
        outcome.stdout,
        "[0, 1, 2] [0, 1, 2] 1\n{2: 2} 1\n[9, 0, 1, 2] {}\n",
        "in-place changes are visible through every reference",
    )


def _built_ins_keep_working_after_a_caught_error():
    outcome = _run(
        "FOR (LET i = 0; i < 50; i++)\n"
        " TRY\n"
        '  READ_FILE("missing")\n'
        " CATCH e\n"
        "  LET ignored = e\n"
        " ENDTRY\n"
        " TRY\n"
        "  APPLY(zero, [i])\n"
        " CATCH e\n"
        "  LET ignored = e\n"
        " ENDTRY\n"
        "ENDFOR\n"
        'WRITE_FILE("ok.txt", "fine")\n'
        'PRINTLN READ_FILE("ok.txt"), APPLY(one, [5]), EVAL("1 + 1")'
    )
    expect_equal(outcome.error, None, outcome.describe())
    expect_equal(outcome.stdout, "fine 5 2\n", "caught errors leave no damage behind")
