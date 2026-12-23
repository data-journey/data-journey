"""`LoopVariant`: the content one accumulator-loop challenge plugs into the shared engine."""

from dataclasses import dataclass, field
from functools import cached_property
from typing import Any

from engines.core.contracts import ChallengeDefinition, LocalizedText, MentorPose
from engines.core.mentors import PASS_MENTORS_YARA

DEF_LINE_TEMPLATE = "def {signature}:"


@dataclass(frozen=True)
class LoopVariant:
    """Content of one `for`-loop accumulator challenge; the simulation and session stay shared.

    `wrong_value_errors` maps (slot, wrong option) -> error code, in priority order:
    when several slots are wrong, the first entry found is the reaction shown.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    slot_options: dict[str, tuple[str, ...]]
    correct_draft: dict[str, str]
    starter_draft: dict[str, str]
    wrong_value_errors: dict[tuple[str, str], str]
    error_mentors: dict[str, MentorPose]
    feedback_messages: dict[str, LocalizedText]
    file_label: str
    function_signature: str
    pass_mentors: dict[str, MentorPose] = field(default_factory=lambda: PASS_MENTORS_YARA)

    @cached_property
    def code_def(self) -> str:
        """The `def ...:` line shown at the top of the code panel."""
        return DEF_LINE_TEMPLATE.format(signature=self.function_signature)

    @cached_property
    def error_slot(self) -> dict[str, str]:
        """Error code -> slot it points at (drives the ✗ marker and the hint-3 highlight)."""
        return {code: slot for (slot, _value), code in self.wrong_value_errors.items()}
