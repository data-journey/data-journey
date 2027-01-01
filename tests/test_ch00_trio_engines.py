"""Unit tests for Chapter 0 challenges 2 and 3 and their shared helpers.

Covers `item_code`, `code_display`, `LoopSumEngine`/`LoopSumSession` and
`FixFunctionsEngine`/`FixFunctionsSession` against the scenarios of
`openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/spec.md`.
"""

import itertools
import os
import re
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.content import CH00_DEFINITION
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.fix_functions.content import FIX_FUNCTIONS_DEFINITION
from engines.challenges.fix_functions.engine import FixFunctionsEngine
from engines.challenges.fix_functions.rules import (
    BUG_LINES,
    CORRECT_CHOICES,
    ERR_COUNT_ADDS_GOLD,
    ERR_COUNTS_NON_SSR,
    ERR_INVALID_CHOICES,
    ERR_WRONG_RARITY_SR,
    LINE_COUNT_CONDITION,
    LINE_COUNT_STEP,
    LINE_OPTIONS,
    LINE_ORDER,
    LINE_SELL_CONDITION,
    LINE_SELL_RETURN,
    NONE_TEXT,
    STEP_ADD_GOLD,
)
from engines.challenges.fix_functions.rules import ERROR_MENTOR_DISPATCH as FIX_ERROR_MENTORS
from engines.challenges.fix_functions.session import FixFunctionsSession
from engines.challenges.loop_sum.content import LOOP_SUM_DEFINITION
from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.rules import (
    CORRECT_DRAFT,
    ERR_ACCUMULATOR_RESET,
    ERR_COUNTS_INSTEAD_OF_SUM,
    ERR_INVALID_DRAFT,
    ERR_TOTAL_OVERWRITTEN,
    OP_ADD_ONE,
    OP_ASSIGN_GOLD,
    SLOT_CONDITION,
    SLOT_IDS,
    SLOT_OPERATION,
    SLOT_OPTIONS,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
    simulate_sell_total,
)
from engines.challenges.loop_sum.rules import ERROR_MENTOR_DISPATCH as LOOP_ERROR_MENTORS
from engines.challenges.loop_sum.session import LoopSumSession
from engines.challenges.shared.code_display import (
    CodeColors,
    code_spans,
    escape_renpy_text,
    highlight_code_line,
    inline_code_markup,
)
from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SR,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
    items_by_ids,
    matches,
)
from engines.core.contracts import (
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    MAX_HINT_TIER,
    PENDING_MARK,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    STATUS_SKIPPED,
)
from engines.core.mentors import EXPR_BLUSH, EXPR_HAPPY, MENTOR_LIA, MENTOR_YARA
from engines.data.datasets import KEY_ITEM_ID, KEY_RARITY
from engines.progression.services.mastery import RANK_A, RANK_B, RANK_S
from engines.registry import (
    DEFAULT_REGISTRY,
    SCREEN_CODE_FIX,
    SCREEN_LOGIC_BLOCKS,
    SCREEN_LOOP_BLOCKS,
    screen_for_challenge,
)

EXPECTED_SELL_TOTAL = 35
STARTER_TRACE_TOTALS = [10, 25, 250, 900, 0]
RESET_ONLY_TRACE_TOTALS = [10, 25, 0, 0, 0]
CORRECT_TRACE_TOTALS = [10, 35, 35, 35, 35]
CASE_COUNT = 6
CODE_LINE_COUNT_LOOP = 6
CODE_LINE_COUNT_FIX = 13
MAX_CODE_LINE_CHARS = 44
MAX_TITLE_CHARS = 28
S_RANK_FAILED_TESTS_LIMIT = 5
CODE_COLORS = CodeColors("#keyword", "#string", "#function", "#number", "#comment")
MONO_FONT = "mono.ttf"
ALL_LANGUAGES = (LANG_PT_BR, LANG_EN, LANG_JA)
FULL_BACKPACK_ITEM_COUNT = 5
UNKNOWN_TOKEN = "NOT_A_TOKEN"


def _totals(result):
    return [row.actual_total for row in result.rows_preview]


def _loop_draft(**overrides):
    draft = dict(CORRECT_DRAFT)
    draft.update(overrides)
    return draft


def _fix_choices(**overrides):
    choices = dict(CORRECT_CHOICES)
    choices.update(overrides)
    return choices


class TestItemCode(unittest.TestCase):
    def test_conditions_match_rarity(self):
        common, ssr = {KEY_RARITY: "C"}, {KEY_RARITY: "SSR"}
        self.assertTrue(matches(COND_RARITY_C, common))
        self.assertFalse(matches(COND_RARITY_C, ssr))
        self.assertTrue(matches(COND_RARITY_SSR, ssr))
        self.assertTrue(matches(COND_NOT_SSR, common))
        self.assertFalse(matches(COND_NOT_SSR, ssr))

    def test_items_by_ids_keeps_requested_order(self):
        items = LoopSumEngine().items
        picked = items_by_ids(items, (401, 101))
        self.assertEqual([item[KEY_ITEM_ID] for item in picked], [401, 101])
        self.assertEqual(items_by_ids(items, ()), [])


class TestCodeDisplay(unittest.TestCase):
    def test_escape_brackets_and_braces(self):
        self.assertEqual(escape_renpy_text('item["rarity"] {x}'), 'item[["rarity"] {{x}')

    def test_highlight_paints_each_kind_of_token(self):
        line = highlight_code_line('def count_ssr(items): return 1 + "if 2"', CODE_COLORS)
        self.assertIn("{color=#keyword}def{/color} {color=#function}count_ssr{/color}(items)", line)
        self.assertIn("{color=#keyword}return{/color} {color=#number}1{/color}", line)
        self.assertIn('{color=#string}"if 2"{/color}', line)

    def test_keyword_before_parenthesis_is_not_a_function(self):
        self.assertIn("{color=#keyword}in{/color} (", highlight_code_line('rarity in ("R", "SR")', CODE_COLORS))
        self.assertIn("{color=#keyword}if{/color}(", highlight_code_line("if(items)", CODE_COLORS))

    def test_a_comment_has_one_color(self):
        note = "# local_time.py: def local_hour(hour): return 1"
        self.assertEqual(highlight_code_line(note, CODE_COLORS), f"{{color=#comment}}{note}{{/color}}")
        self.assertEqual(highlight_code_line('"#1"', CODE_COLORS), '{color=#string}"#1"{/color}')

    def test_single_quotes_keep_the_json_in_one_color(self):
        source = """text = '[{"id": 7}]'"""
        self.assertIn("""{color=#string}'[[{{"id": 7}]'{/color}""", highlight_code_line(source, CODE_COLORS))

    def test_import_and_with_lines_paint_their_keywords(self):
        for source, keywords in (("from a import b", ("from", "import")), ('with open("a") as file:', ("with", "as"))):
            for keyword in keywords:
                self.assertIn(f"{{color=#keyword}}{keyword}{{/color}}", highlight_code_line(source, CODE_COLORS))

    def test_highlight_escapes_subscript(self):
        line = highlight_code_line('item["sell_gold"]', CODE_COLORS)
        self.assertIn('item[[{color=#string}"sell_gold"{/color}]', line)

    def test_symbols_stay_with_their_neighbours_at_a_line_break(self):
        self.assertEqual(inline_code_markup("C → SELL (10 + 25)", MONO_FONT), "C\u00a0→\u00a0SELL (10\u00a0+\u00a025)")

    def test_inline_code_uses_mono_font_without_backticks(self):
        self.assertEqual(code_spans("{i}use `print`{/i}", "m.ttf"), "{i}use {font=m.ttf}print{/font}{/i}")
        rendered = inline_code_markup('Use `item["rarity"]` here', MONO_FONT)
        self.assertEqual(rendered, 'Use {font=mono.ttf}item[["rarity"]{/font} here')


class TestLoopSumEngine(unittest.TestCase):
    def setUp(self):
        self.engine = LoopSumEngine()

    def test_expected_total_is_35(self):
        self.assertEqual(self.engine.expected_total, EXPECTED_SELL_TOTAL)

    def test_starter_draft_trace_and_main_error(self):
        result = self.engine.evaluate(self.engine.default_submission())
        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, ERR_SUMS_KEPT_ITEMS)
        self.assertEqual(_totals(result), STARTER_TRACE_TOTALS)

    def test_only_accumulator_bug_resets_each_item(self):
        result = self.engine.evaluate(_loop_draft(**{SLOT_TOTAL_INIT: POSITION_INSIDE_LOOP}))
        self.assertEqual(result.error_code, ERR_ACCUMULATOR_RESET)
        self.assertEqual(_totals(result), RESET_ONLY_TRACE_TOTALS)

    def test_correct_draft_passes_with_s_and_accumulating_trace(self):
        result = self.engine.evaluate(dict(CORRECT_DRAFT))
        self.assertTrue(result.passed)
        self.assertEqual(result.mastery_rank, RANK_S)
        self.assertEqual(result.mentor_id, MENTOR_YARA)
        self.assertEqual(result.mentor_expression, EXPR_BLUSH)
        self.assertEqual(_totals(result), CORRECT_TRACE_TOTALS)
        self.assertTrue(all(row.status == STATUS_PASS for row in result.rows_preview))

    def test_pass_with_cheat_sheet_is_rank_b(self):
        result = self.engine.evaluate(dict(CORRECT_DRAFT), max_hint_tier=MAX_HINT_TIER)
        self.assertEqual(result.mastery_rank, RANK_B)
        self.assertEqual(result.mentor_expression, EXPR_HAPPY)

    def test_single_wrong_slot_errors(self):
        cases = {
            ERR_RETURN_INSIDE_LOOP: {SLOT_RETURN: POSITION_INSIDE_LOOP},
            ERR_SUMS_SSR: {SLOT_CONDITION: COND_RARITY_SSR},
            ERR_SUMS_KEPT_ITEMS: {SLOT_CONDITION: COND_NOT_SSR},
            ERR_TOTAL_OVERWRITTEN: {SLOT_OPERATION: OP_ASSIGN_GOLD},
            ERR_COUNTS_INSTEAD_OF_SUM: {SLOT_OPERATION: OP_ADD_ONE},
        }
        for error_code, overrides in cases.items():
            with self.subTest(error_code=error_code):
                self.assertEqual(self.engine.evaluate(_loop_draft(**overrides)).error_code, error_code)

    def test_return_inside_loop_skips_remaining_items(self):
        draft = _loop_draft(**{SLOT_RETURN: POSITION_INSIDE_LOOP})
        result = self.engine.evaluate(draft)
        statuses = [row.status for row in result.rows_preview]
        self.assertEqual(statuses[1:], [STATUS_SKIPPED] * (FULL_BACKPACK_ITEM_COUNT - 1))
        self.assertEqual(simulate_sell_total(draft, self.engine.items)[1], 10)

    def test_return_priority_beats_other_errors(self):
        draft = {
            SLOT_TOTAL_INIT: POSITION_INSIDE_LOOP,
            SLOT_CONDITION: COND_RARITY_SSR,
            SLOT_OPERATION: OP_ADD_ONE,
            SLOT_RETURN: POSITION_INSIDE_LOOP,
        }
        self.assertEqual(self.engine.evaluate(draft).error_code, ERR_RETURN_INSIDE_LOOP)

    def test_only_one_combination_passes(self):
        passing = [
            combo
            for combo in itertools.product(*(SLOT_OPTIONS[slot] for slot in SLOT_IDS))
            if self.engine.evaluate(dict(zip(SLOT_IDS, combo, strict=True))).passed
        ]
        self.assertEqual(passing, [tuple(CORRECT_DRAFT[slot] for slot in SLOT_IDS)])

    def test_invalid_drafts(self):
        for draft in (None, [], {}, _loop_draft(**{SLOT_OPERATION: "total -= 1"})):
            with self.subTest(draft=draft):
                result = self.engine.evaluate(draft)
                self.assertFalse(result.passed)
                self.assertEqual(result.error_code, ERR_INVALID_DRAFT)

    def test_feedback_localized(self):
        for language in ALL_LANGUAGES:
            with self.subTest(language=language):
                self.assertTrue(self.engine.evaluate(self.engine.default_submission(), language).feedback_message)

    def test_definition_contract(self):
        definition = LOOP_SUM_DEFINITION
        self.assertFalse(definition.awards_affinity)
        self.assertEqual(definition.effective_reward_mentors, ())
        self.assertEqual((definition.sequence_index, definition.sequence_total), (2, 3))
        self.assertEqual(definition.max_failed_tests_for_s, S_RANK_FAILED_TESTS_LIMIT)
        self.assertEqual(definition.mentor_id, MENTOR_LIA)
        for language in ALL_LANGUAGES:
            self.assertLessEqual(len(definition.title[language]), MAX_TITLE_CHARS)


class TestLoopSumSession(unittest.TestCase):
    def setUp(self):
        self.session = LoopSumSession()

    def test_pending_rows_before_first_test(self):
        rows = self.session.results.rows()
        self.assertEqual(len(rows), FULL_BACKPACK_ITEM_COUNT)
        self.assertTrue(all(row.status == STATUS_PENDING for row in rows))
        self.assertEqual(self.session.total_summary().status, STATUS_PENDING)
        self.assertFalse(self.session.can_complete)

    def test_choosing_an_option_marks_dirty_and_ignores_unknown(self):
        self.session.run_tests()
        self.session.choose_line_option(SLOT_CONDITION, COND_NOT_SSR)
        self.assertFalse(self.session.has_untested_edits)
        self.session.choose_line_option("unknown", COND_RARITY_C)
        self.session.choose_line_option(SLOT_CONDITION, "not-an-option")
        self.assertFalse(self.session.has_untested_edits)
        self.session.choose_line_option(SLOT_CONDITION, COND_RARITY_C)
        self.assertEqual(self.session.draft[SLOT_CONDITION], COND_RARITY_C)
        self.assertTrue(self.session.has_untested_edits)

    def test_fix_and_complete_flow(self):
        self.session.run_tests()
        self.assertEqual(self.session.total_summary().actual, 0)
        self.session.draft = dict(CORRECT_DRAFT)
        self.session.run_tests()
        summary = self.session.total_summary()
        self.assertEqual((summary.actual, summary.status), (EXPECTED_SELL_TOTAL, STATUS_PASS))
        self.assertTrue(self.session.can_complete)

    def test_code_lines_follow_the_draft(self):
        for init_position, init_line_no in ((POSITION_INSIDE_LOOP, 3), (POSITION_BEFORE_LOOP, 2)):
            self.session.draft[SLOT_TOTAL_INIT] = init_position
            lines = self.session.code_lines()
            self.assertEqual([line.line_no for line in lines], list(range(1, CODE_LINE_COUNT_LOOP + 1)))
            self.assertTrue(all(len(line.code) <= MAX_CODE_LINE_CHARS for line in lines))
            init_line = next(line for line in lines if line.line_id == SLOT_TOTAL_INIT)
            self.assertEqual(init_line.line_no, init_line_no)
            self.assertEqual(init_line.is_edited, init_position == POSITION_BEFORE_LOOP)

    def test_every_draft_is_valid_python(self):
        for combo in itertools.product(*(SLOT_OPTIONS[slot] for slot in SLOT_IDS)):
            self.session.draft = dict(zip(SLOT_IDS, combo, strict=True))
            compile("\n".join(line.code for line in self.session.code_lines()), "sell_total.py", "exec")

    def test_flag_only_main_error_slot_until_edit(self):
        self.session.run_tests()
        self.assertTrue(self.session.is_flagged_slot(SLOT_CONDITION))
        self.assertFalse(self.session.is_flagged_slot(SLOT_TOTAL_INIT))
        self.session.choose_line_option(SLOT_OPERATION, OP_ADD_ONE)
        self.assertFalse(self.session.is_flagged_slot(SLOT_CONDITION))

    def test_hint_target_only_on_cheat_sheet(self):
        self.assertIsNone(self.session.hint_target_slot_id)
        for _ in range(MAX_HINT_TIER):
            self.session.request_hint()
        self.assertEqual(self.session.hint_target_slot_id, SLOT_CONDITION)

    def test_position_options_have_localized_labels(self):
        for language in ALL_LANGUAGES:
            self.assertTrue(all(option.label for option in self.session.line_options(SLOT_RETURN, language)))
        self.assertTrue(all(option.label is None for option in self.session.line_options(SLOT_OPERATION)))

    def test_more_than_five_failed_tests_caps_rank_at_a(self):
        for _ in range(S_RANK_FAILED_TESTS_LIMIT + 1):
            self.session.run_tests()
        self.session.draft = dict(CORRECT_DRAFT)
        self.assertEqual(self.session.run_tests().mastery_rank, RANK_A)

    def test_five_failed_tests_still_allow_s(self):
        for _ in range(S_RANK_FAILED_TESTS_LIMIT):
            self.session.run_tests()
        self.session.draft = dict(CORRECT_DRAFT)
        self.assertEqual(self.session.run_tests().mastery_rank, RANK_S)

    def test_reset_restores_starter(self):
        self.session.draft = dict(CORRECT_DRAFT)
        self.session.run_tests()
        self.session.reset_draft()
        self.assertEqual(self.session.draft, LoopSumEngine().default_submission())
        self.assertIsNone(self.session.last_total)


class TestFixFunctionsEngine(unittest.TestCase):
    def setUp(self):
        self.engine = FixFunctionsEngine()

    def _rows(self, choices):
        return self.engine.evaluate(choices).rows_preview

    def test_original_code_has_lucky_green_and_none(self):
        result = self.engine.evaluate(self.engine.default_submission())
        self.assertEqual(result.error_code, ERR_WRONG_RARITY_SR)
        actuals = [row.actual for row in result.rows_preview]
        statuses = [row.status for row in result.rows_preview]
        self.assertEqual(actuals, [1, 1, 0, 10, 0, None])
        self.assertEqual(statuses, [STATUS_PASS, STATUS_FAIL, STATUS_PASS, STATUS_FAIL, STATUS_PASS, STATUS_FAIL])

    def test_correct_choices_pass_all_six(self):
        result = self.engine.evaluate(dict(CORRECT_CHOICES))
        self.assertTrue(result.passed)
        self.assertEqual(len(result.rows_preview), CASE_COUNT)
        self.assertEqual([row.expected for row in result.rows_preview], [1, 0, 0, EXPECTED_SELL_TOTAL, 0, 0])
        self.assertEqual((result.mentor_id, result.mastery_rank), (MENTOR_LIA, RANK_S))

    def test_reaction_matches_what_the_results_show(self):
        """The mentor only blames what the Got column shows (e.g. "adding the SSR" needs the sword's gold there)."""
        sword_gold, kept_gold = 5000, 1150
        for combo in itertools.product(*(LINE_OPTIONS[line_id] for line_id in LINE_ORDER)):
            result = self.engine.evaluate(dict(zip(LINE_ORDER, combo, strict=True)))
            _, _, _, full_total, rare_total, empty_total = (row.actual for row in result.rows_preview)
            with self.subTest(combo=combo):
                if result.error_code == ERR_SUMS_SSR:
                    self.assertEqual((full_total, rare_total), (sword_gold, sword_gold))
                if result.error_code == ERR_SUMS_KEPT_ITEMS:
                    self.assertEqual(rare_total, kept_gold)
                if result.error_code == ERR_RETURN_INSIDE_LOOP:
                    self.assertIsNone(empty_total)

    def test_errors_follow_priority_order(self):
        cases = {
            ERR_COUNTS_NON_SSR: {LINE_COUNT_CONDITION: COND_NOT_SSR},
            ERR_COUNT_ADDS_GOLD: {LINE_COUNT_STEP: STEP_ADD_GOLD},
            ERR_SUMS_SSR: {LINE_SELL_CONDITION: COND_RARITY_SSR},
            ERR_SUMS_KEPT_ITEMS: {LINE_SELL_CONDITION: COND_NOT_SSR},
            ERR_RETURN_INSIDE_LOOP: {LINE_SELL_RETURN: POSITION_INSIDE_LOOP},
        }
        for error_code, overrides in cases.items():
            with self.subTest(error_code=error_code):
                self.assertEqual(self.engine.evaluate(_fix_choices(**overrides)).error_code, error_code)
        both = _fix_choices(**{LINE_COUNT_STEP: STEP_ADD_GOLD, LINE_SELL_RETURN: POSITION_INSIDE_LOOP})
        self.assertEqual(self.engine.evaluate(both).error_code, ERR_COUNT_ADDS_GOLD)

    def test_only_one_combination_passes(self):
        passing = [
            combo
            for combo in itertools.product(*(LINE_OPTIONS[line_id] for line_id in LINE_ORDER))
            if self.engine.evaluate(dict(zip(LINE_ORDER, combo, strict=True))).passed
        ]
        self.assertEqual(passing, [tuple(CORRECT_CHOICES[line_id] for line_id in LINE_ORDER)])

    def test_bug_lines_are_the_two_originally_wrong(self):
        self.assertEqual(BUG_LINES, (LINE_COUNT_CONDITION, LINE_SELL_RETURN))

    def test_invalid_choices(self):
        invalid_choices = (
            None,
            {},
            _fix_choices(**{LINE_COUNT_STEP: 9}),
            _fix_choices(**{LINE_COUNT_STEP: UNKNOWN_TOKEN}),
        )
        for choices in invalid_choices:
            with self.subTest(choices=choices):
                self.assertEqual(self.engine.evaluate(choices).error_code, ERR_INVALID_CHOICES)

    def test_definition_contract(self):
        definition = FIX_FUNCTIONS_DEFINITION
        self.assertFalse(definition.awards_affinity)
        self.assertEqual((definition.sequence_index, definition.sequence_total), (3, 3))
        self.assertEqual(definition.max_failed_tests_for_s, S_RANK_FAILED_TESTS_LIMIT)
        for language in ALL_LANGUAGES:
            self.assertLessEqual(len(definition.title[language]), MAX_TITLE_CHARS)
            self.assertTrue(self.engine.evaluate(self.engine.default_submission(), language).feedback_message)


class TestFixFunctionsSession(unittest.TestCase):
    def setUp(self):
        self.session = FixFunctionsSession()

    def test_code_lines_layout(self):
        lines = self.session.code_lines()
        self.assertEqual(len(lines), CODE_LINE_COUNT_FIX)
        self.assertEqual(sum(1 for line in lines if not line.code), 1)
        self.assertEqual([line.line_no for line in lines], list(range(1, CODE_LINE_COUNT_FIX + 1)))
        self.assertEqual(sum(1 for line in lines if line.is_editable), len(LINE_ORDER))
        self.assertTrue(all(len(line.code) <= MAX_CODE_LINE_CHARS for line in lines))

    def test_picker_toggle_choose_and_dirty(self):
        self.session.run_tests()
        self.session.toggle_line_picker(LINE_COUNT_CONDITION)
        self.assertEqual(self.session.open_line_id, LINE_COUNT_CONDITION)
        self.assertEqual(self.session.open_line_index, 3)
        self.session.choose_line_option(LINE_COUNT_CONDITION, COND_RARITY_SR)
        self.assertIsNone(self.session.open_line_id)
        self.assertFalse(self.session.has_untested_edits)
        self.session.choose_line_option(LINE_COUNT_CONDITION, COND_RARITY_SSR)
        self.assertTrue(self.session.has_untested_edits)
        self.assertEqual(self.session.edited_count, 1)
        self.session.toggle_line_picker("not-a-line")
        self.assertIsNone(self.session.open_line_id)

    def test_line_options_mark_current_original_and_labels(self):
        options = self.session.line_options(LINE_SELL_RETURN, LANG_EN)
        self.assertTrue(options[0].is_current and options[0].is_original)
        self.assertEqual(options[1].label, "after the for")
        self.assertIsNone(self.session.line_options(LINE_COUNT_STEP)[0].label)

    def test_group_counter_is_cleared_by_an_untested_edit(self):
        self.session.run_tests()
        self.assertTrue(all(group.passed_text.isdigit() for group in self.session.test_groups()))
        other = next(option for option in self.session.line_options(LINE_SELL_RETURN) if not option.is_current)
        self.session.choose_line_option(LINE_SELL_RETURN, other.token)
        for group in self.session.test_groups():
            self.assertEqual((group.passed_text, group.is_done), (PENDING_MARK, False))

    def test_test_groups_pending_then_none_shown(self):
        groups = self.session.test_groups()
        self.assertEqual([group.total for group in groups], [3, 3])
        self.assertEqual(groups[1].cases[2].actual_text, PENDING_MARK)
        self.session.run_tests()
        groups = self.session.test_groups(LANG_PT_BR)
        empty_case = groups[1].cases[2]
        self.assertEqual(empty_case.actual_text, NONE_TEXT)
        self.assertTrue(empty_case.actual_is_error)
        self.assertEqual([group.passed for group in groups], [2, 1])

    def test_hint_two_reveals_bug_lines(self):
        self.assertEqual(self.session.hint_line_ids, ())
        self.session.request_hint()
        self.session.request_hint()
        self.assertEqual(self.session.hint_line_ids, BUG_LINES)

    def test_fix_and_complete(self):
        self.session.run_tests()
        self.session.choose_line_option(LINE_COUNT_CONDITION, COND_RARITY_SSR)
        self.session.choose_line_option(LINE_SELL_RETURN, POSITION_AFTER_LOOP)
        result = self.session.run_tests()
        self.assertTrue(result.passed)
        self.assertTrue(self.session.can_complete)
        self.assertEqual(self.session.sequence_position, (3, 3))
        self.session.reset_draft()
        self.assertEqual(self.session.edited_count, 0)


PLACEHOLDER_IMAGES_PATH = os.path.join(GAME_DIR, "images", "placeholders.rpy")
IMAGE_DECLARATION = re.compile(r"^image (\w+) (\w+) =", re.MULTILINE)


ERROR_MENTORS_BY_SESSION = {LoopSumSession: LOOP_ERROR_MENTORS, FixFunctionsSession: FIX_ERROR_MENTORS}


def _declared_sprites():
    with open(PLACEHOLDER_IMAGES_PATH, encoding="utf-8") as handle:
        return set(IMAGE_DECLARATION.findall(handle.read()))


def _used_sprites(session):
    """Every (mentor, expression) a session can show: pretest, the 3 hints and each diagnostic."""
    used = {session.engine.definition.pretest_mentor}
    used.update(session.hint_mentor(tier) for tier in range(1, MAX_HINT_TIER + 1))
    used.update(ERROR_MENTORS_BY_SESSION[type(session)].values())
    return used


class TestMentorSprites(unittest.TestCase):
    def test_every_mentor_expression_has_a_sprite(self):
        declared = _declared_sprites()
        for session in (LoopSumSession(), FixFunctionsSession()):
            with self.subTest(session=type(session).__name__):
                self.assertLessEqual(_used_sprites(session), declared)
        passing_loop = LoopSumEngine().evaluate(dict(CORRECT_DRAFT), max_hint_tier=MAX_HINT_TIER)
        self.assertIn((passing_loop.mentor_id, passing_loop.mentor_expression), declared)


class TestTrioRegistration(unittest.TestCase):
    def test_trio_registered_in_order_with_screens(self):
        definitions = [CH00_DEFINITION, LOOP_SUM_DEFINITION, FIX_FUNCTIONS_DEFINITION]
        for definition in definitions:
            self.assertTrue(DEFAULT_REGISTRY.has(definition.challenge_id))
        self.assertEqual([definition.sequence_index for definition in definitions], [1, 2, 3])
        screens = [screen_for_challenge(definition.challenge_id) for definition in definitions]
        self.assertEqual(screens, [SCREEN_LOGIC_BLOCKS, SCREEN_LOOP_BLOCKS, SCREEN_CODE_FIX])

    def test_positions_and_conditions_cover_spec(self):
        self.assertCountEqual(SLOT_OPTIONS[SLOT_TOTAL_INIT], (POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP))
        self.assertCountEqual(SLOT_OPTIONS[SLOT_RETURN], (POSITION_AFTER_LOOP, POSITION_INSIDE_LOOP))


if __name__ == "__main__":
    unittest.main()


class TestLiaWalkthrough(unittest.TestCase):
    """Lia's step-by-step reasoning: unlocked only after hint 3 plus a failed test, in all 3 challenges."""

    def _sessions(self):
        return (BackpackFilterSession(), LoopSumSession(), FixFunctionsSession())

    def _unlock(self, session):
        for _ in range(MAX_HINT_TIER):
            session.request_hint()
        session.reset_draft()
        session.run_tests()

    def test_locked_until_final_hint_and_a_failed_test(self):
        for session in self._sessions():
            session.run_tests()
            self.assertFalse(session.walkthrough.is_unlocked)
            for _ in range(MAX_HINT_TIER):
                session.request_hint()
            self.assertFalse(session.walkthrough.is_unlocked)
            session.open_walkthrough()
            self.assertFalse(session.walkthrough.is_showing)
            session.run_tests()
            self.assertTrue(session.walkthrough.is_unlocked)

    def test_steps_are_localized_and_lia_explains(self):
        for definition in (CH00_DEFINITION, LOOP_SUM_DEFINITION, FIX_FUNCTIONS_DEFINITION):
            self.assertGreaterEqual(len(definition.walkthrough), MAX_HINT_TIER)
            for _focus, text in definition.walkthrough:
                self.assertEqual(set(text), {LANG_PT_BR, LANG_EN, LANG_JA})
        for session in self._sessions():
            self._unlock(session)
            session.open_walkthrough()
            mentor_id, _expression, message = session.mentor_panel.content(LANG_EN)
            self.assertEqual(mentor_id, MENTOR_LIA)
            self.assertEqual(message, session.engine.definition.walkthrough[0][1][LANG_EN])

    def test_navigation_closes_after_last_step_and_keeps_rank(self):
        for session in self._sessions():
            self._unlock(session)
            hint_tier = session.max_hint_tier
            session.open_walkthrough()
            session.walkthrough.previous_step()
            self.assertEqual(session.walkthrough.step, 0)
            for _ in range(session.walkthrough.total):
                session.walkthrough.next_step()
            self.assertFalse(session.walkthrough.is_showing)
            self.assertEqual(session.max_hint_tier, hint_tier)

    def test_focus_drives_the_existing_highlights(self):
        loop_session = LoopSumSession()
        self._unlock(loop_session)
        loop_session.open_walkthrough()
        self.assertEqual(loop_session.hint_target_slot_id, LOOP_SUM_DEFINITION.walkthrough[0][0])
        fix_session = FixFunctionsSession()
        self._unlock(fix_session)
        fix_session.open_walkthrough()
        self.assertEqual(fix_session.hint_line_ids, ())
        fix_session.walkthrough.next_step()
        self.assertEqual(fix_session.hint_line_ids, (LINE_COUNT_CONDITION,))

    def test_hint_or_new_test_closes_walkthrough(self):
        session = LoopSumSession()
        self._unlock(session)
        session.open_walkthrough()
        session.request_hint()
        self.assertFalse(session.walkthrough.is_showing)
        session.open_walkthrough()
        session.run_tests()
        self.assertFalse(session.walkthrough.is_showing)
