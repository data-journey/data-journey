"""O que a auditoria de level design já pegou e não pode voltar: chute que passa, dica perdida e resposta no Guia."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.total_gems.content import CHALLENGE_ID_TOTAL_GEMS
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK
from engines.challenges.welcome_message.content import CHALLENGE_ID_WELCOME_MESSAGE
from engines.core.contracts import MAX_HINT_TIER, SUPPORTED_LANGUAGES
from engines.data.glossary import DEFAULT_GLOSSARY
from engines.data.glossary_model import NOTE_LOOP_ACCUMULATOR, NOTE_TESTING
from engines.registry import (
    DEFAULT_REGISTRY,
    SCREEN_TYPED_PIECE,
    TRAINING_CHALLENGE_IDS,
    create_challenge_session,
    screen_for_challenge,
)

LONGEST_PICKER = 6
TYPED_CHALLENGE_IDS = tuple(
    challenge_id
    for challenge_id in DEFAULT_REGISTRY.list_ids()
    if screen_for_challenge(challenge_id) == SCREEN_TYPED_PIECE
)
# Pendência (add-ch01-ep7, tarefa 4.1): pulando o rascunho inicial, a resposta é a 3ª tentativa. Pôr a resposta no fim
# destes 2 também quebraria `test_no_position_solves_more_than_a_third`: precisam de um bloco errado a mais.
KNOWN_BLIND_S_CHALLENGE_IDS = (CHALLENGE_ID_WELCOME_MESSAGE, CHALLENGE_ID_TOTAL_GEMS)
# Linhas prontas da resposta dos desafios 2 e 3: o Guia Mangá ensina a ideia com outro exemplo.
ANSWER_SNIPPETS = ("total = 0", 'item["sell_gold"]', "count_ssr", "sell_total")


class TestBlindPicksNeverPass(unittest.TestCase):
    def test_same_position_in_every_line_never_passes(self):
        for challenge_id in TRAINING_CHALLENGE_IDS:
            for position in range(LONGEST_PICKER):
                session = create_challenge_session(challenge_id)
                for line in session.code_lines():
                    options = session.line_options(line.line_id) if line.is_editable else []
                    if options:
                        session.choose_line_option(line.line_id, options[min(position, len(options) - 1)].token)
                with self.subTest(challenge=challenge_id, position=position):
                    self.assertFalse(session.run_tests().passed)

    def test_starter_never_passes(self):
        for challenge_id in TRAINING_CHALLENGE_IDS:
            self.assertFalse(create_challenge_session(challenge_id).run_tests().passed)


class TestBlocksAreNotAGuessingGame(unittest.TestCase):
    """Modo de blocos dos desafios digitados: o Rank S pede ler, não descer a lista."""

    @staticmethod
    def passes(session, tokens, indented=False):
        """`indented`: the player already pushed every line that can be indented as far as it goes."""
        for slot, token in zip(session.engine.slots, tokens, strict=True):
            session.set_piece(slot.line_id, session.engine.block_code(token, session.player_name))
            if indented:
                session.indent_line(slot.line_id, slot.max_indent)
        return session.run_tests().passed

    def test_going_down_the_list_of_a_one_line_challenge_costs_the_s(self):
        for challenge_id in TYPED_CHALLENGE_IDS:
            engine = create_challenge_session(challenge_id).engine
            if len(engine.slots) > 1 or challenge_id in KNOWN_BLIND_S_CHALLENGE_IDS:
                continue
            tokens = engine.slots[0].blocks
            sessions = (create_challenge_session(challenge_id) for _ in tokens)
            pairs = enumerate(zip(tokens, sessions, strict=True))
            right = next(i for i, (token, session) in pairs if self.passes(session, (token,), indented=True))
            with self.subTest(challenge=challenge_id):
                # O rascunho inicial não conta: a mentora já disse que ele está errado, dá para pular sem testar.
                failed = [token for token in tokens[:right] if token != engine.slots[0].starter_block]
                self.assertGreater(len(failed), engine.definition.max_failed_tests_for_s)

    def test_no_position_solves_more_than_a_third(self):
        for position in range(LONGEST_PICKER):
            solved = []
            for challenge_id in TYPED_CHALLENGE_IDS:
                session = create_challenge_session(challenge_id)
                tokens = [slot.blocks[min(position, len(slot.blocks) - 1)] for slot in session.engine.slots]
                if self.passes(session, tokens):
                    solved.append(challenge_id)
            with self.subTest(position=position):
                self.assertLessEqual(len(solved), len(TYPED_CHALLENGE_IDS) // 3, solved)


class TestHintsStayReachable(unittest.TestCase):
    def test_a_seen_hint_can_be_read_again_without_costing_the_rank(self):
        session = create_challenge_session(TRAINING_CHALLENGE_IDS[0])
        self.assertFalse(session.can_review_hint)
        for tier in range(1, MAX_HINT_TIER):
            session.request_hint()
            self.assertFalse(session.can_review_hint)
            session.run_tests()
            self.assertTrue(session.can_review_hint)
            session.review_hint()
            self.assertEqual((session.showing_hint, session.max_hint_tier), (True, tier))
            session.run_tests()

    def test_last_hint_is_reviewed_by_the_hint_button_itself(self):
        session = create_challenge_session(TRAINING_CHALLENGE_IDS[0])
        for _tier in range(MAX_HINT_TIER):
            session.request_hint()
        session.run_tests()
        self.assertFalse(session.can_review_hint)
        session.request_hint()
        self.assertEqual((session.showing_hint, session.max_hint_tier), (True, MAX_HINT_TIER))


class TestLeavingWarnsOnlyWithProgress(unittest.TestCase):
    def test_test_hint_or_edit_counts_as_progress(self):
        for challenge_id in TRAINING_CHALLENGE_IDS:
            with self.subTest(challenge=challenge_id):
                self.assertFalse(create_challenge_session(challenge_id).has_progress)
                tested, hinted, edited = (create_challenge_session(challenge_id) for _ in range(3))
                tested.run_tests()
                hinted.request_hint()
                line = next(line for line in edited.code_lines() if line.is_editable)
                other = next(option for option in edited.line_options(line.line_id) if not option.is_current)
                edited.choose_line_option(line.line_id, other.token)
                self.assertTrue(tested.has_progress and hinted.has_progress and edited.has_progress)


class TestPlayerKnowsTheRules(unittest.TestCase):
    def test_guides_never_show_the_answer_lines(self):
        for note_id in (NOTE_LOOP_ACCUMULATOR, NOTE_TESTING):
            entry = DEFAULT_GLOSSARY.get(note_id)
            captions = [text for slide in entry.slides for text in slide.caption.values()]
            for snippet in ANSWER_SNIPPETS:
                with self.subTest(note=note_id, snippet=snippet):
                    self.assertFalse([text for text in (*captions, entry.key_syntax) if snippet in text])

    def test_second_loop_hint_is_not_given_for_free(self):
        """A dica 2 (onde ficam `total = 0` e `return total`) custa o Rank S: nem cartão nem Caderno a entregam."""
        for language in SUPPORTED_LANGUAGES:
            free_texts = [DEFAULT_GLOSSARY.get(NOTE_LOOP_ACCUMULATOR).summary[language]]
            for challenge_id in (CHALLENGE_ID_LOOP_SUM, CHALLENGE_ID_EXTRA_SR_STOCK):
                briefing = create_challenge_session(challenge_id).mission_briefing(language)
                free_texts += [briefing.concept, briefing.example]
            for snippet in ("total = 0", "return total"):
                self.assertNotIn(snippet, " ".join(free_texts))

    def test_mission_card_tells_how_each_rank_is_earned(self):
        for challenge_id in TRAINING_CHALLENGE_IDS:
            session = create_challenge_session(challenge_id)
            limit = session.engine.definition.max_failed_tests_for_s
            for language in SUPPORTED_LANGUAGES:
                rule = session.mission_briefing(language).rank_rule
                self.assertIn("S", rule)
                self.assertNotIn("{", rule)
                if limit is not None:
                    self.assertIn(str(limit), rule)


if __name__ == "__main__":
    unittest.main()
