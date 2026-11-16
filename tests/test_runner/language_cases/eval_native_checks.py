"""Checks for EVAL results, scopes, and errors."""

from ..cli_support import expect_equal, expect_in
from .core_native_support import _expect_error, _expect_output
from .outcome import evaluate


def _eval_returns_the_last_value():
    cases = [
        ('EVAL("1 + 2 * 3")', "7\n"),
        ('EVAL("\\"a\\" + \\"b\\"")', "ab\n"),
        ('EVAL("LET inner = 4\\ninner * inner")', "16\n"),
        ('EVAL("")', "null\n"),
        ('EVAL("   \\n  ")', "null\n"),
        ('EVAL("# only a comment")', "null\n"),
        ('EVAL("[1, 2, 3]")', "[1, 2, 3]\n"),
        ('EVAL("PRINTLN 5")', "5\nnull\n"),
        ('EVAL("FUNC twice(x) RETURN x * 2 ENDFUNC\\ntwice(21)")', "42\n"),
        ('EVAL("CLASS A FUNC A() ENDFUNC ENDCLASS\\nCLASS_NAME(NEW A())")', "A\n"),
        ('EVAL("INFINITY")', "inf\n"),
        ('EVAL("-INFINITY")', "-inf\n"),
        ('EVAL(EVAL("\\"1 + 1\\""))', "2\n"),
    ]
    for expression, expected in cases:
        _expect_output(f"PRINTLN {expression}", expected, expression)


def _eval_runs_in_a_child_scope():
    source = (
        'LET make = EVAL("FUNC() RETURN 5 ENDFUNC")\n'
        "PRINTLN make()\n"
        "LET outer = 10\n"
        'PRINTLN EVAL("outer * 2")\n'
        'EVAL("outer = outer + 1")\n'
        "PRINTLN outer\n"
        'EVAL("LET hidden = 1")\n'
        "TRY\n PRINTLN hidden\nCATCH e\n PRINTLN e\nENDTRY\n"
        'LET outer_function = FUNC(n) RETURN EVAL("n * 100") ENDFUNC\n'
        "PRINTLN outer_function(3)\n"
        "FUNC add(a, b)\n RETURN a + b\nENDFUNC\n"
        'PRINTLN EVAL("add(20, 22)")\n'
        "CLASS Secret\n FUNC Secret()\n  PRIVATE THIS.code = 7\n ENDFUNC\n"
        ' PUBLIC FUNC read()\n  RETURN EVAL("THIS.code")\n ENDFUNC\nENDCLASS\n'
        "PRINTLN (NEW Secret()).read()\n"
    )
    _expect_output(
        source,
        "5\n20\n11\n'hidden' is not defined\n300\n42\n7\n",
        "EVAL scoping",
    )


def _eval_reports_syntax_errors():
    cases = [
        ('EVAL("1 +")', "EVAL: Invalid Syntax: "),
        ('EVAL("1 +")', "(line 1, column 4)"),
        ('EVAL("LET a = 1\\n@")', "EVAL: Illegal Character"),
        ('EVAL("LET a = 1\\n@")', "(line 2, column 1)"),
        ('EVAL("RETURN 1")', "'RETURN' outside of function"),
        ('EVAL("BREAK")', "'BREAK' outside of loop"),
        ('EVAL("IF 1 THEN")', "EVAL: Invalid Syntax"),
    ]
    for statement, fragment in cases:
        _expect_error(statement, fragment, f"{statement} -> {fragment}")

    caught = evaluate('TRY\n EVAL("1 +")\nCATCH e\n PRINTLN LEN(e) > 10\nENDTRY')
    expect_equal(caught.stdout, "1\n", "syntax errors can be caught")


def _eval_reports_runtime_errors():
    outcome = evaluate('LET a = 1\nEVAL("LET b = 2\\nb / 0")')
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_in("Division by zero", outcome.error or "", "message")
    expect_in("File <eval>, line 2, in <eval>", outcome.error or "", "eval frame")

    caught = evaluate(
        'TRY\n EVAL("THROW \\"boom\\"")\nCATCH e\n PRINTLN "caught " + e\nENDTRY'
    )
    expect_equal(caught.error, None, caught.describe())
    expect_equal(caught.stdout, "caught boom\n", "THROW inside EVAL")

    for statement, fragment in (
        ("EVAL(5)", "Argument to EVAL must be a String"),
        ("EVAL(NULL)", "Argument to EVAL must be a String"),
        ("EVAL()", "Incorrect argument count for 'EVAL'. Expected 1, got 0"),
        ('EVAL("1", "2")', "Incorrect argument count for 'EVAL'. Expected 1, got 2"),
        ('EVAL("LET INFINITY = 1")', "Cannot shadow constant 'INFINITY'"),
        ('EVAL("INFINITY = 1")', "Cannot reassign constant 'INFINITY'"),
    ):
        _expect_error(statement, fragment, statement)
