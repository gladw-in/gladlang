"""Central configuration for GladLang – all system limits and constants."""

import os
import sys

from gladlang.version import __version__


class Settings:
    THREADING_ENABLED = True

    MAX_NESTING = 200
    MAX_TOKENS = 200_000
    MAX_TERNARY_CHAIN = 500

    MAX_TRACEBACK_FRAMES = 20

    MAX_ERROR_NAME_DISPLAY = 64
    MAX_ERROR_DETAIL_LENGTH = 256
    MAX_TOKEN_DISPLAY = 32
    MAX_NAMES_SHOWN = 8
    MAX_SCOPE_LOOKUP_STEPS = 1000

    MAX_DISPLAY_WIDTH = 120
    CONTEXT_BEFORE = 40
    MAX_LOOKBACK_LINES = 20

    MAX_SOURCES = 256
    MAX_TOTAL_CHARACTERS = 16_000_000
    MAX_SINGLE_CHARACTERS = 4_000_000

    MAX_TEMPLATE_DEPTH = 10
    MAX_INTERPOLATION_SIZE = 10000

    MAX_LIST_SIZE = 1_000_000
    MAX_DICT_SIZE = 1_000_000
    MAX_STRING_SIZE = 10_000_000
    MAX_INT_BITS = 100_000

    MAX_TOTAL_RECURSION = 10000
    PYTHON_RECURSION_LIMIT = 20_000

    MAX_INSTRUCTIONS = int(sys.maxsize)

    MAX_MEMORY_MB = 512
    MAX_SOURCE_BYTES = 1_000_000
    MAX_REPL_BUFFER = 100_000

    MAX_INT_STR_DIGITS = 50_000
    INT_TO_STR_CHUNK_DIGITS = 2000
    MAX_CONTEXT_DEPTH = 2000
    MAX_INHERITANCE_DEPTH = 500

    MAX_EXPONENT = 1000
    MAX_BASE_BITS_FOR_EXPONENT = 1000

    RANDOM_INT_BITS = 32
    RANDOM_FLOAT_DIGITS = 16

    MAX_DELAY_SECONDS = 60
    MAX_PRINTF_PRECISION = 100
    MAX_STRFTIME_FORMAT_LENGTH = 1_000
    MAX_EVAL_DEPTH = 100
    MAX_EXIT_CODE = 255

    MAX_FILE_BYTES = 10_000_000
    NEW_FILE_MODE = 0o666

    FILE_ACCESS_ENABLED = os.environ.get("GLADLANG_FILE_ACCESS", "0") == "1"
    ENV_ACCESS_ENABLED = os.environ.get("GLADLANG_ENV_ACCESS", "0") == "1"

    BITWISE_MASK = 0xFFFFFFFF
    BITWISE_SIGN_BIT = 0x80000000
    BITWISE_COMPLEMENT = 0x100000000
    BITWISE_MAX_SHIFT = 32

    GLOBAL_MODULES_DIRNAME = "modules"
    GLOBAL_MODULES_ENV = "GLADLANG_MODULES"
    GLOBAL_MODULES_DATA_PARTS = ("share", "gladlang", "modules")
    GLOBAL_MODULE_KEY_PREFIX = "@modules/"

    MAX_IMPORT_DEPTH = 100
    MAX_MODULE_CACHE = 1000
    MAX_MODULE_WAIT_SECONDS = 30

    VERSION = str(__version__)

    TITLE = "GladLang"

    REPL_PROMPT = "GladLang > "
    REPL_CONTINUATION_PROMPT = "...        > "

    SOURCE_EXTENSION = ".glad"
    INDEX_FILENAME = "index.glad"
    SOURCE_ENCODING = "utf-8"

    HELP = """
Usage: gladlang [command] [filename/code] [args...]

Commands:
  <no arguments>           Start the interactive GladLang shell.
  [filename.glad]          Execute a GladLang script file.
  ["code string"]          Execute inline GladLang code directly.
  [filename.glad] [args]   Execute script and pass args to INPUT() and ARGS().
  ["code string"] [args]   Execute inline code and pass args to INPUT() and ARGS().
  -h, --help               Show this help message and exit.
  -v, --version            Show the interpreter version and exit.
"""
