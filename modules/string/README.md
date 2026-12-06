# string

Helpers for text: change case, test, trim, split, join, search, replace and pad.

## functions

- `string_upper(s)`: Changes all letters to capital letters.
- `string_lower(s)`: Changes all letters to small letters.
- `string_capitalize(s)`: Makes the first letter capital and the rest small.
- `string_title(s)`: Makes every letter that does not follow another letter a capital letter, and all other letters small. So "it's" gives "It'S".
- `string_swapcase(s)`: Changes capital letters to small and small letters to capital.
- `string_is_alpha(s)`: Says TRUE if the text is not empty and has only letters.
- `string_is_digit(s)`: Says TRUE if the text is not empty and has only digits.
- `string_is_alnum(s)`: Says TRUE if the text is not empty and has only letters and digits.
- `string_is_space(s)`: Says TRUE if the text is not empty and has only whitespace characters (spaces, tabs, line breaks and similar).
- `string_is_upper(s)`: Says TRUE if the text has at least one letter with a case and no small letters.
- `string_is_lower(s)`: Says TRUE if the text has at least one letter with a case and no capital letters.
- `string_is_ascii(s)`: Says TRUE if all characters are normal English characters (code 0 to 127).
- `string_find_from(s, sub, start)`: Gives the place of the first match at or after `start`, or -1.
- `string_find(s, sub)`: Gives the first place of sub in s, or -1 if not found.
- `string_rfind(s, sub)`: Gives the last place of sub in s, or -1 if not found.
- `string_contains(s, sub)`: Says TRUE if s has sub inside it.
- `string_starts_with(s, prefix)`: Says TRUE if s starts with the prefix.
- `string_ends_with(s, suffix)`: Says TRUE if s ends with the suffix.
- `string_count(s, sub)`: Counts the matches of sub that do not overlap.
- `string_lstrip(s)`: Removes whitespace (spaces, tabs, line breaks) from the left side.
- `string_rstrip(s)`: Removes whitespace (spaces, tabs, line breaks) from the right side.
- `string_strip(s)`: Removes whitespace (spaces, tabs, line breaks) from both sides.
- `string_lstrip_chars(s, chars)`: Removes the listed characters from the left side.
- `string_rstrip_chars(s, chars)`: Removes the listed characters from the right side.
- `string_strip_chars(s, chars)`: Removes the listed characters from both sides.
- `string_remove_prefix(s, prefix)`: Removes the prefix if the text starts with it.
- `string_remove_suffix(s, suffix)`: Removes the suffix if the text ends with it.
- `string_split_max(s, sep, maxsplit)`: Splits the text at the separator, at most maxsplit times.
- `string_split(s, sep)`: Splits the text at every separator and gives a list.
- `string_rsplit_max(s, sep, maxsplit)`: Splits the text at the separator from the right side, at most maxsplit times.
- `string_split_ws(s)`: Splits the text into words at runs of whitespace (spaces, tabs, line breaks). No empty texts.
- `string_lines(s)`: Splits the text into lines without their line breaks. A break at the very end does not add an empty line.
- `string_join(sep, items)`: Joins the items of a list into one text with sep between them.
- `string_partition(s, sep)`: Splits the text at the first separator into [before, separator, after].
- `string_rpartition(s, sep)`: Splits the text at the last separator into [before, separator, after].
- `string_replace_max(s, old, new, count)`: Replaces the first `count` matches (`count < 0` means all of them).
- `string_replace(s, old, new)`: Replaces every old with new.
- `string_pad_left(s, width, fill)`: Adds `fill` characters on the left until the text is `width` long.
- `string_pad_right(s, width, fill)`: Adds `fill` characters on the right until the text is `width` long.
- `string_center(s, width, fill)`: Adds fill characters on both sides to put the text in the middle.
- `string_zfill(s, width)`: Adds zeros on the left until the text is `width` long. A + or - sign at the start stays first.
- `string_reverse(s)`: Gives the text in the opposite order.
