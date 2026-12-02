"""The interactive GladLang shell loop."""

import sys
import threading
from importlib import import_module

from gladlang.core.util.settings import Settings
from gladlang.core.util.repl_helpers import is_complete

from .welcome import print_repl_welcome
from ..repl_tokenize import tokenize_repl_line

_PRELOAD_MODULES = (
    "gladlang.core.util.global_scope",
    "gladlang.core.util.runner",
    "gladlang.cli.main.repl.setup_context",
    "gladlang.cli.main.repl.evaluate",
    "gladlang.cli.main.repl_dropfile",
)


def _preload_interpreter():
    try:
        for module_name in _PRELOAD_MODULES:
            import_module(module_name)
    except Exception:
        pass


def run_repl():
    print_repl_welcome()

    preload = threading.Thread(target=_preload_interpreter, daemon=True)
    preload.start()

    repl_context = None

    buffer = ""

    while True:
        try:
            prompt = (
                Settings.REPL_PROMPT
                if not buffer
                else Settings.REPL_CONTINUATION_PROMPT
            )
            sys.stdout.write(prompt)
            sys.stdout.flush()

            input_line = sys.stdin.readline()
            if not input_line:
                raise EOFError

            input_line = input_line.rstrip("\n")

            if not buffer and input_line.strip().lower() in ("exit", "quit"):
                break

            (
                first_token,
                positional_arguments,
                auto_confirm,
                auto_deny,
            ) = tokenize_repl_line(input_line.strip())

            if repl_context is None:
                preload.join()

                from .setup_context import make_repl_context

                repl_context = make_repl_context()

            from ..repl_dropfile import try_handle_dropped_file
            from .evaluate import evaluate_complete_buffer

            if try_handle_dropped_file(
                first_token,
                positional_arguments,
                auto_confirm,
                auto_deny,
                buffer,
                repl_context,
            ):
                continue

            buffer += input_line + "\n"

            if len(buffer) > Settings.MAX_REPL_BUFFER:
                sys.stdout.write(
                    "Error: Input buffer limit exceeded. Clearing buffer.\n"
                )
                buffer = ""
                continue

            if is_complete(buffer):
                if buffer.strip() == "":
                    buffer = ""
                    continue

                evaluate_complete_buffer(buffer, repl_context)

                buffer = ""

        except KeyboardInterrupt:
            sys.stdout.write("\nKeyboardInterrupt\n")
            buffer = ""
            continue
        except MemoryError:
            sys.stdout.write("System Error: Memory Limit Exceeded\n")
            buffer = ""
        except EOFError:
            sys.stdout.write("\nExiting.\n")
            break
        except Exception as exception:
            sys.stdout.write(f"Shell Error: {exception}\n")
            buffer = ""
