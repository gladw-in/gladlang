"""Behavior rows for the all-built-ins checks, part 3."""

TABLE_3 = {
    "LENGTH": (
        [('PRINTLN LENGTH("ab"), LENGTH([1, 2, 3])', "2 3\n")],
        [("LENGTH(5)", "LEN is not defined for Number")],
    ),
    "LIST_DIR": (
        [
            (
                'WRITE_FILE("b.txt", "")\nWRITE_FILE("a.txt", "")\nMKDIR("c")\n'
                'PRINTLN LIST_DIR(".")',
                '["a.txt", "b.txt", "c"]\n',
            )
        ],
        [('LIST_DIR("nope")', "LIST_DIR")],
    ),
    "LOCAL_TIME": (
        [
            (
                "LET t = LOCAL_TIME(1700000000)\n"
                'PRINTLN LEN(t), t["year"] >= 2023, t["month"] >= 1 AND t["month"] <= 12',
                "9 1 1\n",
            )
        ],
        [("LOCAL_TIME(NAN)", "Argument to LOCAL_TIME must be a finite number")],
    ),
    "MKDIR": (
        [('MKDIR("made")\nPRINTLN IS_DIR("made")', "1\n")],
        [
            ('MKDIR("made")\nMKDIR("made")', "MKDIR: 'made' already exists"),
            ('MKDIR("a/b")', "MKDIR: cannot create 'a/b'"),
        ],
    ),
    "MONOTONIC_TIME": (
        [("LET a = MONOTONIC_TIME()\nPRINTLN MONOTONIC_TIME() >= a", "1\n")],
        [("MONOTONIC_TIME(1)", "MONOTONIC_TIME takes no arguments")],
    ),
    "POP": (
        [
            (
                "LET l = [1, 2, 3]\nPRINTLN POP(l), POP(l, 0)\nPRINTLN l",
                "3 1\n[2]\n",
            )
        ],
        [
            ("LET l = []\nPOP(l)", "Cannot pop from an empty list"),
            ("LET l = [1]\nPOP(l, 3)", "List index 3 out of bounds"),
        ],
    ),
    "PRINTF": (
        [('PRINTF("%s|%d|%.1f|%%", "a", 3, 2.5)', "a|3|2.5|%")],
        [
            ('PRINTF("%5d", 3)', "Unsupported format specifier '%5'"),
            ("PRINTF()", "PRINTF expects at least a format string"),
        ],
    ),
    "RANDOM": (
        [("LET r = RANDOM()\nPRINTLN r >= 0 AND r < 4294967296", "1\n")],
        [("RANDOM(1)", "RANDOM takes no arguments")],
    ),
    "RANDOM_FLOAT": (
        [("LET r = RANDOM_FLOAT()\nPRINTLN r >= 0 AND r < 1", "1\n")],
        [("RANDOM_FLOAT(1)", "RANDOM_FLOAT takes no arguments")],
    ),
    "RANDOM_RANGE": (
        [
            ("PRINTLN RANDOM_RANGE(5, 6), RANDOM_RANGE(-3, -2)", "5 -3\n"),
            ("LET r = RANDOM_RANGE(0, 10)\nPRINTLN r >= 0 AND r < 10", "1\n"),
        ],
        [
            ("RANDOM_RANGE(6, 5)", "start must be less than stop"),
            ("RANDOM_RANGE(0, INFINITY)", "must be finite numbers"),
            ('RANDOM_RANGE("a", 1)', "Both arguments to RANDOM_RANGE must be Numbers"),
        ],
    ),
    "READ_BYTES": (
        [
            (
                'WRITE_BYTES("b.bin", [0, 127, 255])\nPRINTLN READ_BYTES("b.bin")',
                "[0, 127, 255]\n",
            )
        ],
        [('READ_BYTES("nope")', "READ_BYTES: cannot open 'nope'")],
    ),
    "READ_FILE": (
        [('WRITE_FILE("r.txt", "héllo\\n")\nPRINTLN READ_FILE("r.txt")', "héllo\n\n")],
        [('READ_FILE("nope")', "READ_FILE: cannot open 'nope'")],
    ),
}
