"""Code of the function the player names in 1.8, shown by every challenge that uses it."""

# Stands for the chosen name in the tables of each challenge.
NAME_MARK = "<name>"

FUNCTION_BODY: tuple[str, ...] = (
    "    total = 0",
    "    for player in players:",
    '        if int(player["matches"]) > 0:',
    "            total = total + 1",
)
FUNCTION_LINES: tuple[str, ...] = (f"def {NAME_MARK}(players):", *FUNCTION_BODY, "    return total")


def card_lines(list_name: str, cards: tuple[tuple[str, int | str], ...], per_line: int = 1) -> tuple[str, ...]:
    """A list of cards, `per_line` in each line. The matches are text, as they come from the server."""
    items = [f'{{"name": "{name}", "matches": "{matches}"}},' for name, matches in cards]
    lines = (" ".join(items[start : start + per_line]) for start in range(0, len(items), per_line))
    return (f"{list_name} = [", *(f"    {line}" for line in lines), "]")
