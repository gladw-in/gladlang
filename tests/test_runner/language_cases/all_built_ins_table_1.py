"""Behavior rows for the all-built-ins checks, part 1."""

TABLE_1 = {
    "APPLY": (
        [("FUNC a(x, y)\n RETURN x * y\nENDFUNC\nPRINTLN APPLY(a, [6, 7])", "42\n")],
        [("APPLY(1, [])", "First argument to APPLY must be a function")],
    ),
    "ATTRS": (
        [
            ("PRINTLN ATTRS(p)", '["a", "b", "hi"]\n'),
            ("PRINTLN ATTRS(Color)", '["RED", "GREEN"]\n'),
        ],
        [("ATTRS(5)", "First argument to ATTRS must be an Instance, Class, or Enum")],
    ),
    "BOOL": (
        [
            (
                'PRINTLN BOOL(0), BOOL(1), BOOL(""), BOOL("a"), BOOL([]), BOOL([0]),'
                " BOOL({}), BOOL(NULL), BOOL(0.0)",
                "0 1 0 1 0 1 0 0 0\n",
            )
        ],
        [("BOOL()", "BOOL")],
    ),
    "UNICODE": (
        [
            (
                "PRINTLN UNICODE(65), UNICODE(8364), UNICODE(UNICODE(1114111)), UNICODE(65.0)",
                "A € 1114111 A\n",
            ),
            ('PRINTLN UNICODE("A"), UNICODE("€")', "65 8364\n"),
        ],
        [
            ("UNICODE(-1)", "UNICODE code must be a Unicode code point"),
            ("UNICODE(55296)", "UNICODE code must be a Unicode code point"),
            ("UNICODE(1114112)", "UNICODE code must be a Unicode code point"),
            ("UNICODE(65.5)", "Argument to UNICODE must be an integer"),
            ("UNICODE(NULL)", "Argument to UNICODE must be a String or a Number"),
            ("UNICODE([65])", "Argument to UNICODE must be a String or a Number"),
            ('UNICODE("")', "UNICODE expects a String of exactly one character, got 0"),
            (
                'UNICODE("ab")',
                "UNICODE expects a String of exactly one character, got 2",
            ),
        ],
    ),
    "CLASS_NAME": (
        [("PRINTLN CLASS_NAME(p)", "P\n")],
        [("CLASS_NAME(5)", "Argument to CLASS_NAME must be an Instance")],
    ),
    "CLEAR": (
        [("CLEAR()\nPRINT 1", "1")],
        [("CLEAR(1)", "CLEAR")],
    ),
    "DELAY": (
        [("DELAY(0)\nDELAY(0.01)\nPRINT 1", "1")],
        [
            ("DELAY(-1)", "DELAY argument must not be negative"),
            ("DELAY(61)", "exceeds the maximum allowed delay (60 seconds)"),
            ('DELAY("x")', "Argument to DELAY must be a Number"),
        ],
    ),
    "DELETE": (
        [
            (
                'LET d = {"a": 1, "b": 2}\nPRINTLN DELETE(d, "a")\nPRINTLN d',
                '1\n{"b": 2}\n',
            )
        ],
        [
            ('LET d = {}\nDELETE(d, "z")', "Key 'z' not found"),
            ("DELETE([1], 0)", "First argument to DELETE must be a Dict"),
        ],
    ),
    "DELETE_FILE": (
        [
            (
                'WRITE_FILE("gone.txt", "x")\nDELETE_FILE("gone.txt")\n'
                'PRINTLN FILE_EXISTS("gone.txt")',
                "0\n",
            )
        ],
        [
            (
                'DELETE_FILE("missing.txt")',
                "DELETE_FILE: 'missing.txt' is not an existing file",
            )
        ],
    ),
}
