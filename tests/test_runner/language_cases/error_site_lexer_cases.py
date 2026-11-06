"""Lexer error rows for the error-site checks."""

GENERATED = {
    "huge integer literal": lambda: "PRINTLN " + "9" * 51000,
    "oversized interpolation": lambda: "PRINTLN `${" + "1+" * 6000 + "1}`",
    "template nesting": lambda: "PRINTLN " + "`${" * 12 + "1" + "}`" * 12,
    "chained ternary limit": lambda: "PRINTLN " + "1 ? 2 : " * 600 + "3",
}

LEXER_CASES = [
    ("0x without digits", "PRINTLN 0x", "Invalid hex literal"),
    ("0b without digits", "PRINTLN 0b", "Invalid binary literal"),
    ("0o without digits", "PRINTLN 0o", "Invalid octal literal"),
    ("exponent without digits", "PRINTLN 1e", "expected digits after exponent"),
    ("bang without equals", "PRINTLN 1 ! 2", "Expected '=' after '!'"),
    ("short unicode escape", 'PRINTLN "\\u1', "Unterminated \\u escape sequence"),
    ("huge integer literal", "<GENERATED>", "Integer literal too large"),
    (
        "overflowing float literal",
        "PRINTLN 1e999",
        "Floating-point literal is not finite",
    ),
    ("oversized interpolation", "<GENERATED>", "Interpolation expression too large"),
    (
        "template nesting",
        "PRINTLN `${`${`${`${`${`${`${`${`${`${`${`${1}`}`}`}`}`}`}`}`}`}`}`}`",
        "Template string nesting depth exceeds limit",
    ),
]
