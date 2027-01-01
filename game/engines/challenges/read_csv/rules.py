"""Vocabulary of the read-csv challenge: a comma inside a name, blocks, files and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error

LINE_ROWS = "line_rows"
PREFIX = "    rows = "
DATA_FILE = "players.csv"
LINES_ABOVE: tuple[str, ...] = (f'with open("{DATA_FILE}") as file:',)
CLOSING_LINES: tuple[str, ...] = ("    for row in rows:", '        print(f"{row[0]}: {row[1]}")')

CASE_KING = "king"
CASE_ZECA = "zeca"
CASE_BAKERY = "bakery"


def _case(case_id: str, written: str, name: str, country: str) -> FileCase:
    """`written` is the name as the file brings it: in quotes when it has a comma inside."""
    row = f"{written},{country},7"
    return FileCase(
        case_id, (f"# {DATA_FILE}: {row}", "import csv"), f"{name}: {country}", files=((DATA_FILE, f"{row}\n"),)
    )


CASES: tuple[FileCase, ...] = (
    _case(CASE_KING, '"Rei, o Breve"', "Rei, o Breve", "Portugal"),
    _case(CASE_ZECA, "ZecaPudim", "ZecaPudim", "Brazil"),
    _case(CASE_BAKERY, '"Bolo, Café e Cia"', "Bolo, Café e Cia", "Japan"),
)
CUT_KING = '"Rei:  o Breve"'
LETTERS_OF_THE_KING = '": R'

BLOCK_FILE_NAME = "file_name"
BLOCK_NO_CSV = "no_csv"
BLOCK_FILE = "file"
BLOCK_NO_FILE = "no_file"
BLOCK_READER = "reader"
BLOCK_SPLIT = "split"

BLOCK_CODE: dict[str, str] = {
    BLOCK_FILE_NAME: f'csv.reader("{DATA_FILE}")',
    BLOCK_NO_CSV: "reader(file)",
    BLOCK_FILE: "file",
    BLOCK_NO_FILE: "csv.reader()",
    BLOCK_READER: "csv.reader(file)",
    BLOCK_SPLIT: '[line.split(",") for line in file]',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_ROWS, PREFIX, "", BLOCK_CODE[BLOCK_SPLIT], BLOCK_SPLIT, tuple(BLOCK_CODE), lines_above=LINES_ABOVE),
)

ERR_BLANK = "BLANK"
ERR_CUT = "CUT"
ERR_READ_THE_NAME = "READ_THE_NAME"
ERR_NO_CSV = "NO_CSV"
ERR_PYTHON = "PYTHON"
ERR_LETTERS = "LETTERS"
ERR_OTHER_ROWS = "OTHER_ROWS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_CUT: (MENTOR_YARA, EXPR_SHOCK),
    ERR_READ_THE_NAME: (MENTOR_YARA, EXPR_SMUG),
    ERR_NO_CSV: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_LETTERS: (MENTOR_YARA, EXPR_SMUG),
    ERR_OTHER_ROWS: (MENTOR_YARA, EXPR_SHOCK),
}

_READS_A_NAME = re.compile(r"\breader\(\s*[\"']")
_READER_ALONE = re.compile(r"(?<!\.)\breader\b")


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What cut the king in half, or None when each player keeps the whole name and the country."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = next(row.actual for row in rows if row.case_id == CASE_KING)
    checks = (
        (not code_only(piece).strip(), ERR_BLANK),
        (_READS_A_NAME.search(piece) is not None, ERR_READ_THE_NAME),
        (_READER_ALONE.search(piece) is not None, ERR_NO_CSV),
        (python_error(rows) is not None, ERR_PYTHON),
        (printed == CUT_KING, ERR_CUT),
        (printed == LETTERS_OF_THE_KING, ERR_LETTERS),
    )
    return first_match(checks, ERR_OTHER_ROWS)
