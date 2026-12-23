"""`ResultTable`: the rows of the challenge's result table, its PASS counter and row animations.

Composed inside `ChallengeSessionBase`; it stores nothing and reads the Session's state.
Before the first test it shows the engine's pending rows (expected values, no result).
"""

from typing import TYPE_CHECKING

from engines.core.contracts import (
    ROW_ANIM_NONE,
    ROW_ANIM_PASS,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_SKIPPED,
    ResultRow,
)

if TYPE_CHECKING:
    from engines.core.session_base import ChallengeSessionBase

FAILING_ROW_STATUSES: frozenset[str] = frozenset({STATUS_FAIL, STATUS_SKIPPED})


class ResultTable:
    """Result rows of the latest test, or the pending preview before the first one."""

    def __init__(self, session: "ChallengeSessionBase") -> None:
        self.session = session

    def rows(self) -> list[ResultRow]:
        if self.session.last_result is not None:
            return self.session.last_result.rows_preview
        return self.session.engine.pending_rows()

    @property
    def case_count(self) -> int:
        return len(self.rows())

    @property
    def passed_count(self) -> int:
        """Rows marked PASS in the latest result (0 before the first test)."""
        if self.session.last_result is None:
            return 0
        return sum(1 for row in self.session.last_result.rows_preview if row.status == STATUS_PASS)

    def row_anim(self, row: ResultRow) -> str:
        """ATL feedback tag for a row right after a test (none while editing)."""
        if not self.session.should_animate_results:
            return ROW_ANIM_NONE
        if row.status == STATUS_PASS:
            return ROW_ANIM_PASS
        if row.status in FAILING_ROW_STATUSES:
            return row.fail_anim
        return ROW_ANIM_NONE
