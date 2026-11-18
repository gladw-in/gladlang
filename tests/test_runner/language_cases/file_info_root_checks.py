"""Checks that the file-info built-ins stay inside the root and refuse symlinks."""

import os

from ..cli_support import expect_equal, make_symlink, temporary_directory
from .file_native_checks import _expect_error

PATH_NATIVES = (
    "FILE_EXISTS",
    "IS_DIR",
    "FILE_SIZE",
    "MKDIR",
    "READ_BYTES",
)


def _file_info_natives_are_confined_to_the_root():
    with temporary_directory() as directory:
        root = directory / "root"
        root.mkdir()
        (directory / "outside.txt").write_text("secret", encoding="utf-8")
        (root / "inside.txt").write_text("fine", encoding="utf-8")
        absolute = (directory / "outside.txt").as_posix()
        for name in PATH_NATIVES:
            for path, fragment in (
                ("../outside.txt", "escapes the module root"),
                ("a/../../outside.txt", "escapes the module root"),
                (absolute, "absolute"),
                ("", "non-empty string"),
            ):
                _expect_error(
                    root,
                    f"{name}({path!r})".replace("'", '"'),
                    fragment,
                    f"{name} {path!r}",
                )

        for statement, fragment in (
            ('WRITE_BYTES("../new.bin", [1])', "escapes the module root"),
            ('RENAME("inside.txt", "../moved.txt")', "escapes the module root"),
            ('RENAME("../outside.txt", "stolen.txt")', "escapes the module root"),
            (f'RENAME("inside.txt", "{absolute}")', "absolute"),
            ('MKDIR("../newdir")', "escapes the module root"),
            ('MKDIR(".")', "must name an entry inside the module root"),
            ('RENAME(".", "x")', "must name an entry inside the module root"),
            ('FILE_SIZE(".")', "must name an entry inside the module root"),
            ('READ_BYTES(".")', "must name an entry inside the module root"),
        ):
            _expect_error(root, statement, fragment, statement)

        expect_equal(
            sorted(os.listdir(directory)), ["outside.txt", "root"], "nothing escaped"
        )
        expect_equal(os.listdir(root), ["inside.txt"], "nothing created inside either")
        expect_equal(
            (directory / "outside.txt").read_text(encoding="utf-8"),
            "secret",
            "untouched",
        )


def _file_info_natives_refuse_symlinks():
    with temporary_directory() as directory:
        root = directory / "root"
        root.mkdir()
        outside = directory / "outside.txt"
        outside.write_text("secret", encoding="utf-8")
        (root / "inside.txt").write_text("fine", encoding="utf-8")
        (root / "real_dir").mkdir()
        make_symlink(root / "out_link", outside)
        make_symlink(root / "in_link", root / "inside.txt")
        make_symlink(root / "dir_link", root / "real_dir")
        for link, fragment in (
            ("out_link", "escapes the module root"),
            ("in_link", "symbolic link"),
            ("dir_link", "symbolic link"),
            ("dir_link/inside.txt", "symbolic link"),
        ):
            for statement in (
                f'FILE_EXISTS("{link}")',
                f'IS_DIR("{link}")',
                f'FILE_SIZE("{link}")',
                f'READ_BYTES("{link}")',
                f'WRITE_BYTES("{link}", [1])',
                f'MKDIR("{link}")',
                f'RENAME("{link}", "moved")',
                f'RENAME("inside.txt", "{link}")',
            ):
                _expect_error(root, statement, fragment, statement)

        expect_equal(outside.read_text(encoding="utf-8"), "secret", "target untouched")
        expect_equal(
            (root / "inside.txt").read_text(encoding="utf-8"),
            "fine",
            "inside untouched",
        )
        expect_equal(
            sorted(os.listdir(root)),
            ["dir_link", "in_link", "inside.txt", "out_link", "real_dir"],
            "nothing was moved or created",
        )
