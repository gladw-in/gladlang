"""Success rows for the edge-case checks, part 2."""

SUCCESSES_2 = [
    ('SETATTR(k, "newfield", 1)\nPRINTLN k.newfield', "1\n"),
    ('SETATTR(k, "x", NULL)\nPRINTLN k.x', "null\n"),
    ('SETATTR(Kid, "count", 5)\nPRINTLN Kid.count', "5\n"),
    ("PRINTLN ATTRS(k)", '["x", "y", "id", "tag", "count", "peek", "who"]\n'),
    (
        "PRINTLN ATTRS(Kid), ATTRS(Base), ATTRS(Dir)",
        '["tag", "count"] [] ["UP", "DOWN"]\n',
    ),
    (
        'LET n = NEW Base()\nSETATTR(n, "extra", 1)\nPRINTLN ATTRS(n)',
        '["x", "extra", "who"]\n',
    ),
    ("PRINTLN CLASS_NAME(k), CLASS_NAME(NEW Base())", "Kid Base\n"),
    (
        "PRINTLN APPLY(zero, []), APPLY(one, [[1, 2]]), APPLY(one, [NULL])",
        "0 [1, 2] null\n",
    ),
    ("LET l = [1]\nAPPLY(grow, [l])\nPRINTLN l", "[99, 1]\n"),
    (
        "PRINTLN APPLY(APPLY, [one, [5]]), APPLY(k.who, []), APPLY(LEN, [[1, 2, 3]])",
        "5 base 3\n",
    ),
    (
        "PRINTLN APPLY(FUNC(a, b) RETURN a - b ENDFUNC, [10, 3]), APPLY(STR, [1])",
        "7 1\n",
    ),
    ('PRINTLN APPLY(GETATTR(k, "who"), [])', "base\n"),
    (
        'PRINTLN EVAL("1\\n2\\n3"), EVAL("# c\\n5 # trailing"), EVAL("\\n\\n7\\n\\n")',
        "3 5 7\n",
    ),
    ('PRINTLN EVAL("\\"\u00e9\U0001f600\\"")', "\u00e9\U0001f600\n"),
    ('LET l = [1]\nLET same = EVAL("l")\nINSERT(same, 0, 9)\nPRINTLN l', "[9, 1]\n"),
    ('PRINTLN EVAL("TRY\\n 1 / 0\\nCATCH e\\n 42\\nENDTRY")', "42\n"),
    ('PRINTLN EVAL("FUNC g() RETURN 7 ENDFUNC\\ng")', "<function g>\n"),
    (
        'PRINTLN EVAL("k.who()"), EVAL("one(5)"), EVAL("ENUM E A B ENDENUM\\nE.B")',
        "base 5 E.B\n",
    ),
    (
        'PRINTLN EVAL("[x * 2 FOR x IN [1, 2, 3]]"), EVAL("IF 1 THEN 5 ELSE 6 ENDIF")',
        "[2, 4, 6] 5\n",
    ),
    ('PRINTLN EVAL("1" + "+1" * 200), EVAL("(" * 100 + "1" + ")" * 100)', "201 1\n"),
    ('PRINTLN EVAL("{\\"a\\": 1}"), EVAL("\\"x\\" * 3")', '{"a": 1} xxx\n'),
    (
        "PRINTLN ISNAN(TRUE), ISINFINITY(FALSE), ISNAN(-0.0), ISINFINITY(-0.0), ISINFINITY(1e308)",
        "0 0 0 0 0\n",
    ),
    ('WRITE_FILE("sp ace.txt", "a")\nPRINTLN READ_FILE("sp ace.txt")', "a\n"),
    (
        'WRITE_FILE("\u00e9\u65e5\u672c.txt", "u")\nPRINTLN LIST_DIR(".")',
        '["\u00e9\u65e5\u672c.txt"]\n',
    ),
    (
        'MKDIR("d")\nWRITE_FILE("d/f.txt", "n")\n'
        'PRINTLN READ_FILE("d/f.txt"), READ_FILE("./d/f.txt"), '
        'READ_FILE("d//f.txt"), READ_FILE("d/./f.txt")',
        "n n n n\n",
    ),
    ('MKDIR("d/")\nPRINTLN IS_DIR("d"), IS_DIR("d/")', "1 1\n"),
    ('MKDIR("d")\nMKDIR("d/e/")\nPRINTLN IS_DIR("d/e")', "1\n"),
    (
        'MKDIR("a")\nPRINTLN FILE_EXISTS("a/"), FILE_EXISTS("./."), FILE_EXISTS("a/../a")',
        "1 1 1\n",
    ),
    ('PRINTLN FILE_EXISTS("x" * 300), FILE_EXISTS("a" * 5000)', "0 0\n"),
    ('MKDIR("d")\nPRINTLN IS_DIR("d/..")', "1\n"),
    (
        'WRITE_FILE("a.txt", "x\\r\\ny")\nPRINTLN READ_BYTES("a.txt")',
        "[120, 13, 10, 121]\n",
    ),
    (
        'WRITE_FILE("a.txt", "a" + UNICODE(0) + "b")\nPRINTLN FILE_SIZE("a.txt"), LEN(READ_FILE("a.txt"))',
        "3 3\n",
    ),
    (
        'WRITE_FILE("a.txt", "")\nPRINTLN FILE_SIZE("a.txt"), READ_FILE("a.txt") == ""',
        "0 1\n",
    ),
    (
        'WRITE_FILE("a.txt", "long")\nWRITE_FILE("a.txt", "s")\nPRINTLN READ_FILE("a.txt")',
        "s\n",
    ),
    ('WRITE_FILE("a.txt", "x", TRUE)\nPRINTLN READ_FILE("a.txt")', "x\n"),
]
