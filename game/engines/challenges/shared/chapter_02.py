"""What the Chapter 2 challenges share: the player cards (2.2 and 2.3) and the `player.py` that 2.8 imports."""

Card = tuple[str, int]
CARDS_PER_LINE = 2

PLAYER_FILE = "player"
PLAYER_SOURCE = """class Player:
    def __init__(self, name, days):
        self.name = name.strip()
        self.days = days
    def came_back(self):
        return self.days > 1
"""
SUSPECT_REASON = "no level"
PLAYER_IMPORT = "from player import Player"


def suspect_line(name: str, days: int) -> str:
    """What the finished suspect card prints: the mother's answers and its own reason."""
    return f"{name.strip()}: {days > 1}, {SUSPECT_REASON}"


def player_card_lines(cards: tuple[Card, ...]) -> tuple[str, ...]:
    """The `players` list of a file: cards of (id, points), two per line."""
    items = [f'{{"id": "{player_id}", "points": {points}}},' for player_id, points in cards]
    starts = range(0, len(items), CARDS_PER_LINE)
    return ("players = [", *("    " + " ".join(items[start : start + CARDS_PER_LINE]) for start in starts), "]")
