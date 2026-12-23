"""`RunState`: where the draft stands against the tests (one Enum instead of several booleans)."""

from enum import Enum


class RunState(Enum):
    """The single source for Complete, the mentor card tone and the result animations.

    Derived from `last_result` + `_dirty` (the only stored fields), so saves keep only primitives.
    """

    UNTESTED = "untested"  # no test since the start or since restoring the starter draft
    STALE = "stale"  # the draft changed after the last test
    FAILED = "failed"  # the last test of this exact draft failed
    PASSED = "passed"  # the last test of this exact draft passed


RESULT_ON_SCREEN_STATES: frozenset[RunState] = frozenset({RunState.FAILED, RunState.PASSED})
