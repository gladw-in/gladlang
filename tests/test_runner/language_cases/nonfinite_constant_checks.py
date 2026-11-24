"""Checks for the non-finite number constants and division."""

from .core_native_support import _expect_error, _expect_output


def _nonfinite_constants_behave():
    cases = [
        ("INFINITY", "inf"),
        ("-INFINITY", "-inf"),
        ("-(-INFINITY)", "inf"),
        ("NAN", "nan"),
        ("-NAN", "nan"),
        ("INFINITY > 10 ** 300", "1"),
        ("-INFINITY < -(10 ** 300)", "1"),
        ("INFINITY == INFINITY", "1"),
        ("INFINITY == -INFINITY", "0"),
        ("INFINITY != 1", "1"),
        ("NAN == NAN", "0"),
        ("NAN != NAN", "1"),
        ("NAN < 1", "0"),
        ("NAN > 1", "0"),
        ("INFINITY <= INFINITY", "1"),
        ("ISNAN(NAN)", "1"),
        ("ISNAN(-NAN)", "1"),
        ("ISNAN(INFINITY)", "0"),
        ("ISNAN(1)", "0"),
        ("ISNAN(1.5)", "0"),
        ("ISNAN(10 ** 400)", "0"),
        ("ISNAN(TRUE)", "0"),
        ("ISINFINITY(INFINITY)", "1"),
        ("ISINFINITY(-INFINITY)", "1"),
        ("ISINFINITY(NAN)", "0"),
        ("ISINFINITY(1)", "0"),
        ("ISINFINITY(1.5e300)", "0"),
        ("ISINFINITY(10 ** 400)", "0"),
        ("ISINFINITY(FALSE)", "0"),
        ("STR(INFINITY)", "inf"),
        ("BOOL(NAN)", "1"),
    ]
    for expression, expected in cases:
        _expect_output(f"PRINT {expression}", expected, expression)

    _expect_output(
        'PRINT SPRINTF("%s %s %f %.2f", INFINITY, -INFINITY, NAN, INFINITY)',
        "inf -inf nan inf",
        "formatting",
    )

    _expect_output(
        "LET low = INFINITY\nLET high = -INFINITY\n"
        "FOR n IN [5, 2, 9]\n"
        " IF n < low THEN low = n ENDIF\n"
        " IF n > high THEN high = n ENDIF\n"
        "ENDFOR\n"
        "PRINT [low, high]",
        "[2, 9]",
        "INFINITY and -INFINITY as search bounds",
    )

    _expect_output(
        "LET d = {INFINITY: 1}\nPRINT d[INFINITY]", "1", "INFINITY as a dict key"
    )
    _expect_output(
        "LET d = {}\nd[NAN] = 1\nd[NAN] = 2\nPRINT LEN(d)", "1", "NAN as a dict key"
    )

    _expect_error(
        "INFINITY = 1", "Cannot reassign constant 'INFINITY'", "INFINITY is constant"
    )
    _expect_error("NAN = 1", "Cannot reassign constant 'NAN'", "NAN is constant")
    _expect_error(
        "LET INFINITY = 1", "already defined", "INFINITY cannot be redeclared"
    )
    _expect_error('ISNAN("x")', "Argument to ISNAN must be a Number", "ISNAN String")
    _expect_error(
        "ISINFINITY(NULL)", "Argument to ISINFINITY must be a Number", "ISINFINITY NULL"
    )
    _expect_error(
        "ISINFINITY([1])", "Argument to ISINFINITY must be a Number", "ISINFINITY List"
    )
    _expect_error("ISNAN()", "Expected 1, got 0", "ISNAN arity")
    _expect_error("ISINFINITY(1, 2)", "Expected 1, got 2", "ISINFINITY arity")


def _division_rejects_not_a_number_results():
    for statement in ("INFINITY / INFINITY", "NAN / 2", "2 / NAN"):
        _expect_error(statement, "Arithmetic result is not finite", statement)

    _expect_output("PRINT 1 / INFINITY", "0.0", "dividing by INFINITY stays finite")
    _expect_error("1 / 0", "Division by zero", "division by zero")
    _expect_output("PRINT 7 / 2", "3.5", "ordinary division")
