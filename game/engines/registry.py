"""Central default ChallengeRegistry for Data Journey.

Add each future arc's engine here (1 line per arc) so screens resolve challenges
purely by `challenge_id`.
"""

from engines.backpack_filter_engine import BackpackFilterEngine
from engines.base import ChallengeRegistry


def build_default_registry() -> ChallengeRegistry:
    registry = ChallengeRegistry()
    registry.register(BackpackFilterEngine())
    return registry


DEFAULT_REGISTRY = build_default_registry()
