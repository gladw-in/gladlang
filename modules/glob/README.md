# glob

Wildcard matching with patterns like `*.txt`. Only `glob_files` uses the disk (it needs file access), and all other functions only match text.

## functions

- `glob_match(pattern, text)`: Says TRUE if the text matches the pattern.
- `glob_test(pattern, text, path, ignore_case, braces)`: Says TRUE if the text matches the pattern. You can choose path mode, ignore case, and braces.
- `glob_filter(pattern, names, path, ignore_case, braces)`: Gives only the names that match the pattern.
- `glob_expand_braces(pattern)`: Turns a pattern with {a,b} into a list of patterns without braces.
- `glob_has_magic(pattern)`: Says TRUE if the pattern has special characters like `*`, `?` or `[`.
- `glob_escape(text)`: Puts a backslash before special characters so they match themselves.
- `glob_files(pattern, root)`: Finds files and folders under `root` whose path matches the pattern. Gives a sorted list of paths. Needs file access.
