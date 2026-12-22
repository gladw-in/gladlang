"""Expected output fragments, part 4."""

OUTPUT_SUBSTRINGS_4 = {
    "test_global_modules.glad": [
        "math.math_gcd(12, 18) = 6",
        "regex: a#b#c#",
        "PASS: missing module -> Module not found: 'no_such_global_module.glad'",
    ],
    "test_module_import_errors.glad": [
        "PASS: empty path -> Import path must be a non-empty string",
        "PASS: importing twice -> Variable 'PI' is already defined",
        "PASS: nothing from the failed import is defined",
    ],
    "test_module_values.glad": [
        "PASS: constant member",
        "PASS: module is an Object",
        "PASS: text form",
        "PASS: LEN of a module -> LEN is not supported for type 'Module'",
    ],
    "test_delay_errors.glad": [
        "PASS: no argument -> DELAY expects one argument (seconds)",
        "PASS: negative delay -> DELAY argument must not be negative",
        "PASS: a delay of zero returns immediately",
    ],
    "test_switch_forms.glad": [
        "PASS: an empty switch does nothing",
        "PASS: cases-only switch runs a matching case",
        "PASS: string cases",
    ],
    "test_collection_mutation.glad": [
        "PASS: INSERT past the end -> List index 2 out of bounds",
        "PASS: POP empty list -> Cannot pop from an empty list",
        "PASS: DELETE missing key -> Key 'b' not found",
        "PASS: a list below the limit accepts INSERT again",
    ],
    "test_clear_screen.glad": [
        "null",
        "PASS: CLEAR with an argument -> Incorrect argument count for 'CLEAR'. Expected 0, got 1",
    ],
    "test_char_codes.glad": [
        "mismatches: 0",
        "HELLO, WORLD 42!",
        "PASS: UNICODE two characters -> UNICODE expects a String of exactly one character, got 2",
    ],
    "test_reflection.glad": [
        "PASS: GETATTR private field -> Cannot access private member 'secret'",
        "PASS: SETATTR final field -> Cannot reassign constant 'id'",
        "PASS: SETATTR enum case -> Cannot reassign enum case 'RED'",
    ],
    "test_builtin_extras.glad": [
        "Glad is 7 years and 99.5% done",
        "two:12",
        "Counter!",
        "PASS: EVAL declarations stay inside -> ",
        "PASS: EVAL recursion is limited -> ",
        "smallest:  1",
        "largest:  9",
        "PASS: INFINITY / INFINITY -> ",
        "PASS: INFINITY is a constant -> ",
        "PASS: ARGS with an argument -> ",
    ],
}
