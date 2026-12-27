"""`PlaytestTimeline`: time per story beat and per challenge of one playtest session (G3A-Q3).

Pure Python. The game talks to it through `dj_playtest` (`game/playtest_log.rpy`), only with
`config.developer` on. It never goes into a save, so rollback and load do not rewind the clock.
"""

from collections.abc import Callable
from dataclasses import dataclass

SECONDS_PER_MINUTE = 60
NOT_FINISHED = "não concluído"
RESUMED_BEAT = "Retomada de save (até a próxima batida)"


def format_duration(seconds: float) -> str:
    """`mm:ss`, rounded to the second."""
    minutes, rest = divmod(round(seconds), SECONDS_PER_MINUTE)
    return f"{minutes:02d}:{rest:02d}"


@dataclass
class ChallengeRun:
    """One attempt at a challenge, from opening the Notebook to handing it in."""

    challenge_id: str
    started_at: float
    finished_at: float | None = None
    max_hint_tier: int = 0
    failed_attempts: int = 0


class PlaytestTimeline:
    """Collects what the facilitator would otherwise time by hand.

    `clock` returns the current time in seconds. `publish(started_at, report)` receives the full
    Markdown report after every event, so a session that is abandoned still leaves its log.
    """

    def __init__(self, clock: Callable[[], float], publish: Callable[[float, str], None]) -> None:
        self._clock = clock
        self._publish = publish
        self.started_at: float | None = None
        self.beat_seconds: dict[str, float] = {}
        self.challenge_runs: list[ChallengeRun] = []
        self._open_beat: str | None = None
        self._open_beat_since = 0.0

    def start_chapter(self, first_beat: str) -> None:
        """Forget the previous session and start counting from the first beat."""
        self.started_at = self._clock()
        self.beat_seconds = {}
        self.challenge_runs = []
        self._open_beat = None
        self.start_beat(first_beat)

    def resume_session(self, open_challenge_id: str | None = None) -> None:
        """Start counting from a save loaded in a freshly opened game; a running session just goes on.

        The time before closing the game is in the previous report: the facilitator adds the two.
        """
        if self.started_at is not None:
            return
        self.start_chapter(RESUMED_BEAT)
        if open_challenge_id is not None:
            self.start_challenge(open_challenge_id)

    def start_beat(self, beat: str) -> None:
        """Close the open beat and start `beat`; coming back to a beat adds to its time."""
        if self.started_at is None:
            return
        self._close_beat()
        self._open_beat = beat
        self.beat_seconds.setdefault(beat, 0.0)
        self._publish_report()

    def finish_chapter(self) -> None:
        """Close the last beat."""
        if self.started_at is None:
            return
        self._close_beat()
        self._publish_report()

    def start_challenge(self, challenge_id: str) -> None:
        """Open a run; it stays as "not finished" until `finish_challenge`."""
        if self.started_at is None:
            return
        self.challenge_runs.append(ChallengeRun(challenge_id, self._clock()))
        self._publish_report()

    def finish_challenge(self, challenge_id: str, max_hint_tier: int, failed_attempts: int) -> None:
        """Close the last open run of `challenge_id` (ignored when there is none)."""
        open_runs = [run for run in self.challenge_runs if run.challenge_id == challenge_id and run.finished_at is None]
        if not open_runs:
            return
        run = open_runs[-1]
        run.finished_at = self._clock()
        run.max_hint_tier = max_hint_tier
        run.failed_attempts = failed_attempts
        self._publish_report()

    def _close_beat(self) -> None:
        now = self._clock()
        if self._open_beat is not None:
            self.beat_seconds[self._open_beat] += now - self._open_beat_since
        self._open_beat = None
        self._open_beat_since = now

    def _publish_report(self) -> None:
        self._publish(self.started_at, self.report())

    def report(self) -> str:
        """Markdown with one table per beat and one per challenge, ready for `playtest-log.md`."""
        total = format_duration(sum(self.beat_seconds.values()))
        lines = ["# Tempo da sessão de playtest", "", "| Batida | Tempo |", "| :--- | :--- |"]
        lines += [f"| {beat} | {self._beat_time(beat)} |" for beat in self.beat_seconds]
        lines += [f"| **Total** | {total} |", ""]
        lines += ["| Desafio | Tempo | Maior dica | Testes reprovados |", "| :--- | :--- | :--- | :--- |"]
        lines += [self._run_row(run) for run in self.challenge_runs]
        return "\n".join(lines) + "\n"

    def _beat_time(self, beat: str) -> str:
        if beat == self._open_beat:
            return "em andamento"
        return format_duration(self.beat_seconds[beat])

    @staticmethod
    def _run_row(run: ChallengeRun) -> str:
        if run.finished_at is None:
            return f"| {run.challenge_id} | {NOT_FINISHED} | — | — |"
        duration = format_duration(run.finished_at - run.started_at)
        return f"| {run.challenge_id} | {duration} | {run.max_hint_tier} | {run.failed_attempts} |"
