"""Prelude and operator tables for the value-protocol sweep."""

PRELUDE = """CLASS Base
  FUNC Base()
    THIS.v = 1
  ENDFUNC
  FUNC get()
    RETURN THIS.v
  ENDFUNC
ENDCLASS
CLASS Child INHERITS Base
  FUNC Child()
    SUPER()
  ENDFUNC
ENDCLASS
ENUM Color
  RED
  GREEN
ENDENUM
FUNC add(a, b)
  RETURN a + b
ENDFUNC
LET n = 5
LET f1 = 1.5
LET nul = NULL
LET s = "abc"
LET l = [1, 2]
LET d = {"a": 1}
LET fn = add
LET cls = Base
LET inst = NEW Child()
LET en = Color
LET member = Color.RED
LET ty = Number
LET bm = inst.get
"""

BINARY = (
    "added_to subbed_by multed_by dived_by modded_by floordived_by powed_by get_comparison_eq "
    "get_comparison_lt get_comparison_gt get_comparison_lte get_comparison_gte bitted_and_by "
    "bitted_or_by bitted_xor_by left_shifted_by right_shifted_by get_comparison_is "
    "get_comparison_instanceof get_comparison_in anded_by ored_by"
).split()

UNARY = "notted bitted_not is_true copy".split()
