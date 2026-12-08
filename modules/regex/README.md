# regex

Regular expressions: find, match, replace and split text with patterns. In a pattern text, write every backslash twice, so `"\\d+"` means `\d+`.

## functions

- `re_compile(pattern)`: Compiles a pattern into a regex you can use again and again.
- `re_compile_flags(pattern, flags)`: Compiles a pattern with flags. `flags` is text like "im": i (ignore case), m (multiline), s (dot matches newline), x (verbose).
- `re_group(found, key)`: Gives the text of a group in a match. `key` is 0 (the whole match), 1, 2 ... or a group name. Gives NULL if the group did not match.
- `re_match(rx, text)`: Matches the regex at the start of the text. Gives a match or NULL.
- `re_fullmatch(rx, text)`: Matches the regex against the whole text. Gives a match or NULL.
- `re_search(rx, text)`: Finds the first match anywhere in the text. Gives a match or NULL.
- `re_find_all(rx, text)`: Gives a list of all matches in the text.
- `re_replace(rx, text, repl)`: Replaces every match in the text with the replacement text.
- `re_split(rx, text)`: Splits the text at every match (empty matches too) and gives a list.
