"""`LoopVariant`: the content one accumulator-loop challenge plugs into the shared engine."""

from dataclasses import dataclass
from functools import cached_property
from typing import Any

from engines.core.contracts import (
    ChallengeDefinition,
)
from engines.core.mentors import EXPR_BLUSH, EXPR_HAPPY, MENTOR_YARA


@dataclass(frozen=True)
class LoopVariant:
    """Content of one `for`-loop accumulator challenge; the simulation and session stay shared.

    `wrong_value_errors` maps (slot, wrong option) -> error code; `error_priority` orders them.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    slot_options: dict[str, tuple[str, ...]]
    correct_draft: dict[str, str]
    starter_draft: dict[str, str]
    wrong_value_errors: dict[tuple[str, str], str]
    error_priority: tuple[str, ...]
    error_mentors: dict[str, tuple[str, str]]
    feedback_messages: dict[str, dict[str, str]]
    pretest_message: dict[str, str]
    file_label: str
    code_def: str
    pass_mentor_high: tuple[str, str] = (MENTOR_YARA, EXPR_BLUSH)
    pass_mentor_b: tuple[str, str] = (MENTOR_YARA, EXPR_HAPPY)

    @cached_property
    def error_slot(self) -> dict[str, str]:
        """Error code -> slot it points at (drives the ✗ marker and the hint-3 highlight)."""
        return {code: slot for (slot, _value), code in self.wrong_value_errors.items()}
