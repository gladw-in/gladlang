"""Success rows for the edge-case checks, part 3."""

SUCCESSES_3 = [
    (
        'WRITE_FILE("a.txt", "\u00e9\U0001f600")\nPRINTLN FILE_SIZE("a.txt"), READ_BYTES("a.txt")',
        "6 [195, 169, 240, 159, 152, 128]\n",
    ),
    ('WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", 0)\nPRINTLN READ_FILE("a")', "2\n"),
    ('WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", "")\nPRINTLN READ_FILE("a")', "2\n"),
    ('WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", [])\nPRINTLN READ_FILE("a")', "2\n"),
    ('WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", NULL)\nPRINTLN READ_FILE("a")', "2\n"),
    (
        'WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", "yes")\nPRINTLN READ_FILE("a")',
        "12\n",
    ),
    ('WRITE_FILE("a", "1")\nWRITE_FILE("a", "2", [0])\nPRINTLN READ_FILE("a")', "12\n"),
    ('PRINTLN LIST_DIR(".")', "[]\n"),
    ('MKDIR("e")\nPRINTLN LIST_DIR("e")', "[]\n"),
    (
        'WRITE_FILE(".hid", "")\nWRITE_FILE("B", "")\nWRITE_FILE("a", "")\n'
        'WRITE_FILE("\u00e9", "")\nWRITE_FILE("Z", "")\nPRINTLN LIST_DIR(".")',
        '[".hid", "B", "Z", "a", "\u00e9"]\n',
    ),
    ('WRITE_FILE("a", "1")\nRENAME("a", "a")\nPRINTLN READ_FILE("a")', "1\n"),
    (
        'MKDIR("d")\nWRITE_FILE("d/x", "1")\nRENAME("d", "e")\nPRINTLN READ_FILE("e/x"), FILE_EXISTS("d")',
        "1 0\n",
    ),
    (
        'MKDIR("d")\nWRITE_FILE("x", "1")\nRENAME("x", "d/x")\nPRINTLN READ_FILE("d/x"), FILE_EXISTS("x")',
        "1 0\n",
    ),
    ('WRITE_FILE("a", "1")\nRENAME("a", "A")\nPRINTLN LIST_DIR(".")', '["A"]\n'),
    ('WRITE_BYTES("b", [])\nPRINTLN FILE_SIZE("b"), READ_BYTES("b")', "0 []\n"),
    ('WRITE_BYTES("b", [1], TRUE)\nPRINTLN READ_BYTES("b")', "[1]\n"),
    (
        'WRITE_BYTES("b", [0, 0, 0])\nPRINTLN READ_BYTES("b"), FILE_SIZE("b")',
        "[0, 0, 0] 3\n",
    ),
    ('WRITE_FILE("b", "\u00e9")\nPRINTLN READ_BYTES("b")', "[195, 169]\n"),
    ('WRITE_BYTES("b", [195, 169])\nPRINTLN READ_FILE("b")', "\u00e9\n"),
    (
        'WRITE_BYTES("b", [1, 2, 3])\nWRITE_BYTES("b", [9])\nPRINTLN READ_BYTES("b")',
        "[9]\n",
    ),
    (
        'PRINTLN LOCAL_TIME(0)["year"] >= 1969, LOCAL_TIME(2147483647)["year"] >= 2038',
        "1 1\n",
    ),
    (
        'PRINTLN LOCAL_TIME(2147483648)["year"] >= 2038, LOCAL_TIME(32503680000)["year"] >= 2999',
        "1 1\n",
    ),
    (
        'PRINTLN LOCAL_TIME(1700000000.9)["second"] == LOCAL_TIME(1700000000)["second"]',
        "1\n",
    ),
    (
        'PRINTLN LOCAL_TIME(TRUE)["year"] >= 1969, LOCAL_TIME(FALSE)["year"] >= 1969',
        "1 1\n",
    ),
    (
        'PRINTLN STRFTIME(0, "") == "", STRFTIME(0, "%%"), STRFTIME(0, "no directives")',
        "1 % no directives\n",
    ),
    (
        'PRINTLN STRFTIME(0, "%Y" * 250) != "", STRFTIME(0, "\u00e9\U0001f600")',
        "1 \u00e9\U0001f600\n",
    ),
    ('PRINTLN STRFTIME(1700000000.5, "%S") == STRFTIME(1700000000, "%S")', "1\n"),
    ('PRINTLN LEN(STRFTIME(0, "%p%p")), LEN(STRFTIME(0, "%c")) > 5', "4 1\n"),
    ('PRINTLN STRFTIME(0, "%Z") != "", STRFTIME(0, "%z") != ""', "1 1\n"),
    ("PRINTLN RANDOM_RANGE(0, 1), RANDOM_RANGE(-1, 0), RANDOM_RANGE(7, 8)", "0 -1 7\n"),
    (
        "PRINTLN RANDOM_RANGE(0, 10 ** 30) < 10 ** 30, RANDOM_RANGE(0, 10 ** 400) < 10 ** 400",
        "1 1\n",
    ),
    (
        "PRINTLN RANDOM_RANGE(-10 ** 30, 10 ** 30) >= -10 ** 30, RANDOM_RANGE(TRUE, 3) >= 1",
        "1 1\n",
    ),
    ("DELAY(0)\nDELAY(1e-9)\nDELAY(-0.0)\nPRINT 1", "1"),
    ("CLEAR()\nCLEAR()\nPRINT 1", "1"),
    ("FLUSH()\nFLUSH()\nFLUSH()\nPRINT 1", "1"),
    ("LET i = 0\nWHILE i < 500\n FLUSH()\n i++\nENDWHILE\nPRINT i", "500"),
]
