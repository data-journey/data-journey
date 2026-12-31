"""The ranking list of the two challenges of episode 1.5, as a line of the player's file."""


def ranking_line(names: tuple[str, ...]) -> str:
    """`top_players = ["Mochi", "Rex"]`, with the double quotes the player already knows."""
    quoted = ", ".join(f'"{name}"' for name in names)
    return f"top_players = [{quoted}]"
