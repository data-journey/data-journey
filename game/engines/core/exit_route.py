"""Where the "leave" button and Esc take the player from a challenge screen."""

from enum import Enum


class ExitRoute(Enum):
    """The screen maps each route to its Ren'Py action."""

    CLOSE_REPLAY = "close_replay"
    LEAVE_TRAINING = "leave_training"
    OPEN_GAME_MENU = "open_game_menu"  # the story challenge cannot be closed, so nothing is lost


def resolve_exit_route(is_replay: bool, is_training: bool) -> ExitRoute:
    """A replay closes, training leaves, and the story opens the game menu (Save stays at hand)."""
    if is_replay:
        return ExitRoute.CLOSE_REPLAY
    return ExitRoute.LEAVE_TRAINING if is_training else ExitRoute.OPEN_GAME_MENU


def needs_exit_confirmation(route: ExitRoute, has_progress: bool) -> bool:
    """Ask first only when leaving really throws work away."""
    return has_progress and route is not ExitRoute.OPEN_GAME_MENU
