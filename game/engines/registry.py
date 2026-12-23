"""Central default ChallengeRegistry for Data Journey.

Add each future arc's engine here (1 line per arc) so screens resolve challenges
purely by `challenge_id`. Each challenge `mode` opens exactly one Notebook screen.
"""

from engines.backpack_filter_engine import BackpackFilterEngine
from engines.base import ChallengeRegistry
from engines.contracts import MODE_CODE_FIX, MODE_LOGIC_BLOCKS, MODE_LOOP_BLOCKS
from engines.fix_functions_engine import FixFunctionsEngine
from engines.loop_sum_engine import LoopSumEngine

SCREEN_LOGIC_BLOCKS = "laptop_challenge"
SCREEN_LOOP_BLOCKS = "laptop_loop_challenge"
SCREEN_CODE_FIX = "laptop_debug_challenge"

CHALLENGE_SCREEN_BY_MODE: dict[str, str] = {
    MODE_LOGIC_BLOCKS: SCREEN_LOGIC_BLOCKS,
    MODE_LOOP_BLOCKS: SCREEN_LOOP_BLOCKS,
    MODE_CODE_FIX: SCREEN_CODE_FIX,
}
CHALLENGE_SCREENS: tuple[str, ...] = tuple(CHALLENGE_SCREEN_BY_MODE.values())


def build_default_registry() -> ChallengeRegistry:
    registry = ChallengeRegistry()
    registry.register(BackpackFilterEngine())
    registry.register(LoopSumEngine())
    registry.register(FixFunctionsEngine())
    return registry


DEFAULT_REGISTRY = build_default_registry()


def screen_for_challenge(challenge_id: str, registry: ChallengeRegistry = DEFAULT_REGISTRY) -> str:
    """Name of the Ren'Py screen that runs `challenge_id` (falls back to the logic-blocks screen)."""
    if not registry.has(challenge_id):
        return SCREEN_LOGIC_BLOCKS
    return CHALLENGE_SCREEN_BY_MODE.get(registry.get(challenge_id).definition.mode, SCREEN_LOGIC_BLOCKS)
