"""Build configuration that installs the top-level modules folder as shared data, outside the package."""

import os

from setuptools import setup

MODULES_DIRNAME = "modules"
MODULE_EXTENSION = ".glad"
INSTALL_PARTS = ("share", "gladlang", "modules")


def collect_module_files():
    source_root = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), MODULES_DIRNAME
    )
    if not os.path.isdir(source_root):
        raise FileNotFoundError(
            f"The '{MODULES_DIRNAME}' folder is missing from the project root: "
            f"{source_root}"
        )

    data_files = []
    for directory, subdirectories, file_names in os.walk(source_root):
        subdirectories.sort()
        paths = [
            os.path.relpath(os.path.join(directory, file_name))
            for file_name in sorted(file_names)
            if file_name.lower().endswith(MODULE_EXTENSION)
            and not os.path.islink(os.path.join(directory, file_name))
        ]

        if not paths:
            continue

        relative = os.path.relpath(directory, source_root)
        parts = list(INSTALL_PARTS) + (
            [] if relative == "." else relative.split(os.sep)
        )
        data_files.append(("/".join(parts), paths))

    if not data_files:
        raise FileNotFoundError(
            f"No '{MODULE_EXTENSION}' files were found in '{source_root}'"
        )

    return data_files


setup(data_files=collect_module_files())
