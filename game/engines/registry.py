"""Central default ChallengeRegistry for Data Journey.

Add each future arc's engine here (1 line per arc) so screens resolve challenges
purely by `challenge_id`. Each challenge `mode` opens exactly one Notebook screen.
"""

from collections.abc import Callable
from dataclasses import dataclass

from engines.challenges.active_player.content import CHALLENGE_ID_ACTIVE_PLAYER
from engines.challenges.active_player.engine import ActivePlayerEngine
from engines.challenges.active_player.session import ActivePlayerSession
from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.call_mother.content import CHALLENGE_ID_CALL_MOTHER
from engines.challenges.call_mother.engine import CallMotherEngine
from engines.challenges.call_mother.session import CallMotherSession
from engines.challenges.champion.content import CHALLENGE_ID_CHAMPION
from engines.challenges.champion.engine import ChampionEngine
from engines.challenges.champion.session import ChampionSession
from engines.challenges.clean_name.content import CHALLENGE_ID_CLEAN_NAME
from engines.challenges.clean_name.engine import CleanNameEngine
from engines.challenges.clean_name.session import CleanNameSession
from engines.challenges.collect_ids.content import CHALLENGE_ID_COLLECT_IDS
from engines.challenges.collect_ids.engine import CollectIdsEngine
from engines.challenges.collect_ids.session import CollectIdsSession
from engines.challenges.count_countries.content import CHALLENGE_ID_COUNT_COUNTRIES
from engines.challenges.count_countries.engine import CountCountriesEngine
from engines.challenges.count_countries.session import CountCountriesSession
from engines.challenges.first_assert.content import CHALLENGE_ID_FIRST_ASSERT
from engines.challenges.first_assert.engine import FirstAssertEngine
from engines.challenges.first_assert.session import FirstAssertSession
from engines.challenges.first_function.content import CHALLENGE_ID_FIRST_FUNCTION
from engines.challenges.first_function.engine import FirstFunctionEngine
from engines.challenges.first_function.session import FirstFunctionSession
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.fix_functions.engine import FixFunctionsEngine
from engines.challenges.fix_functions.session import FixFunctionsSession
from engines.challenges.function_result.content import CHALLENGE_ID_FUNCTION_RESULT
from engines.challenges.function_result.engine import FunctionResultEngine
from engines.challenges.function_result.session import FunctionResultSession
from engines.challenges.goal_check.content import CHALLENGE_ID_GOAL_CHECK
from engines.challenges.goal_check.engine import GoalCheckEngine
from engines.challenges.goal_check.session import GoalCheckSession
from engines.challenges.greeting_label.content import CHALLENGE_ID_GREETING_LABEL
from engines.challenges.greeting_label.engine import GreetingLabelEngine
from engines.challenges.greeting_label.session import GreetingLabelSession
from engines.challenges.hourly_total.content import CHALLENGE_ID_HOURLY_TOTAL
from engines.challenges.hourly_total.engine import HourlyTotalEngine
from engines.challenges.hourly_total.session import HourlyTotalSession
from engines.challenges.import_hour.content import CHALLENGE_ID_IMPORT_HOUR
from engines.challenges.import_hour.engine import ImportHourEngine
from engines.challenges.import_hour.session import ImportHourSession
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.session import LoopSumSession
from engines.challenges.match_ids.content import CHALLENGE_ID_MATCH_IDS
from engines.challenges.match_ids.engine import MatchIdsEngine
from engines.challenges.match_ids.session import MatchIdsSession
from engines.challenges.missing_level.content import CHALLENGE_ID_MISSING_LEVEL
from engines.challenges.missing_level.engine import MissingLevelEngine
from engines.challenges.missing_level.session import MissingLevelSession
from engines.challenges.party_list.content import CHALLENGE_ID_PARTY_LIST
from engines.challenges.party_list.engine import PartyListEngine
from engines.challenges.party_list.session import PartyListSession
from engines.challenges.player_answers.content import CHALLENGE_ID_PLAYER_ANSWERS
from engines.challenges.player_answers.engine import PlayerAnswersEngine
from engines.challenges.player_answers.session import PlayerAnswersSession
from engines.challenges.player_card.content import CHALLENGE_ID_PLAYER_CARD
from engines.challenges.player_card.engine import PlayerCardEngine
from engines.challenges.player_card.session import PlayerCardSession
from engines.challenges.player_mould.content import CHALLENGE_ID_PLAYER_MOULD
from engines.challenges.player_mould.engine import PlayerMouldEngine
from engines.challenges.player_mould.session import PlayerMouldSession
from engines.challenges.player_stack.content import CHALLENGE_ID_PLAYER_STACK
from engines.challenges.player_stack.engine import PlayerStackEngine
from engines.challenges.player_stack.session import PlayerStackSession
from engines.challenges.player_status.content import CHALLENGE_ID_PLAYER_STATUS
from engines.challenges.player_status.engine import PlayerStatusEngine
from engines.challenges.player_status.session import PlayerStatusSession
from engines.challenges.podium.content import CHALLENGE_ID_PODIUM
from engines.challenges.podium.engine import PodiumEngine
from engines.challenges.podium.session import PodiumSession
from engines.challenges.read_csv.content import CHALLENGE_ID_READ_CSV
from engines.challenges.read_csv.engine import ReadCsvEngine
from engines.challenges.read_csv.session import ReadCsvSession
from engines.challenges.read_error.content import CHALLENGE_ID_READ_ERROR
from engines.challenges.read_error.engine import ReadErrorEngine
from engines.challenges.read_error.session import ReadErrorSession
from engines.challenges.read_hour.content import CHALLENGE_ID_READ_HOUR
from engines.challenges.read_hour.engine import ReadHourEngine
from engines.challenges.read_hour.session import ReadHourSession
from engines.challenges.same_second.content import CHALLENGE_ID_SAME_SECOND
from engines.challenges.same_second.engine import SameSecondEngine
from engines.challenges.same_second.session import SameSecondSession
from engines.challenges.skip_blank.content import CHALLENGE_ID_SKIP_BLANK
from engines.challenges.skip_blank.engine import SkipBlankEngine
from engines.challenges.skip_blank.session import SkipBlankSession
from engines.challenges.sort_cards.content import CHALLENGE_ID_SORT_CARDS
from engines.challenges.sort_cards.engine import SortCardsEngine
from engines.challenges.sort_cards.session import SortCardsSession
from engines.challenges.sort_points.content import CHALLENGE_ID_SORT_POINTS
from engines.challenges.sort_points.engine import SortPointsEngine
from engines.challenges.sort_points.session import SortPointsSession
from engines.challenges.stop_report.content import CHALLENGE_ID_STOP_REPORT
from engines.challenges.stop_report.engine import StopReportEngine
from engines.challenges.stop_report.session import StopReportSession
from engines.challenges.suspect_account.content import CHALLENGE_ID_SUSPECT_ACCOUNT
from engines.challenges.suspect_account.engine import SuspectAccountEngine
from engines.challenges.suspect_account.session import SuspectAccountSession
from engines.challenges.total_gems.content import CHALLENGE_ID_TOTAL_GEMS
from engines.challenges.total_gems.engine import TotalGemsEngine
from engines.challenges.total_gems.session import TotalGemsSession
from engines.challenges.training_extras.event_filter import (
    CHALLENGE_ID_EXTRA_EVENT_FILTER,
    build_extra_event_filter_engine,
)
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK, build_extra_sr_stock_engine
from engines.challenges.unique_ids.content import CHALLENGE_ID_UNIQUE_IDS
from engines.challenges.unique_ids.engine import UniqueIdsEngine
from engines.challenges.unique_ids.session import UniqueIdsSession
from engines.challenges.weekly_report.content import CHALLENGE_ID_WEEKLY_REPORT
from engines.challenges.weekly_report.engine import WeeklyReportEngine
from engines.challenges.weekly_report.session import WeeklyReportSession
from engines.challenges.welcome_message.content import CHALLENGE_ID_WELCOME_MESSAGE
from engines.challenges.welcome_message.engine import WelcomeMessageEngine
from engines.challenges.welcome_message.session import WelcomeMessageSession
from engines.challenges.who_came_back.content import CHALLENGE_ID_WHO_CAME_BACK
from engines.challenges.who_came_back.engine import WhoCameBackEngine
from engines.challenges.who_came_back.session import WhoCameBackSession
from engines.core.base import BaseChallengeEngine, ChallengeRegistry
from engines.core.contracts import MODE_CODE_FIX, MODE_LOGIC_BLOCKS, MODE_LOOP_BLOCKS, MODE_TYPED_PIECE
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.session_base import ChallengeSessionBase
from engines.progression.services.completion import ChallengeCompletionService
from engines.progression.services.mastery import DEFAULT_MASTERY
from engines.progression.services.rewards import DEFAULT_REWARDS
from engines.progression.services.training import TrainingService

FILE_DONE = "done"
FILE_OPEN = "open"
FILE_UPCOMING = "upcoming"
# Read by the open file, not a step of the sequence
FILE_BESIDE = "beside"

SCREEN_LOGIC_BLOCKS = "laptop_challenge"
SCREEN_LOOP_BLOCKS = "laptop_loop_challenge"
SCREEN_CODE_FIX = "laptop_debug_challenge"
SCREEN_TYPED_PIECE = "laptop_typed_challenge"

CHALLENGE_SCREEN_BY_MODE: dict[str, str] = {
    MODE_LOGIC_BLOCKS: SCREEN_LOGIC_BLOCKS,
    MODE_LOOP_BLOCKS: SCREEN_LOOP_BLOCKS,
    MODE_CODE_FIX: SCREEN_CODE_FIX,
    MODE_TYPED_PIECE: SCREEN_TYPED_PIECE,
}
SESSION_BY_MODE: dict[str, type[ChallengeSessionBase]] = {
    MODE_LOGIC_BLOCKS: BackpackFilterSession,
    MODE_LOOP_BLOCKS: LoopSumSession,
    MODE_CODE_FIX: FixFunctionsSession,
}
# Every typed challenge has its own Session (file name, test names), all in the same screen.
SESSION_BY_CHALLENGE: dict[str, type[ChallengeSessionBase]] = {
    CHALLENGE_ID_GREETING_LABEL: GreetingLabelSession,
    CHALLENGE_ID_WELCOME_MESSAGE: WelcomeMessageSession,
    CHALLENGE_ID_CLEAN_NAME: CleanNameSession,
    CHALLENGE_ID_READ_ERROR: ReadErrorSession,
    CHALLENGE_ID_TOTAL_GEMS: TotalGemsSession,
    CHALLENGE_ID_GOAL_CHECK: GoalCheckSession,
    CHALLENGE_ID_PLAYER_STATUS: PlayerStatusSession,
    CHALLENGE_ID_ACTIVE_PLAYER: ActivePlayerSession,
    CHALLENGE_ID_CHAMPION: ChampionSession,
    CHALLENGE_ID_PODIUM: PodiumSession,
    CHALLENGE_ID_HOURLY_TOTAL: HourlyTotalSession,
    CHALLENGE_ID_PARTY_LIST: PartyListSession,
    CHALLENGE_ID_PLAYER_CARD: PlayerCardSession,
    CHALLENGE_ID_PLAYER_STACK: PlayerStackSession,
    CHALLENGE_ID_FIRST_FUNCTION: FirstFunctionSession,
    CHALLENGE_ID_FUNCTION_RESULT: FunctionResultSession,
    CHALLENGE_ID_FIRST_ASSERT: FirstAssertSession,
    CHALLENGE_ID_WEEKLY_REPORT: WeeklyReportSession,
    CHALLENGE_ID_SKIP_BLANK: SkipBlankSession,
    CHALLENGE_ID_MISSING_LEVEL: MissingLevelSession,
    CHALLENGE_ID_SORT_POINTS: SortPointsSession,
    CHALLENGE_ID_SORT_CARDS: SortCardsSession,
    CHALLENGE_ID_COLLECT_IDS: CollectIdsSession,
    CHALLENGE_ID_UNIQUE_IDS: UniqueIdsSession,
    CHALLENGE_ID_COUNT_COUNTRIES: CountCountriesSession,
    CHALLENGE_ID_MATCH_IDS: MatchIdsSession,
    CHALLENGE_ID_IMPORT_HOUR: ImportHourSession,
    CHALLENGE_ID_READ_HOUR: ReadHourSession,
    CHALLENGE_ID_READ_CSV: ReadCsvSession,
    CHALLENGE_ID_WHO_CAME_BACK: WhoCameBackSession,
    CHALLENGE_ID_PLAYER_MOULD: PlayerMouldSession,
    CHALLENGE_ID_PLAYER_ANSWERS: PlayerAnswersSession,
    CHALLENGE_ID_SUSPECT_ACCOUNT: SuspectAccountSession,
    CHALLENGE_ID_CALL_MOTHER: CallMotherSession,
    CHALLENGE_ID_STOP_REPORT: StopReportSession,
    CHALLENGE_ID_SAME_SECOND: SameSecondSession,
}
CHALLENGE_SCREENS: tuple[str, ...] = tuple(CHALLENGE_SCREEN_BY_MODE.values())


# In the order of the story
_ENGINE_BUILDERS: tuple[Callable[[], BaseChallengeEngine], ...] = (
    BackpackFilterEngine,
    LoopSumEngine,
    FixFunctionsEngine,
    build_extra_event_filter_engine,
    build_extra_sr_stock_engine,
    GreetingLabelEngine,
    WelcomeMessageEngine,
    CleanNameEngine,
    ReadErrorEngine,
    TotalGemsEngine,
    GoalCheckEngine,
    PlayerStatusEngine,
    ActivePlayerEngine,
    ChampionEngine,
    PodiumEngine,
    HourlyTotalEngine,
    PartyListEngine,
    PlayerCardEngine,
    PlayerStackEngine,
    FirstFunctionEngine,
    FunctionResultEngine,
    FirstAssertEngine,
    WeeklyReportEngine,
    SkipBlankEngine,
    MissingLevelEngine,
    SortPointsEngine,
    SortCardsEngine,
    CollectIdsEngine,
    UniqueIdsEngine,
    CountCountriesEngine,
    MatchIdsEngine,
    ImportHourEngine,
    ReadHourEngine,
    ReadCsvEngine,
    WhoCameBackEngine,
    PlayerMouldEngine,
    PlayerAnswersEngine,
    SuspectAccountEngine,
    CallMotherEngine,
    StopReportEngine,
    SameSecondEngine,
)


def build_default_registry() -> ChallengeRegistry:
    registry = ChallengeRegistry()
    for build_engine in _ENGINE_BUILDERS:
        registry.register(build_engine())
    return registry


DEFAULT_REGISTRY = build_default_registry()
DEFAULT_COMPLETION = ChallengeCompletionService(DEFAULT_REGISTRY, DEFAULT_MASTERY, DEFAULT_REWARDS)

# Challenges listed in the main-menu training mode ("Desafios"), in display order.
TRAINING_CHALLENGE_IDS: tuple[str, ...] = (
    CHALLENGE_ID_CH00,
    CHALLENGE_ID_LOOP_SUM,
    CHALLENGE_ID_FIX_FUNCTIONS,
    CHALLENGE_ID_EXTRA_EVENT_FILTER,
    CHALLENGE_ID_EXTRA_SR_STOCK,
)
# Only the extras pay: with the trio paying too, Yara could reach Rank 3 before Chapter 1.
TRAINING_PAID_CHALLENGE_IDS: tuple[str, ...] = (CHALLENGE_ID_EXTRA_EVENT_FILTER, CHALLENGE_ID_EXTRA_SR_STOCK)
DEFAULT_TRAINING = TrainingService(
    DEFAULT_REGISTRY, DEFAULT_MASTERY, TRAINING_CHALLENGE_IDS, TRAINING_PAID_CHALLENGE_IDS
)


def list_training_notes(registry: ChallengeRegistry = DEFAULT_REGISTRY) -> tuple[str, ...]:
    """Notebook notes taught by the training challenges, once each, in list order.

    Training has no save open, so the save's unlocked notes are empty; it only opens after the
    Prologue, when the player has already read all of these.
    """
    briefings = (registry.get(challenge_id).definition.briefing for challenge_id in TRAINING_CHALLENGE_IDS)
    return tuple(dict.fromkeys(briefing.note_id for briefing in briefings if briefing and briefing.note_id))


def screen_for_challenge(challenge_id: str, registry: ChallengeRegistry = DEFAULT_REGISTRY) -> str:
    """Name of the Ren'Py screen that runs `challenge_id` (falls back to the logic-blocks screen)."""
    if not registry.has(challenge_id):
        return SCREEN_LOGIC_BLOCKS
    return CHALLENGE_SCREEN_BY_MODE.get(registry.get(challenge_id).definition.mode, SCREEN_LOGIC_BLOCKS)


def create_challenge_session(
    challenge_id: str, is_replay: bool = False, registry: ChallengeRegistry = DEFAULT_REGISTRY
) -> ChallengeSessionBase:
    """Fresh Session (starter draft, no hints): the challenge's own class or the one of its mode."""
    engine = registry.get(challenge_id)
    session_class = SESSION_BY_CHALLENGE.get(challenge_id) or SESSION_BY_MODE[engine.definition.mode]
    return session_class(engine, is_replay=is_replay)


def resume_or_create_session(
    active_session: ChallengeSessionBase | None, challenge_id: str, is_replay: bool = False
) -> ChallengeSessionBase:
    """The story session kept in the save, if it is of this challenge; otherwise a fresh one.

    Ren'Py restarts the `call screen` statement after a load, so a Session created by the screen would
    lose the draft and zero the hints already seen. Replays never resume. The save carries its own copy
    of the engine, so the session is bound again to this version's texts and answers.
    """
    if is_replay or active_session is None or active_session.engine.definition.challenge_id != challenge_id:
        return create_challenge_session(challenge_id, is_replay)
    active_session.rebind_engine(DEFAULT_REGISTRY.get(challenge_id))
    return active_session


@dataclass(frozen=True)
class ProjectFile:
    """One file of the project panel: its name and where the player is with it."""

    name: str
    state: str

    @property
    def is_open(self) -> bool:
        return self.state == FILE_OPEN


def _sequence_state(sequence_index: int, open_index: int) -> str:
    if sequence_index == open_index:
        return FILE_OPEN
    return FILE_DONE if sequence_index < open_index else FILE_UPCOMING


def _files_beside(engine: BaseChallengeEngine) -> tuple[ProjectFile, ...]:
    """The other files the player's code opens or imports (`players.csv`, `local_time.py`)."""
    cases = engine.cases if isinstance(engine, FixedCasesEngine) else ()
    names = dict.fromkeys(name for case in cases for name, _content in case.files)
    return tuple(ProjectFile(name if "." in name else f"{name}.py", FILE_BESIDE) for name in names)


def list_project_files(
    session: ChallengeSessionBase, is_training: bool = False, registry: ChallengeRegistry = DEFAULT_REGISTRY
) -> tuple[ProjectFile, ...]:
    """Files of the chapter sequence and the player's progress in them.

    Outside the story (training, replay or a standalone challenge) the order says nothing about
    what the player has done, so only the open file and the ones it reads are listed.
    """
    if is_training or session.is_replay or session.sequence_position is None:
        return (ProjectFile(session.file_label, FILE_OPEN), *_files_beside(session.engine))
    open_definition = session.engine.definition
    siblings = [create_challenge_session(challenge_id, registry=registry) for challenge_id in TRAINING_CHALLENGE_IDS]
    return tuple(
        ProjectFile(
            sibling.file_label,
            _sequence_state(sibling.engine.definition.sequence_index, open_definition.sequence_index),
        )
        for sibling in siblings
        if sibling.sequence_position is not None and sibling.engine.definition.arc == open_definition.arc
    )
