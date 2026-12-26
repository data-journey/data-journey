"""Central default ChallengeRegistry for Data Journey.

Add each future arc's engine here (1 line per arc) so screens resolve challenges
purely by `challenge_id`. Each challenge `mode` opens exactly one Notebook screen.
"""

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.fix_functions.engine import FixFunctionsEngine
from engines.challenges.fix_functions.session import FixFunctionsSession
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.session import LoopSumSession
from engines.challenges.training_extras.event_filter import (
    CHALLENGE_ID_EXTRA_EVENT_FILTER,
    build_extra_event_filter_engine,
)
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK, build_extra_sr_stock_engine
from engines.core.base import ChallengeRegistry
from engines.core.contracts import MODE_CODE_FIX, MODE_LOGIC_BLOCKS, MODE_LOOP_BLOCKS
from engines.core.session_base import ChallengeSessionBase
from engines.progression.services.mastery import DEFAULT_MASTERY
from engines.progression.services.training import TrainingService

SCREEN_LOGIC_BLOCKS = "laptop_challenge"
SCREEN_LOOP_BLOCKS = "laptop_loop_challenge"
SCREEN_CODE_FIX = "laptop_debug_challenge"

CHALLENGE_SCREEN_BY_MODE: dict[str, str] = {
    MODE_LOGIC_BLOCKS: SCREEN_LOGIC_BLOCKS,
    MODE_LOOP_BLOCKS: SCREEN_LOOP_BLOCKS,
    MODE_CODE_FIX: SCREEN_CODE_FIX,
}
SESSION_BY_MODE: dict[str, type[ChallengeSessionBase]] = {
    MODE_LOGIC_BLOCKS: BackpackFilterSession,
    MODE_LOOP_BLOCKS: LoopSumSession,
    MODE_CODE_FIX: FixFunctionsSession,
}
CHALLENGE_SCREENS: tuple[str, ...] = tuple(CHALLENGE_SCREEN_BY_MODE.values())


def build_default_registry() -> ChallengeRegistry:
    registry = ChallengeRegistry()
    registry.register(BackpackFilterEngine())
    registry.register(LoopSumEngine())
    registry.register(FixFunctionsEngine())
    registry.register(build_extra_event_filter_engine())
    registry.register(build_extra_sr_stock_engine())
    return registry


DEFAULT_REGISTRY = build_default_registry()

# Challenges listed in the main-menu training mode ("Desafios"), in display order.
TRAINING_CHALLENGE_IDS: tuple[str, ...] = (
    CHALLENGE_ID_CH00,
    CHALLENGE_ID_LOOP_SUM,
    CHALLENGE_ID_FIX_FUNCTIONS,
    CHALLENGE_ID_EXTRA_EVENT_FILTER,
    CHALLENGE_ID_EXTRA_SR_STOCK,
)
DEFAULT_TRAINING = TrainingService(DEFAULT_REGISTRY, DEFAULT_MASTERY, TRAINING_CHALLENGE_IDS)


def screen_for_challenge(challenge_id: str, registry: ChallengeRegistry = DEFAULT_REGISTRY) -> str:
    """Name of the Ren'Py screen that runs `challenge_id` (falls back to the logic-blocks screen)."""
    if not registry.has(challenge_id):
        return SCREEN_LOGIC_BLOCKS
    return CHALLENGE_SCREEN_BY_MODE.get(registry.get(challenge_id).definition.mode, SCREEN_LOGIC_BLOCKS)


def create_challenge_session(
    challenge_id: str, is_replay: bool = False, registry: ChallengeRegistry = DEFAULT_REGISTRY
) -> ChallengeSessionBase:
    """Fresh Session (starter draft, no hints) of the class that the challenge's screen expects."""
    engine = registry.get(challenge_id)
    return SESSION_BY_MODE[engine.definition.mode](engine, is_replay=is_replay)


def resume_or_create_session(
    active_session: ChallengeSessionBase | None, challenge_id: str, is_replay: bool = False
) -> ChallengeSessionBase:
    """The story session kept in the save, if it is of this challenge; otherwise a fresh one.

    Ren'Py restarts the `call screen` statement after a load, so a Session created by the screen would
    lose the draft and zero the hints already seen. Replays never resume.
    """
    if is_replay or active_session is None or active_session.engine.definition.challenge_id != challenge_id:
        return create_challenge_session(challenge_id, is_replay)
    return active_session
