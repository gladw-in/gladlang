"""Run GladLang scripts or code strings from the command line."""

import io
import sys

from gladlang.core.util.settings import Settings


def run_script_mode():
    if len(sys.argv) < 2:
        sys.stderr.write("Usage: gladlang <script.glad> [arguments...]\n")
        sys.exit(1)

    first_argument = sys.argv[1]

    if first_argument == "--help" or first_argument == "-h":
        sys.stdout.write(f"{Settings.HELP}\n")
        return

    if first_argument == "--version" or first_argument == "-v":
        sys.stdout.write(f"GladLang v{Settings.VERSION}\n")
        return

    from gladlang.core.util.runner import run
    from gladlang.core.util.script_arguments import set_script_arguments

    from .script_source import resolve_script_source

    source_argument = first_argument
    script_arguments = sys.argv[2:]
    set_script_arguments(script_arguments)

    try:
        original_stdin = sys.stdin
        try:
            if script_arguments:
                sys.stdin = io.StringIO("\n".join(script_arguments) + "\n")

            source_code, source_name = resolve_script_source(source_argument)

            _, error = run(
                source_name, source_code, instruction_limit=Settings.MAX_INSTRUCTIONS
            )

            if error:
                sys.stderr.write(f"{error.as_string()}\n")
                sys.exit(1)

        finally:
            sys.stdin = original_stdin

    except MemoryError:
        sys.stderr.write("System Error: Memory Limit Exceeded\n")
        sys.exit(1)
    except FileNotFoundError:
        sys.stderr.write(f"File not found: '{source_argument}'\n")
        sys.exit(1)
    except Exception as exception:
        sys.stderr.write(f"An unexpected error occurred: {exception}\n")
        sys.exit(1)
