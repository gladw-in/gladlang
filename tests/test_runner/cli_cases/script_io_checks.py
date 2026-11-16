"""Command-line checks for the ARGS and READ_STDIN built-ins."""

from ..cli_support import expect_equal, expect_in, run_cli, temporary_directory
from .support import _failed, _ok, _write


def _args_lists_script_arguments():
    with temporary_directory() as directory:
        _write(directory, "args.glad", "PRINTLN ARGS()\nPRINTLN LEN(ARGS())\n")
        result = run_cli(["args.glad", "first", "two words", "\u0bb5"], cwd=directory)
        _ok(result, "script with arguments")
        expect_equal(
            result.stdout,
            '["first", "two words", "\u0bb5"]\n3\n',
            "ARGS lists every argument",
        )


def _args_is_empty_without_arguments():
    with temporary_directory() as directory:
        _write(directory, "none.glad", "PRINTLN ARGS()\n")
        result = run_cli(["none.glad"], cwd=directory)
        _ok(result, "script without arguments")
        expect_equal(result.stdout, "[]\n", "no arguments")

    inline = run_cli(["PRINTLN LEN(ARGS())"])
    _ok(inline, "inline code without arguments")
    expect_equal(inline.stdout, "0\n", "inline code without arguments")


def _args_work_for_inline_code():
    result = run_cli(["PRINTLN ARGS()", "x", "y"])
    _ok(result, "inline code with arguments")
    expect_equal(result.stdout, '["x", "y"]\n', "inline arguments")


def _args_and_input_see_the_same_arguments():
    with temporary_directory() as directory:
        _write(
            directory,
            "both.glad",
            "LET a = INPUT()\nPRINTLN a\nPRINTLN ARGS()\n",
        )
        result = run_cli(["both.glad", "one", "two"], cwd=directory)
        _ok(result, "INPUT and ARGS")
        expect_equal(
            result.stdout,
            'one\n["one", "two"]\n',
            "INPUT consumes arguments without changing ARGS",
        )


def _read_stdin_reads_piped_input():
    with temporary_directory() as directory:
        _write(
            directory,
            "stdin.glad",
            "LET text = READ_STDIN()\nPRINTLN LEN(text)\nPRINT text\n"
            'PRINTLN "[" + READ_STDIN() + "]"\n',
        )
        result = run_cli(["stdin.glad"], stdin=b"line one\nline two\n", cwd=directory)
        _ok(result, "READ_STDIN with piped input")
        expect_equal(
            result.stdout,
            "18\nline one\nline two\n[]\n",
            "all input is returned once",
        )


def _read_stdin_is_empty_at_end_of_input():
    with temporary_directory() as directory:
        _write(directory, "empty.glad", "PRINTLN LEN(READ_STDIN())\n")
        result = run_cli(["empty.glad"], cwd=directory)
        _ok(result, "READ_STDIN without input")
        expect_equal(result.stdout, "0\n", "empty input")


def _read_stdin_rejects_invalid_utf8():
    with temporary_directory() as directory:
        _write(directory, "bad.glad", "PRINTLN READ_STDIN()\n")
        result = run_cli(["bad.glad"], stdin=b"a\xffb", cwd=directory)
        _failed(result, "READ_STDIN with invalid UTF-8")
        expect_in(
            "Runtime Error: READ_STDIN: input is not valid UTF-8",
            result.stderr,
            "the error is reported",
        )


def _read_stdin_reads_the_script_arguments_when_given():
    with temporary_directory() as directory:
        _write(directory, "given.glad", "PRINT READ_STDIN()\n")
        result = run_cli(["given.glad", "a", "b"], stdin=b"ignored\n", cwd=directory)
        _ok(result, "READ_STDIN with arguments")
        expect_equal(result.stdout, "a\nb\n", "arguments replace standard input")


def _flush_keeps_output_in_order():
    with temporary_directory() as directory:
        _write(
            directory,
            "flush.glad",
            'PRINT "a"\nFLUSH()\nEPRINT("b")\nFLUSH()\nPRINT "c"\n',
        )
        result = run_cli(["flush.glad"], cwd=directory)
        expect_equal(result.returncode, 0, f"flush script ({result.describe()})")
        expect_equal(result.stdout, "ac", "stdout")
        expect_equal(result.stderr, "b\n", "stderr")
