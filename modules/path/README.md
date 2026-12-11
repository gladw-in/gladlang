# path

Helpers for file paths, which use "/" between names. Most functions only work on text, and only `path_exists`, `path_is_file`, `path_is_dir` and `path_size` use the disk.

## functions

- `path_to_posix(p)`: Changes `\` to `/` so the path uses the same style everywhere.
- `path_is_absolute(p)`: Says TRUE if the path starts from the root (it starts with "/").
- `path_split(p)`: Splits a path into the folder part and the last name.
- `path_basename(p)`: Gives the last name in a path (the file name).
- `path_dirname(p)`: Gives the folder part of a path (everything before the last name).
- `path_splitext(p)`: Splits a path into the name part and the extension (like ".txt").
- `path_ext(p)`: Gives the file extension, like ".txt".
- `path_stem(p)`: Gives the file name without the folder and without the extension.
- `path_with_ext(p, ext)`: Gives the path with its extension changed to a new one.
- `path_join(a, b)`: Joins two paths into one.
- `path_join_list(parts)`: Joins a list of path parts into one path.
- `path_normalize(p)`: Cleans a path: removes extra "/", ".", and resolves "..".
- `path_parts(p)`: Splits a path into a list of parts. The root ("/" or "//") comes first, if there is one.
- `path_relative(p, start)`: Gives p as seen from `start`. Both must be absolute, or both must be relative.
- `path_common(paths)`: Gives the longest folder that every path shares. All paths must be absolute, or all must be relative.
- `path_exists(p)`: Says TRUE if the file or folder exists. Uses the disk.
- `path_is_dir(p)`: Says TRUE if the path is a folder. Uses the disk.
- `path_is_file(p)`: Says TRUE if the path is a file. Uses the disk.
- `path_size(p)`: Gives the size of a normal file in bytes. Uses the disk.
