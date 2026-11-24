"""Checks that non-finite values never reach Python."""

from ..cli_support import expect_equal
from .outcome import evaluate


def _nonfinite_values_never_reach_python():
    statements = [
        "INFINITY + 1",
        "INFINITY - INFINITY",
        "INFINITY * 0",
        "INFINITY / INFINITY",
        "NAN / 2",
        "NAN + 1",
        "INFINITY // 2",
        "NAN // 2",
        "INFINITY % 2",
        "NAN % 2",
        "INFINITY ** 2",
        "2 ** INFINITY",
        "INFINITY << 1",
        "1 << INFINITY",
        "INFINITY & 1",
        "1 | NAN",
        "~INFINITY",
        "INFINITY ^ 3",
        "INT(INFINITY)",
        "INT(NAN)",
        "FLOAT(INFINITY)",
        "FLOAT(NAN)",
        "[1, 2, 3][INFINITY]",
        "[1, 2, 3][NAN]",
        '"abc"[INFINITY]',
        "[1, 2, 3][0:INFINITY]",
        "[1, 2, 3][NAN:]",
        '"a" * INFINITY',
        "[1] * NAN",
        "INSERT([1], INFINITY, 1)",
        "POP([1], NAN)",
        "UNICODE(INFINITY)",
        "UNICODE(NAN)",
        "EXIT(INFINITY)",
        "EXIT(NAN)",
        "DELAY(INFINITY)",
        "DELAY(NAN)",
        "RANDOM_RANGE(NAN, 1)",
        "RANDOM_RANGE(0, INFINITY)",
        'PRINTF("%d", INFINITY)',
        'PRINTF("%d", NAN)',
        'SPRINTF("%d", INFINITY)',
        "LET v = INFINITY\nv++",
        "LET v = NAN\n--v",
        "LET v = INFINITY\nv += 1",
        "LOCAL_TIME(INFINITY)",
        "LOCAL_TIME(NAN)",
        'STRFTIME(NAN, "%Y")',
        'WRITE_BYTES("n.bin", [INFINITY])',
        'WRITE_BYTES("n.bin", [NAN])',
        "APPLY(LEN, [INFINITY])",
        "STR(NAN) + STR(INFINITY)",
        "BOOL(INFINITY)",
        "LET d = {INFINITY: NAN}\nd[NAN] = INFINITY\nSTR(d)",
        "[INFINITY, NAN] == [INFINITY, NAN]",
    ]
    for statement in statements:
        outcome = evaluate(statement)
        expect_equal(
            outcome.python_exception, None, f"{statement!r}: no Python exception"
        )
