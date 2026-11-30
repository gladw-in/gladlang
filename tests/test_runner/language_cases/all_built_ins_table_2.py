"""Behavior rows for the all-built-ins checks, part 2."""

TABLE_2 = {
    "EVAL": (
        [('PRINTLN EVAL("1 + 2 * 3")', "7\n")],
        [("EVAL(5)", "Argument to EVAL must be a String")],
    ),
    "FILE_EXISTS": (
        [
            (
                'WRITE_FILE("e.txt", "x")\nPRINTLN FILE_EXISTS("e.txt"), '
                'FILE_EXISTS("."), FILE_EXISTS("nope")',
                "1 1 0\n",
            )
        ],
        [("FILE_EXISTS(5)", "Path argument to FILE_EXISTS must be a String")],
    ),
    "FILE_SIZE": (
        [('WRITE_FILE("s.txt", "hello")\nPRINTLN FILE_SIZE("s.txt")', "5\n")],
        [
            ('FILE_SIZE("nope")', "FILE_SIZE: cannot get the size of 'nope'"),
            ('MKDIR("d")\nFILE_SIZE("d")', "FILE_SIZE: 'd' is not a regular file"),
        ],
    ),
    "FLOAT": (
        [('PRINTLN FLOAT("2.5"), FLOAT(3), FLOAT("1e3")', "2.5 3.0 1000.0\n")],
        [('FLOAT("x")', "Cannot convert 'x' to FLOAT")],
    ),
    "FLUSH": (
        [('PRINT "a"\nFLUSH()\nPRINT "b"', "ab")],
        [("FLUSH(1)", "Incorrect argument count for 'FLUSH'")],
    ),
    "GETATTR": (
        [
            (
                'PRINTLN GETATTR(p, "a"), GETATTR(Color, "RED"), GETATTR(p, "hi")()',
                "1 Color.RED 1\n",
            ),
        ],
        [('GETATTR(p, "nope")', "Instance of 'P' has no attribute 'nope'")],
    ),
    "INSERT": (
        [
            (
                "LET l = [1, 2, 3]\nINSERT(l, 0, 9)\nINSERT(l, 4, 8)\nINSERT(l, -1, 7)\nPRINTLN l",
                "[9, 1, 2, 3, 7, 8]\n",
            )
        ],
        [("LET l = [1]\nINSERT(l, 5, 9)", "List index 5 out of bounds")],
    ),
    "INT": (
        [
            (
                'PRINTLN INT("42"), INT(3.9), INT(-3.9), INT("  7 "), INT(TRUE)',
                "42 3 -3 7 1\n",
            )
        ],
        [
            ('INT("x")', "Cannot convert 'x' to INT"),
            ('INT("0x10")', "Cannot convert '0x10' to INT"),
            ("INT(INFINITY)", "INT"),
        ],
    ),
    "ISINFINITY": (
        [
            (
                "PRINTLN ISINFINITY(INFINITY), ISINFINITY(-INFINITY), ISINFINITY(NAN), ISINFINITY(5)",
                "1 1 0 0\n",
            )
        ],
        [('ISINFINITY("x")', "Argument to ISINFINITY must be a Number")],
    ),
    "ISNAN": (
        [("PRINTLN ISNAN(NAN), ISNAN(INFINITY), ISNAN(5)", "1 0 0\n")],
        [('ISNAN("x")', "Argument to ISNAN must be a Number")],
    ),
    "IS_DIR": (
        [
            (
                'MKDIR("d")\nWRITE_FILE("f.txt", "x")\n'
                'PRINTLN IS_DIR("d"), IS_DIR("f.txt"), IS_DIR("nope")',
                "1 0 0\n",
            )
        ],
        [("IS_DIR(5)", "Path argument to IS_DIR must be a String")],
    ),
    "LEN": (
        [('PRINTLN LEN("héllo"), LEN([1, 2]), LEN({"a": 1}), LEN("")', "5 2 1 0\n")],
        [("LEN(5)", "LEN is not defined for Number")],
    ),
}
