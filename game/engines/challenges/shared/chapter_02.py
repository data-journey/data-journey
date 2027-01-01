"""The `player.py` the 2.8 challenges import: what 2.7 built, seen from another file."""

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
