# json

Read and write JSON. The two file functions need file access (`GLADLANG_FILE_ACCESS=1`).

## functions

- `json_parse(text)`: Turns JSON text into a value (list, dictionary, number, text, and so on).
- `json_is_valid(text)`: Says TRUE if the text is valid JSON.
- `json_stringify(value)`: Turns a value into short JSON text on one line.
- `json_pretty(value, indent)`: Turns a value into JSON text with indent so it is easy to read.
- `json_stringify_ex(value, indent, sort_keys)`: Turns a value into JSON text. You choose the indent and if keys are sorted.
- `json_bool(x)`: Changes a value to TRUE or FALSE.
- `json_load_file(path)`: Reads a UTF-8 JSON file and parses it. Needs file access.
- `json_save_file(path, value, indent)`: Writes the value to a file as JSON (`indent < 0` means short text). Needs file access.
