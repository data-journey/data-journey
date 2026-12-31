"""Cartão de Missão + enunciado de 3 linhas: o que o jogador lê antes do 1º Testar."""

import copy
import dataclasses
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.fix_functions.rules import FUNCTION_ORDER, TEST_CASES
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.rules import ENTERED_YES
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, NO_HINT, SUPPORTED_LANGUAGES, resolve_localized
from engines.core.mission_briefing import NO_EXPECTED_COLUMN, build_mission_briefing, should_auto_open, with_seen
from engines.data.datasets import KEY_ITEM_NAME, KEY_RARITY, KEY_SELL_GOLD, RARITY_C
from engines.data.glossary import DEFAULT_GLOSSARY
from engines.registry import DEFAULT_REGISTRY
from engines.screenplay.ui_labels import ENTERED_LABELS

PROMPT_LINES = 3
RESULT_LINE = 1  # 2nd prompt line: "Resultado certo: ..."
CH00_C_ITEMS_TOTAL = 35


def _engines():
    return [DEFAULT_REGISTRY.get(challenge_id) for challenge_id in DEFAULT_REGISTRY.list_ids()]


class TestPrompts(unittest.TestCase):
    def test_every_prompt_has_three_lines_in_every_language(self):
        for engine in _engines():
            for language in SUPPORTED_LANGUAGES:
                with self.subTest(challenge=engine.definition.challenge_id, language=language):
                    self.assertEqual(len(engine.get_prompt(language).split("\n")), PROMPT_LINES)

    def test_filter_prompts_state_every_expected_action(self):
        for engine in _engines():
            if not isinstance(engine, BackpackFilterEngine):
                continue
            actions = {engine.variant.expected_action(item) for item in engine.items}
            for language in SUPPORTED_LANGUAGES:
                result_line = engine.get_prompt(language).split("\n")[RESULT_LINE]
                for action in actions:
                    with self.subTest(challenge=engine.definition.challenge_id, language=language, action=action):
                        self.assertIn(action, result_line)

    def test_fix_prompt_states_the_number_of_tests(self):
        engine = DEFAULT_REGISTRY.get(CHALLENGE_ID_FIX_FUNCTIONS)
        for language in SUPPORTED_LANGUAGES:
            with self.subTest(language=language):
                self.assertIn(str(len(TEST_CASES)), engine.get_prompt(language).split("\n")[RESULT_LINE])

    def test_loop_prompts_state_the_engine_total(self):
        for engine in _engines():
            if not isinstance(engine, LoopSumEngine):
                continue
            for language in SUPPORTED_LANGUAGES:
                with self.subTest(challenge=engine.definition.challenge_id, language=language):
                    self.assertIn(str(engine.expected_total), engine.get_prompt(language))


class TestMissionBriefing(unittest.TestCase):
    def test_every_challenge_has_a_card(self):
        for engine in _engines():
            for language in SUPPORTED_LANGUAGES:
                with self.subTest(challenge=engine.definition.challenge_id, language=language):
                    mission = build_mission_briefing(engine, language)
                    self.assertTrue(mission.situation and mission.concept and mission.example and mission.controls)
                    self.assertTrue(mission.expected_lines)
                    self.assertEqual(len(mission.rows), len(engine.items))

    def test_table_comes_from_the_engine_items(self):
        for engine in _engines():
            mission = build_mission_briefing(engine, LANG_PT_BR)
            for row, item in zip(mission.rows, engine.items, strict=True):
                self.assertEqual(
                    (row.item_name, row.rarity, row.sell_gold),
                    (item[KEY_ITEM_NAME], item[KEY_RARITY], item[KEY_SELL_GOLD]),
                )

    def test_expected_column_is_filled_or_absent(self):
        for engine in _engines():
            mission = build_mission_briefing(engine, LANG_EN)
            expected_values = {row.expected for row in mission.rows}
            with self.subTest(challenge=engine.definition.challenge_id):
                if mission.has_expected_column:
                    self.assertNotIn(NO_EXPECTED_COLUMN, expected_values)
                else:
                    self.assertLessEqual(expected_values, {NO_EXPECTED_COLUMN})

    def test_loop_card_marks_only_c_items_and_states_the_total(self):
        engine = DEFAULT_REGISTRY.get(CHALLENGE_ID_LOOP_SUM)
        mission = build_mission_briefing(engine, LANG_EN)
        yes_label = resolve_localized(ENTERED_LABELS[ENTERED_YES], LANG_EN)
        counted = [row.rarity for row in mission.rows if row.expected == yes_label]
        self.assertEqual(set(counted), {RARITY_C})
        self.assertEqual(engine.expected_total, CH00_C_ITEMS_TOTAL)
        self.assertIn(str(CH00_C_ITEMS_TOTAL), mission.expected_lines[0])

    def test_fix_card_sums_up_every_test_case_in_one_line_per_function(self):
        mission = build_mission_briefing(DEFAULT_REGISTRY.get(CHALLENGE_ID_FIX_FUNCTIONS), LANG_JA)
        self.assertEqual(len(mission.expected_lines), len(FUNCTION_ORDER))
        self.assertEqual(sum(line.count(": ") for line in mission.expected_lines), len(TEST_CASES))

    def test_card_notes_exist_in_the_notebook(self):
        for engine in _engines():
            note_id = engine.definition.briefing.note_id
            if note_id is None:
                continue
            with self.subTest(challenge=engine.definition.challenge_id):
                self.assertTrue(DEFAULT_GLOSSARY.has(note_id))

    def test_opening_the_card_changes_nothing_in_the_session(self):
        session = BackpackFilterSession()
        session.mission_briefing(LANG_PT_BR)
        self.assertEqual((session.attempts, session.max_hint_tier, session.last_result), (0, NO_HINT, None))

    def test_challenge_without_card_raises(self):
        engine = copy.copy(DEFAULT_REGISTRY.get(CHALLENGE_ID_CH00))
        engine.definition = dataclasses.replace(engine.definition, briefing=None)
        with self.assertRaises(ValueError):
            build_mission_briefing(engine)

    def test_card_is_built_once_per_language(self):
        session = BackpackFilterSession()
        self.assertIs(session.mission_briefing(LANG_JA), session.mission_briefing(LANG_JA))
        self.assertIsNot(session.mission_briefing(LANG_JA), session.mission_briefing(LANG_EN))


class TestAutoOpen(unittest.TestCase):
    def test_opens_only_the_first_time(self):
        self.assertTrue(should_auto_open(CHALLENGE_ID_LOOP_SUM, []))
        self.assertFalse(should_auto_open(CHALLENGE_ID_LOOP_SUM, [CHALLENGE_ID_CH00, CHALLENGE_ID_LOOP_SUM]))

    def test_with_seen_adds_once_and_returns_a_new_list(self):
        seen = [CHALLENGE_ID_CH00]
        updated = with_seen(seen, CHALLENGE_ID_LOOP_SUM)
        self.assertEqual(updated, [CHALLENGE_ID_CH00, CHALLENGE_ID_LOOP_SUM])
        self.assertEqual(seen, [CHALLENGE_ID_CH00])
        self.assertEqual(with_seen(updated, CHALLENGE_ID_LOOP_SUM), updated)


if __name__ == "__main__":
    unittest.main()
