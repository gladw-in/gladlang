"""Checks for APPLY and CLASS_NAME."""

from ..cli_support import expect_equal, expect_in
from .core_native_support import _expect_error, _expect_output
from .outcome import evaluate


def _apply_calls_every_kind_of_function():
    source = (
        "FUNC add(a, b)\n RETURN a + b\nENDFUNC\n"
        'FUNC pick(a)\n RETURN "one"\nENDFUNC\n'
        'FUNC pick(a, b)\n RETURN "two"\nENDFUNC\n'
        "FUNC count_down(n)\n"
        " IF n == 0 THEN RETURN 0 ENDIF\n"
        " RETURN count_down(n - 1)\n"
        "ENDFUNC\n"
        "CLASS Box\n FUNC Box(v)\n  THIS.v = v\n ENDFUNC\n"
        " FUNC grow(by)\n  THIS.v = THIS.v + by\n  RETURN THIS.v\n ENDFUNC\nENDCLASS\n"
        "LET box = NEW Box(1)\n"
        "LET args = [4, 5]\n"
        "PRINTLN APPLY(add, args)\n"
        "PRINTLN args\n"
        "PRINTLN APPLY(pick, [1])\n"
        "PRINTLN APPLY(pick, [1, 2])\n"
        "PRINTLN APPLY(LEN, [[1, 2, 3]])\n"
        "PRINTLN APPLY(FUNC() RETURN 7 ENDFUNC, [])\n"
        "PRINTLN APPLY(box.grow, [10])\n"
        "PRINTLN box.v\n"
        "PRINTLN APPLY(APPLY, [add, [1, 2]])\n"
        "PRINTLN APPLY(count_down, [5000])\n"
        "LET kept = [3, 4]\n"
        "APPLY(INSERT, [kept, 0, 9])\n"
        "PRINTLN kept\n"
    )
    _expect_output(
        source,
        "9\n[4, 5]\none\ntwo\n3\n7\n11\n11\n3\n0\n[9, 3, 4]\n",
        "APPLY calls functions, methods, built-ins, and overloads",
    )


def _apply_rejects_bad_calls():
    prelude = (
        "FUNC add(a, b)\n RETURN a + b\nENDFUNC\n"
        "CLASS Dog\n FUNC Dog()\n ENDFUNC\nENDCLASS\n"
    )
    cases = [
        ("APPLY(5, [])", "First argument to APPLY must be a function"),
        ('APPLY("add", [1, 2])', "First argument to APPLY must be a function"),
        ("APPLY(NULL, [])", "First argument to APPLY must be a function"),
        ("APPLY(Dog, [])", "First argument to APPLY must be a function"),
        ("APPLY(add, 5)", "Second argument to APPLY must be a List"),
        ('APPLY(add, {"a": 1})', "Second argument to APPLY must be a List"),
        ("APPLY(add, [1])", "Incorrect argument count for 'add'. Expected 2, got 1"),
        ("APPLY(add, [1, 2, 3])", "Expected 2, got 3"),
        ("APPLY(LEN, [])", "Incorrect argument count for 'LEN'"),
        ("APPLY(add)", "Incorrect argument count for 'APPLY'. Expected 2, got 1"),
        ("APPLY()", "Incorrect argument count for 'APPLY'. Expected 2, got 0"),
        ("APPLY(add, [1, 2], 3)", "Expected 2, got 3"),
    ]
    for statement, fragment in cases:
        _expect_error(prelude + statement, fragment, statement)


def _apply_keeps_the_callee_traceback():
    source = (
        "FUNC boom(x)\n RETURN x / 0\nENDFUNC\n"
        "TRY\n APPLY(boom, [1])\nCATCH e\n PRINTLN e\nENDTRY\n"
        "APPLY(boom, [2])\n"
    )
    outcome = evaluate(source)
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_equal(outcome.stdout, "Division by zero\n", "the error can be caught")
    expect_in("Division by zero", outcome.error or "", "uncaught error")
    expect_in("in boom", outcome.error or "", "callee frame in the traceback")


def _apply_recursion_is_limited():
    outcome = evaluate("FUNC f(n)\n RETURN 1 + APPLY(f, [n + 1])\nENDFUNC\nf(0)")
    expect_equal(outcome.python_exception, None, "no Python exception")
    expect_in("recursion", (outcome.error or "").lower(), "recursion error")


def _class_name_reports_the_class():
    source = (
        "CLASS Animal\n FUNC Animal()\n ENDFUNC\nENDCLASS\n"
        "CLASS Dog INHERITS Animal\n FUNC Dog()\n  SUPER()\n ENDFUNC\nENDCLASS\n"
        "PRINTLN CLASS_NAME(NEW Animal())\n"
        "PRINTLN CLASS_NAME(NEW Dog())\n"
        'PRINTLN CLASS_NAME(NEW Dog()) == "Dog"\n'
        "PRINTLN LEN(CLASS_NAME(NEW Animal()))\n"
    )
    _expect_output(source, "Animal\nDog\n1\n6\n", "CLASS_NAME")

    prelude = "CLASS Dog\n FUNC Dog()\n ENDFUNC\nENDCLASS\n"
    for statement in (
        "CLASS_NAME(5)",
        'CLASS_NAME("Dog")',
        "CLASS_NAME(NULL)",
        "CLASS_NAME(Dog)",
        "CLASS_NAME([1])",
    ):
        _expect_error(
            prelude + statement,
            "Argument to CLASS_NAME must be an Instance",
            statement,
        )

    _expect_error(prelude + "CLASS_NAME()", "Expected 1, got 0", "no arguments")
