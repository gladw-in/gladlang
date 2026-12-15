# csv

Read and write CSV text and CSV files. The four file functions need file access (`GLADLANG_FILE_ACCESS=1`).

## functions

- `csv_parse_delim(text, delim)`: Turns CSV text into a list of rows, using the separator you choose.
- `csv_parse(text)`: Turns CSV text into a list of rows (separator is a comma).
- `csv_parse_dicts(text)`: Turns CSV text into a list of dictionaries. The first row gives the key names.
- `csv_stringify_ex(rows, delim, newline)`: Turns rows into CSV text. You choose the separator and the line ending.
- `csv_stringify(rows)`: Turns rows into CSV text (comma separator).
- `csv_stringify_dicts(dicts, fieldnames)`: Turns a list of dictionaries into CSV text with a header row.
- `csv_load_file(path)`: Reads a CSV file and gives a list of rows. Needs file access.
- `csv_load_dicts_file(path)`: Reads a CSV file and gives a list of dictionaries. Needs file access.
- `csv_save_file(path, rows)`: Writes rows to a CSV file. Needs file access.
- `csv_save_dicts_file(path, dicts, fieldnames)`: Writes a list of dictionaries to a CSV file with a header row. Needs file access.
