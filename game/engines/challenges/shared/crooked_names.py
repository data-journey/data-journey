"""The three crooked names of episode 1.2 and how both of its challenges test a file against them.

The names are the ones on the forum in the scene. The welcome service stores one of them in
`player_name` (line 1) before each run; the lines below are the player's.
"""

from engines.core.contracts import STATUS_PENDING
from engines.core.typed_engine import OutputRow, tested_row
from engines.python_runner.runner import run_code

VARIABLE_NAME = "player_name"
WELCOME = "Welcome, {name}!"
STORE_LINE = VARIABLE_NAME + ' = "{name}"'

CASE_LUNA = "luna"
CASE_BREAD_KING = "bread_king"
CASE_BIA = "bia"

CROOKED_NAMES: dict[str, str] = {
    CASE_LUNA: "   LuNaStArR   ",
    CASE_BREAD_KING: "xX_ReI_dO_PaO_Xx",
    CASE_BIA: "      bia       ",
}
FIRST_STORE_LINE = STORE_LINE.format(name=CROOKED_NAMES[CASE_LUNA])


def clean(name: str) -> str:
    """The name as the scene wants it: no spaces around, all lowercase."""
    return name.strip().lower()


def expected_welcomes() -> list[OutputRow]:
    """One pending test per account, with the clean message."""
    return [
        OutputRow(status=STATUS_PENDING, case_id=case_id, expected=WELCOME.format(name=clean(name)))
        for case_id, name in CROOKED_NAMES.items()
    ]


def run_for_each_account(lines_below: list[str]) -> list[OutputRow]:
    """Run the same file once per account, changing only the name stored on line 1."""
    return [
        tested_row(row, run_code("\n".join((STORE_LINE.format(name=CROOKED_NAMES[row.case_id]), *lines_below))))
        for row in expected_welcomes()
    ]
