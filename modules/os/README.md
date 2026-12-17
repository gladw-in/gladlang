# os

Helpers for the program, environment variables and files. A function that needs access says so on its line: `GLADLANG_ENV_ACCESS=1` is for environment access and `GLADLANG_FILE_ACCESS=1` is for file access.

## functions

- `os_args()`: Gives the list of command-line arguments.
- `os_exit(code)`: Ends the program with the given exit code.
- `os_env(name, default)`: Gives the value of an environment variable, or the default if it is not set. Needs environment access.
- `os_has_env(name)`: Says TRUE if the environment variable exists, FALSE if not. Needs environment access.
- `os_home()`: Gives the home folder, or NULL if it is not known. Needs environment access.
- `os_temp_dir()`: Gives the folder for temporary files. Needs environment access.
- `os_is_windows()`: Says TRUE if the computer is running Windows. Needs environment access.
- `os_exists(path)`: Says TRUE if the file or folder exists. Needs file access.
- `os_is_dir(path)`: Says TRUE if the path is a folder. Needs file access.
- `os_is_file(path)`: Says TRUE if the path is a file. Needs file access.
- `os_size(path)`: Gives the size of a file in bytes. Needs file access.
- `os_listdir(path)`: Gives the names inside a folder, in sorted order. Needs file access.
- `os_mkdir(path)`: Makes one new folder. The parent folder must already exist. Needs file access.
- `os_makedirs(path)`: Makes a folder and all missing parent folders. It is fine if the folder already exists. Needs file access.
- `os_walk(root)`: Goes through a folder and all folders inside it, top to bottom. Gives [[dirpath, dirnames, filenames], ...]. Needs file access.
- `os_list_files(root)`: Gives every file below the root folder as a list of paths. Needs file access.
- `os_total_size(root)`: Adds up the size in bytes of all files below the root folder. Needs file access.
- `os_read_text(path)`: Reads a whole file as text. Needs file access.
- `os_write_text(path, text)`: Writes text to a file. Old content is replaced. Needs file access.
- `os_append_text(path, text)`: Adds text to the end of a file. Needs file access.
- `os_read_lines(path)`: Reads a file and gives its lines without the line breaks. Needs file access.
- `os_write_lines(path, lines)`: Writes a list of lines to a file. Each line ends with a new line. Needs file access.
- `os_read_bytes(path)`: Reads a whole file as bytes. Needs file access.
- `os_write_bytes(path, data)`: Writes bytes to a file. Needs file access.
- `os_touch(path)`: Makes an empty file if it does not exist yet. Needs file access.
- `os_remove(path)`: Deletes a file. Needs file access.
- `os_remove_if_exists(path)`: Deletes a file if it is there. Gives TRUE if it deleted something. Needs file access.
- `os_rename(source, destination)`: Renames or moves a file or folder. Needs file access.
- `os_copy_file(source, destination)`: Copies a file by reading all its bytes and writing them. Needs file access.
