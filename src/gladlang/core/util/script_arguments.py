"""Script arguments – the command-line arguments handed to the running script, read by ARGS."""

_script_arguments = ()


def set_script_arguments(arguments):
    global _script_arguments
    _script_arguments = tuple(arguments)


def get_script_arguments():
    return _script_arguments
