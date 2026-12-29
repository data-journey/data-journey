"""The three crooked names of episode 1.2, which both of its challenges use as test cases.

The names are the ones on the forum in the scene. The welcome service stores one of them in
`player_name` (line 1) before each run; the lines below are the player's.
"""

from engines.core.fixed_cases import FileCase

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


def clean(name: str) -> str:
    """The name as the scene wants it: no spaces around, all lowercase."""
    return name.strip().lower()


CROOKED_NAME_CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (STORE_LINE.format(name=name),), WELCOME.format(name=clean(name)))
    for case_id, name in CROOKED_NAMES.items()
)
