"""The name on the visitor badge: default, size limit and cleanup of what the player typed."""

DEFAULT_PLAYER_NAME = "Ren"
MAX_PLAYER_NAME_LENGTH = 16


def sanitize_player_name(raw_name: str | None, fallback: str = DEFAULT_PLAYER_NAME) -> str:
    """Trim outer spaces and cut at the limit; an empty name becomes `fallback`."""
    cleaned = (raw_name or "").strip()
    return cleaned[:MAX_PLAYER_NAME_LENGTH].rstrip() or fallback
