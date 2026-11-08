"""Terminal utilities – set the window title and clear the screen across platforms."""

import os
import sys

try:
    import ctypes
except ImportError:
    ctypes = None

CLEAR_SEQUENCE = "\033[H\033[2J\033[3J"
STD_OUTPUT_HANDLE = -11
ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004


def set_terminal_title(title):
    if not sys.stdout.isatty():
        return

    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(title)
        except Exception:
            pass
        return

    try:
        sys.stdout.write(f"\033]0;{title}\007")
    except Exception:
        pass


def _enable_windows_ansi():
    if ctypes is None:
        return False

    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.GetStdHandle.restype = ctypes.c_void_p
        kernel32.GetConsoleMode.argtypes = [
            ctypes.c_void_p,
            ctypes.POINTER(ctypes.c_ulong),
        ]
        kernel32.SetConsoleMode.argtypes = [ctypes.c_void_p, ctypes.c_ulong]

        handle = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
        mode = ctypes.c_ulong()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False

        enabled = mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
        return bool(kernel32.SetConsoleMode(handle, enabled))
    except Exception:
        return False


def clear_terminal():
    if not sys.stdout.isatty() or os.environ.get("TERM") == "dumb":
        return False

    if os.name == "nt" and not _enable_windows_ansi():
        return False

    sys.stdout.write(CLEAR_SEQUENCE)
    sys.stdout.flush()
    return True
