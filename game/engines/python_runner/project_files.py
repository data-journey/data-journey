"""What the player's code finds around it: the other files of the challenge and the few library parts it may import.

Nothing here touches the disk. A name with an extension (`players.csv`) is a data file, read with `open`;
a name without one (`local_time`) is a Python file, brought with `import`.
"""

import ast
import csv
import io
import json
from collections.abc import Callable, Iterable, Mapping
from datetime import datetime
from types import ModuleType
from typing import Any

from engines.python_runner.errors import CodeStopped, ErrorKind

EXTENSION_DOT = "."


def _read_rows(lines: Iterable[str]) -> Any:
    """`csv.reader` without its options."""
    return csv.reader(lines)


def _load_text(text: str) -> Any:
    """`json.loads` without its options."""
    return json.loads(text)


# Each library shows only what the course uses.
LIBRARY: dict[str, dict[str, Any]] = {
    "csv": {"reader": _read_rows},
    "datetime": {"datetime": datetime},
    "json": {"loads": _load_text},
}


def importable_names(files: Mapping[str, str]) -> tuple[str, ...]:
    """Everything `import` may name: the Python files of the project and the library parts."""
    return (*(name for name in files if EXTENSION_DOT not in name), *LIBRARY)


def python_trees(files: Mapping[str, str]) -> list[ast.AST]:
    """The Python files of the project, parsed."""
    return [ast.parse(source) for name, source in files.items() if EXTENSION_DOT not in name]


def build_library() -> dict[str, ModuleType]:
    """New modules for each run, so nothing a player changes survives to the next one."""
    modules = {name: ModuleType(name) for name in LIBRARY}
    for name, module in modules.items():
        module.__dict__.update(LIBRARY[name])
    return modules


def build_open(files: Mapping[str, str]) -> Callable[[str], io.StringIO]:
    """The `open` of one run: reads the data files of the challenge and refuses any other name."""
    data_files = {name: text for name, text in files.items() if EXTENSION_DOT in name}

    def open_project_file(name: str) -> io.StringIO:
        if name not in data_files:
            raise CodeStopped(ErrorKind.NOT_ALLOWED, "open")
        return io.StringIO(data_files[name])

    return open_project_file
