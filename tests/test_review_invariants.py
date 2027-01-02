"""Invariants pinned by the Python review of game/engines/.

- Every wrong option a player can pick has a diagnostic error code (no silent wrong answer).
- Classes stored in saves keep their module path (a rename breaks loading old saves).
- Every UI label of the screenplay exists in the 3 languages and covers every id it labels.
- The composed pieces of the Session (`MentorPanel`, `ResultTable`) follow the run state.
"""

import io
import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.active_player.session import ActivePlayerSession
from engines.challenges.backpack_filter.rules import FilterRow
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.call_mother.session import CallMotherSession
from engines.challenges.champion.session import ChampionSession
from engines.challenges.clean_name.session import CleanNameSession
from engines.challenges.collect_ids.session import CollectIdsSession
from engines.challenges.count_countries.session import CountCountriesSession
from engines.challenges.first_assert.session import FirstAssertSession
from engines.challenges.first_function.session import FirstFunctionSession
from engines.challenges.fix_functions.rules import (
    CORRECT_CHOICES,
    LINE_OPTIONS,
    TEST_CASES,
    WRONG_OPTION_ERRORS,
    CaseRow,
    CaseView,
    FixCodeLine,
    FunctionCaseGroup,
    LineOption,
)
from engines.challenges.fix_functions.session import FixFunctionsSession
from engines.challenges.function_result.session import FunctionResultSession
from engines.challenges.goal_check.session import GoalCheckSession
from engines.challenges.greeting_label.session import GreetingLabelSession
from engines.challenges.hourly_total.session import HourlyTotalSession
from engines.challenges.import_hour.session import ImportHourSession
from engines.challenges.loop_sum.content import LOOP_SUM_VARIANT
from engines.challenges.loop_sum.rules import (
    ENTERED_NO,
    ENTERED_SKIPPED,
    ENTERED_YES,
    SLOT_IDS,
    LoopCodeLine,
    LoopRow,
    SlotDisplay,
    TotalSummary,
    TraceStep,
)
from engines.challenges.loop_sum.session import LoopSumSession
from engines.challenges.match_ids.session import MatchIdsSession
from engines.challenges.missing_level.session import MissingLevelSession
from engines.challenges.party_list.session import PartyListSession
from engines.challenges.player_answers.session import PlayerAnswersSession
from engines.challenges.player_card.session import PlayerCardSession
from engines.challenges.player_mould.session import PlayerMouldSession
from engines.challenges.player_stack.session import PlayerStackSession
from engines.challenges.player_status.session import PlayerStatusSession
from engines.challenges.podium.session import PodiumSession
from engines.challenges.read_csv.session import ReadCsvSession
from engines.challenges.read_error.session import ReadErrorSession
from engines.challenges.read_hour.session import ReadHourSession
from engines.challenges.same_second.session import SameSecondSession
from engines.challenges.shared.chapter_00 import ARC_INDEX_CH00, CH00_MAX_FAILED_TESTS_FOR_S, CH00_SEQUENCE_TOTAL
from engines.challenges.shared.item_code import POSITION_AFTER_LOOP, POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP
from engines.challenges.skip_blank.session import SkipBlankSession
from engines.challenges.sort_cards.session import SortCardsSession
from engines.challenges.sort_points.session import SortPointsSession
from engines.challenges.stop_report.session import StopReportSession
from engines.challenges.suspect_account.session import SuspectAccountSession
from engines.challenges.total_gems.session import TotalGemsSession
from engines.challenges.training_extras.sr_stock import EXTRA_SR_STOCK_VARIANT
from engines.challenges.unique_ids.session import UniqueIdsSession
from engines.challenges.weekly_report.session import WeeklyReportSession
from engines.challenges.welcome_message.session import WelcomeMessageSession
from engines.challenges.who_came_back.session import WhoCameBackSession
from engines.core.code_editor import EditorLine, LineMove
from engines.core.code_editor import LineOption as EditorLineOption
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, ROW_ANIM_NONE, STATUS_PENDING
from engines.core.mentor_panel import PANEL_TONE_NEUTRAL, MentorPanel
from engines.core.result_table import ResultTable
from engines.core.run_state import RESULT_ON_SCREEN_STATES, RunState
from engines.core.typed_editor import EditMode, TypedLine
from engines.core.typed_engine import OutputRow
from engines.core.walkthrough import Walkthrough
from engines.manga_guide.deck_session import MangaDeckSession, SlideView
from engines.progression.chapter_summary import ChallengeLine, ChapterSummary
from engines.python_runner.errors import ErrorKind, RunError
from engines.registry import DEFAULT_REGISTRY, ProjectFile, create_challenge_session
from engines.screenplay.ui_labels import (
    BLOCKER_FAILING,
    BLOCKER_NOT_TESTED,
    BLOCKER_OTHER_WAY,
    BLOCKER_UNTESTED_EDITS,
    CASE_LABELS,
    ENTERED_LABELS,
    POSITION_LABELS,
)
from engines.story.chat import ChatMember, ChatRow
from engines.story.city_map import Person, Spot, Walker
from engines.story.episodes import Episode
from engines.story.free_time import FreeTimePlace
from engines.story.question_wheel import Question, WheelRow
from engines.story.recap import Recap

ALL_LANGUAGES = {LANG_PT_BR, LANG_EN, LANG_JA}

# Module path of every class pickled into a save while a challenge or manga screen is open.
SAVED_CLASS_MODULES = {
    ChatMember: "engines.story.chat",
    ChatRow: "engines.story.chat",
    Episode: "engines.story.episodes",
    FreeTimePlace: "engines.story.free_time",
    Person: "engines.story.city_map",
    Recap: "engines.story.recap",
    Spot: "engines.story.city_map",
    Walker: "engines.story.city_map",
    Question: "engines.story.question_wheel",
    WheelRow: "engines.story.question_wheel",
    BackpackFilterSession: "engines.challenges.backpack_filter.session",
    LoopSumSession: "engines.challenges.loop_sum.session",
    FixFunctionsSession: "engines.challenges.fix_functions.session",
    MangaDeckSession: "engines.manga_guide.deck_session",
    ChapterSummary: "engines.progression.chapter_summary",
    ChallengeLine: "engines.progression.chapter_summary",
    SlideView: "engines.manga_guide.deck_session",
    Walkthrough: "engines.core.walkthrough",
    MentorPanel: "engines.core.mentor_panel",
    ResultTable: "engines.core.result_table",
    FilterRow: "engines.challenges.backpack_filter.rules",
    LoopRow: "engines.challenges.loop_sum.rules",
    TraceStep: "engines.challenges.loop_sum.rules",
    LoopCodeLine: "engines.challenges.loop_sum.rules",
    SlotDisplay: "engines.challenges.loop_sum.rules",
    ProjectFile: "engines.registry",
    EditorLine: "engines.core.code_editor",
    LineMove: "engines.core.code_editor",
    EditorLineOption: "engines.core.code_editor",
    TotalSummary: "engines.challenges.loop_sum.rules",
    CaseRow: "engines.challenges.fix_functions.rules",
    CaseView: "engines.challenges.fix_functions.rules",
    FixCodeLine: "engines.challenges.fix_functions.rules",
    LineOption: "engines.challenges.fix_functions.rules",
    FunctionCaseGroup: "engines.challenges.fix_functions.rules",
    GreetingLabelSession: "engines.challenges.greeting_label.session",
    WelcomeMessageSession: "engines.challenges.welcome_message.session",
    CleanNameSession: "engines.challenges.clean_name.session",
    ReadErrorSession: "engines.challenges.read_error.session",
    TotalGemsSession: "engines.challenges.total_gems.session",
    GoalCheckSession: "engines.challenges.goal_check.session",
    PlayerStatusSession: "engines.challenges.player_status.session",
    ActivePlayerSession: "engines.challenges.active_player.session",
    ChampionSession: "engines.challenges.champion.session",
    PodiumSession: "engines.challenges.podium.session",
    HourlyTotalSession: "engines.challenges.hourly_total.session",
    PartyListSession: "engines.challenges.party_list.session",
    PlayerCardSession: "engines.challenges.player_card.session",
    PlayerStackSession: "engines.challenges.player_stack.session",
    FirstFunctionSession: "engines.challenges.first_function.session",
    FunctionResultSession: "engines.challenges.function_result.session",
    FirstAssertSession: "engines.challenges.first_assert.session",
    WeeklyReportSession: "engines.challenges.weekly_report.session",
    SkipBlankSession: "engines.challenges.skip_blank.session",
    MissingLevelSession: "engines.challenges.missing_level.session",
    SortPointsSession: "engines.challenges.sort_points.session",
    SortCardsSession: "engines.challenges.sort_cards.session",
    CollectIdsSession: "engines.challenges.collect_ids.session",
    UniqueIdsSession: "engines.challenges.unique_ids.session",
    CountCountriesSession: "engines.challenges.count_countries.session",
    MatchIdsSession: "engines.challenges.match_ids.session",
    ImportHourSession: "engines.challenges.import_hour.session",
    ReadHourSession: "engines.challenges.read_hour.session",
    ReadCsvSession: "engines.challenges.read_csv.session",
    WhoCameBackSession: "engines.challenges.who_came_back.session",
    PlayerMouldSession: "engines.challenges.player_mould.session",
    PlayerAnswersSession: "engines.challenges.player_answers.session",
    SuspectAccountSession: "engines.challenges.suspect_account.session",
    CallMotherSession: "engines.challenges.call_mother.session",
    StopReportSession: "engines.challenges.stop_report.session",
    SameSecondSession: "engines.challenges.same_second.session",
    EditMode: "engines.core.typed_editor",
    TypedLine: "engines.core.typed_editor",
    OutputRow: "engines.core.typed_engine",
    RunError: "engines.python_runner.errors",
    ErrorKind: "engines.python_runner.errors",
}


# Tudo o que o pickle de um desafio aberto procura pelo nome, motor incluído.
CLASSES_IN_CHALLENGE_SAVES = {
    "engines.challenges.active_player.engine.ActivePlayerEngine",
    "engines.challenges.active_player.session.ActivePlayerSession",
    "engines.challenges.backpack_filter.engine.BackpackFilterEngine",
    "engines.challenges.backpack_filter.rules.FilterRow",
    "engines.challenges.backpack_filter.session.BackpackFilterSession",
    "engines.challenges.backpack_filter.variant.FilterVariant",
    "engines.challenges.champion.engine.ChampionEngine",
    "engines.challenges.champion.session.ChampionSession",
    "engines.challenges.clean_name.engine.CleanNameEngine",
    "engines.challenges.clean_name.session.CleanNameSession",
    "engines.challenges.fix_functions.engine.FixFunctionsEngine",
    "engines.challenges.fix_functions.rules.CaseRow",
    "engines.challenges.fix_functions.session.FixFunctionsSession",
    "engines.challenges.goal_check.engine.GoalCheckEngine",
    "engines.challenges.goal_check.session.GoalCheckSession",
    "engines.challenges.greeting_label.engine.GreetingLabelEngine",
    "engines.challenges.greeting_label.session.GreetingLabelSession",
    "engines.challenges.hourly_total.engine.HourlyTotalEngine",
    "engines.challenges.hourly_total.session.HourlyTotalSession",
    "engines.challenges.loop_sum.engine.LoopSumEngine",
    "engines.challenges.loop_sum.rules.LoopRow",
    "engines.challenges.loop_sum.rules.TraceStep",
    "engines.challenges.loop_sum.session.LoopSumSession",
    "engines.challenges.loop_sum.variant.LoopVariant",
    "engines.challenges.party_list.engine.PartyListEngine",
    "engines.challenges.party_list.session.PartyListSession",
    "engines.challenges.player_card.engine.PlayerCardEngine",
    "engines.challenges.player_card.session.PlayerCardSession",
    "engines.challenges.player_stack.engine.PlayerStackEngine",
    "engines.challenges.player_stack.session.PlayerStackSession",
    "engines.challenges.first_function.engine.FirstFunctionEngine",
    "engines.challenges.first_function.session.FirstFunctionSession",
    "engines.challenges.function_result.engine.FunctionResultEngine",
    "engines.challenges.function_result.session.FunctionResultSession",
    "engines.challenges.first_assert.engine.FirstAssertEngine",
    "engines.challenges.first_assert.session.FirstAssertSession",
    "engines.challenges.weekly_report.engine.WeeklyReportEngine",
    "engines.challenges.weekly_report.session.WeeklyReportSession",
    "engines.challenges.skip_blank.engine.SkipBlankEngine",
    "engines.challenges.skip_blank.session.SkipBlankSession",
    "engines.challenges.missing_level.engine.MissingLevelEngine",
    "engines.challenges.missing_level.session.MissingLevelSession",
    "engines.challenges.sort_points.engine.SortPointsEngine",
    "engines.challenges.sort_points.session.SortPointsSession",
    "engines.challenges.sort_cards.engine.SortCardsEngine",
    "engines.challenges.sort_cards.session.SortCardsSession",
    "engines.challenges.collect_ids.engine.CollectIdsEngine",
    "engines.challenges.collect_ids.session.CollectIdsSession",
    "engines.challenges.unique_ids.engine.UniqueIdsEngine",
    "engines.challenges.unique_ids.session.UniqueIdsSession",
    "engines.challenges.count_countries.engine.CountCountriesEngine",
    "engines.challenges.count_countries.session.CountCountriesSession",
    "engines.challenges.match_ids.engine.MatchIdsEngine",
    "engines.challenges.match_ids.session.MatchIdsSession",
    "engines.challenges.import_hour.engine.ImportHourEngine",
    "engines.challenges.import_hour.session.ImportHourSession",
    "engines.challenges.read_hour.engine.ReadHourEngine",
    "engines.challenges.read_hour.session.ReadHourSession",
    "engines.challenges.read_csv.engine.ReadCsvEngine",
    "engines.challenges.read_csv.session.ReadCsvSession",
    "engines.challenges.who_came_back.engine.WhoCameBackEngine",
    "engines.challenges.who_came_back.session.WhoCameBackSession",
    "engines.challenges.player_mould.engine.PlayerMouldEngine",
    "engines.challenges.player_mould.session.PlayerMouldSession",
    "engines.challenges.player_answers.engine.PlayerAnswersEngine",
    "engines.challenges.player_answers.session.PlayerAnswersSession",
    "engines.challenges.suspect_account.engine.SuspectAccountEngine",
    "engines.challenges.suspect_account.session.SuspectAccountSession",
    "engines.challenges.call_mother.engine.CallMotherEngine",
    "engines.challenges.call_mother.session.CallMotherSession",
    "engines.challenges.stop_report.engine.StopReportEngine",
    "engines.challenges.stop_report.session.StopReportSession",
    "engines.challenges.same_second.engine.SameSecondEngine",
    "engines.challenges.same_second.session.SameSecondSession",
    "engines.challenges.player_status.engine.PlayerStatusEngine",
    "engines.challenges.player_status.session.PlayerStatusSession",
    "engines.challenges.podium.engine.PodiumEngine",
    "engines.challenges.podium.session.PodiumSession",
    "engines.challenges.read_error.engine.ReadErrorEngine",
    "engines.challenges.read_error.session.ReadErrorSession",
    "engines.challenges.total_gems.engine.TotalGemsEngine",
    "engines.challenges.total_gems.session.TotalGemsSession",
    "engines.challenges.welcome_message.engine.WelcomeMessageEngine",
    "engines.challenges.welcome_message.session.WelcomeMessageSession",
    "engines.core.fixed_cases.FileCase",
    "engines.core.contracts.ChallengeBriefing",
    "engines.core.contracts.ChallengeDefinition",
    "engines.core.contracts.ChallengeResult",
    "engines.core.mentor_panel.MentorPanel",
    "engines.core.mission_briefing.BriefingItemRow",
    "engines.core.mission_briefing.MissionBriefing",
    "engines.core.result_table.ResultTable",
    "engines.core.typed_editor.EditMode",
    "engines.core.typed_engine.OutputRow",
    "engines.core.typed_engine.PieceSlot",
    "engines.core.walkthrough.Walkthrough",
    "engines.python_runner.errors.ErrorKind",
    "engines.python_runner.errors.RunError",
}


class TestEveryWrongOptionIsDiagnosed(unittest.TestCase):
    def test_loop_variants(self):
        for variant in (LOOP_SUM_VARIANT, EXTRA_SR_STOCK_VARIANT):
            for slot_id in SLOT_IDS:
                for option in variant.slot_options[slot_id]:
                    if option == variant.correct_draft[slot_id]:
                        continue
                    with self.subTest(challenge=variant.definition.challenge_id, slot=slot_id, option=option):
                        self.assertIn((slot_id, option), variant.wrong_value_errors)

    def test_fix_line_options(self):
        for line_id, options in LINE_OPTIONS.items():
            for token in options:
                if token == CORRECT_CHOICES[line_id]:
                    continue
                with self.subTest(line=line_id, token=token):
                    self.assertIn((line_id, token), WRONG_OPTION_ERRORS)


class TestSavedClassPaths(unittest.TestCase):
    def test_module_paths_are_pinned(self):
        for saved_class, module_path in SAVED_CLASS_MODULES.items():
            with self.subTest(saved_class=saved_class.__name__):
                self.assertEqual(saved_class.__module__, module_path)


class ClassCollector(pickle.Unpickler):
    """Carrega um save e anota cada classe que ele procura."""

    def __init__(self, saved: bytes) -> None:
        super().__init__(io.BytesIO(saved))
        self.paths: set[str] = set()

    def find_class(self, module: str, name: str) -> object:
        self.paths.add(f"{module}.{name}")
        return super().find_class(module, name)


class TestClassesInsideAChallengeSave(unittest.TestCase):
    def test_every_class_a_save_looks_for_is_pinned(self):
        """Falhou por classe a menos: um save antigo não abre mais. Classe nova: inclua na lista."""
        paths = set()
        for challenge_id in DEFAULT_REGISTRY.list_ids():
            session = create_challenge_session(challenge_id)
            session.run_tests()
            session.mission_briefing(LANG_PT_BR)
            collector = ClassCollector(pickle.dumps(session))
            collector.load()
            paths |= collector.paths
        self.assertEqual(paths, CLASSES_IN_CHALLENGE_SAVES)


class TestUiLabels(unittest.TestCase):
    def test_every_label_has_the_three_languages(self):
        tables = (POSITION_LABELS, ENTERED_LABELS, CASE_LABELS)
        labels = [label for table in tables for label in table.values()]
        labels.extend((BLOCKER_NOT_TESTED, BLOCKER_UNTESTED_EDITS, BLOCKER_FAILING, BLOCKER_OTHER_WAY))
        for label in labels:
            self.assertEqual(set(label), ALL_LANGUAGES)
            self.assertTrue(all(label.values()))

    def test_every_id_has_a_label(self):
        self.assertEqual(set(POSITION_LABELS), {POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP, POSITION_AFTER_LOOP})
        self.assertEqual(set(ENTERED_LABELS), {ENTERED_YES, ENTERED_NO, ENTERED_SKIPPED})
        self.assertEqual(set(CASE_LABELS), {case_id for _function, case_id, _items in TEST_CASES})


class TestChapterZeroFacts(unittest.TestCase):
    def test_ch00_challenges_share_arc_s_limit_and_sequence_size(self):
        for challenge_id in DEFAULT_REGISTRY.list_ids():
            definition = DEFAULT_REGISTRY.get(challenge_id).definition
            if definition.arc != ARC_INDEX_CH00:
                continue
            with self.subTest(challenge=challenge_id):
                if definition.max_failed_tests_for_s is not None:
                    self.assertEqual(definition.max_failed_tests_for_s, CH00_MAX_FAILED_TESTS_FOR_S)
                if definition.sequence_total:
                    self.assertEqual(definition.sequence_total, CH00_SEQUENCE_TOTAL)


class TestComposedSessionPieces(unittest.TestCase):
    def test_untested_session_shows_pending_rows_and_neutral_card(self):
        for session in (BackpackFilterSession(), LoopSumSession(), FixFunctionsSession()):
            with self.subTest(session=type(session).__name__):
                self.assertIs(session.run_state, RunState.UNTESTED)
                self.assertNotIn(session.run_state, RESULT_ON_SCREEN_STATES)
                rows = session.results.rows()
                self.assertTrue(rows)
                self.assertTrue(all(row.status == STATUS_PENDING for row in rows))
                self.assertTrue(all(session.results.row_anim(row) == ROW_ANIM_NONE for row in rows))
                self.assertEqual(session.results.passed_count, 0)
                self.assertEqual(session.mentor_panel.tone, PANEL_TONE_NEUTRAL)
                self.assertFalse(session.mentor_panel.should_shake)
                self.assertEqual(session.mentor_panel.content(LANG_EN)[:2], session.engine.definition.pretest_mentor)


if __name__ == "__main__":
    unittest.main()
