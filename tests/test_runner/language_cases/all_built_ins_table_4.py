"""Behavior rows for the all-built-ins checks, part 4."""

TABLE_4 = {
    "RENAME": (
        [
            (
                'WRITE_FILE("old.txt", "x")\nRENAME("old.txt", "new.txt")\n'
                'PRINTLN FILE_EXISTS("old.txt"), FILE_EXISTS("new.txt")',
                "0 1\n",
            )
        ],
        [
            ('RENAME("nope", "x")', "RENAME: 'nope' does not exist"),
            (
                'WRITE_FILE("a", "")\nWRITE_FILE("b", "")\nRENAME("a", "b")',
                "RENAME: 'b' already exists",
            ),
        ],
    ),
    "SETATTR": (
        [('PRINTLN SETATTR(p, "a", 9)\nPRINTLN p.a', "9\n9\n")],
        [('SETATTR(5, "a", 1)', "SETATTR")],
    ),
    "SPRINTF": (
        [('PRINTLN SPRINTF("%s|%d|%.1f|%%", "a", 3, 2.5)', "a|3|2.5|%\n")],
        [("SPRINTF()", "SPRINTF expects at least a format string")],
    ),
    "STR": (
        [
            (
                'PRINTLN STR(5), STR(2.50), STR([1, "a"]), STR(NULL), STR({"a": 1})',
                '5 2.5 [1, "a"] null {"a": 1}\n',
            )
        ],
        [("STR()", "STR")],
    ),
    "STRFTIME": (
        [
            (
                'PRINTLN STRFTIME(1700000000, "%Y") == STR(LOCAL_TIME(1700000000)["year"])',
                "1\n",
            )
        ],
        [('STRFTIME(0, "%Q")', "STRFTIME: unsupported directive '%Q'")],
    ),
    "TIME": (
        [("PRINTLN TIME() > 1.7e9", "1\n")],
        [("TIME(1)", "TIME")],
    ),
    "TIME_MILLIS": (
        [("PRINTLN TIME_MILLIS() > 1700000000000", "1\n")],
        [("TIME_MILLIS(1)", "TIME_MILLIS")],
    ),
    "TIME_NANOS": (
        [("PRINTLN TIME_NANOS() > 1700000000000000000", "1\n")],
        [("TIME_NANOS(1)", "TIME_NANOS")],
    ),
    "TIME_SECONDS": (
        [("PRINTLN TIME_SECONDS() > 1700000000", "1\n")],
        [("TIME_SECONDS(1)", "TIME_SECONDS")],
    ),
    "WRITE_BYTES": (
        [
            (
                'WRITE_BYTES("w.bin", [1, 2])\nWRITE_BYTES("w.bin", [3], TRUE)\n'
                'PRINTLN READ_BYTES("w.bin")',
                "[1, 2, 3]\n",
            )
        ],
        [
            (
                'WRITE_BYTES("w.bin", [256])',
                "WRITE_BYTES byte at index 0 must be between 0 and 255",
            )
        ],
    ),
    "WRITE_FILE": (
        [
            (
                'WRITE_FILE("w.txt", "a")\nWRITE_FILE("w.txt", "b", TRUE)\n'
                'PRINTLN READ_FILE("w.txt")',
                "ab\n",
            )
        ],
        [('WRITE_FILE("w.txt", 5)', "Text argument to WRITE_FILE must be a String")],
    ),
}
