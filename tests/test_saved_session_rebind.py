"""Session que saiu de um save: textos e respostas da versão atual, progresso do jogador preservado."""

import pickle
import sys
import unittest
from pathlib import Path

GAME_DIR = Path(__file__).resolve().parent.parent / "game"
if str(GAME_DIR) not in sys.path:
    sys.path.insert(0, str(GAME_DIR))

from engines.core.run_state import RunState
from engines.registry import (
    CHALLENGE_ID_CH00,
    CHALLENGE_ID_FIX_FUNCTIONS,
    CHALLENGE_ID_LOOP_SUM,
    DEFAULT_REGISTRY,
    TRAINING_CHALLENGE_IDS,
    create_challenge_session,
    resume_or_create_session,
)

REMOVED_OPTION = "option_from_an_old_version"


def _loaded(session):
    """A mesma Session depois de salvar e carregar."""
    return pickle.loads(pickle.dumps(session))


def _resume(session):
    return resume_or_create_session(session, session.engine.definition.challenge_id)


def _edit_first_line(session):
    """Troca a primeira linha editável por outra opção."""
    line_id = next(line.line_id for line in session.code_lines() if line.is_editable)
    token = next(option.token for option in session.line_options(line_id) if not option.is_current)
    session.choose_line_option(line_id, token)


class TestSavedSessionRebind(unittest.TestCase):
    def test_load_uses_the_current_engine_and_keeps_the_progress(self):
        for challenge_id in TRAINING_CHALLENGE_IDS:
            with self.subTest(challenge=challenge_id):
                session = create_challenge_session(challenge_id)
                _edit_first_line(session)
                session.request_hint()
                session.run_tests()
                resumed = _resume(_loaded(session))
                self.assertIs(resumed.engine, DEFAULT_REGISTRY.get(challenge_id))
                self.assertEqual(resumed.current_submission(), session.current_submission())
                self.assertEqual(resumed.last_result, session.last_result)
                progress = (resumed.max_hint_tier, resumed.attempts, resumed.failed_attempts, resumed.run_state)
                self.assertEqual(progress, (1, session.attempts, session.failed_attempts, session.run_state))

    def test_untested_edit_stays_untested(self):
        session = create_challenge_session(CHALLENGE_ID_LOOP_SUM)
        session.run_tests()
        _edit_first_line(session)
        self.assertIs(_resume(_loaded(session)).run_state, RunState.STALE)

    def test_draft_with_a_removed_option_goes_back_to_the_starter(self):
        filter_session = create_challenge_session(CHALLENGE_ID_CH00)
        filter_session.rules[0]["condition"] = REMOVED_OPTION
        loop_session = create_challenge_session(CHALLENGE_ID_LOOP_SUM)
        loop_session.draft[next(iter(loop_session.draft))] = REMOVED_OPTION
        fix_session = create_challenge_session(CHALLENGE_ID_FIX_FUNCTIONS)
        fix_session.choices[next(iter(fix_session.choices))] = REMOVED_OPTION
        for session in (filter_session, loop_session, fix_session):
            with self.subTest(challenge=session.engine.definition.challenge_id):
                session.max_hint_tier = 2
                session.failed_attempts = 3
                resumed = _resume(_loaded(session))
                self.assertEqual(resumed.current_submission(), resumed.engine.default_submission())
                self.assertEqual((resumed.max_hint_tier, resumed.failed_attempts), (2, 3))
                self.assertTrue(resumed.code_lines())

    def test_shorter_walkthrough_closes_a_step_that_no_longer_exists(self):
        walkthrough = create_challenge_session(CHALLENGE_ID_CH00).walkthrough
        walkthrough.step = walkthrough.total - 1
        walkthrough.replace_steps(walkthrough.steps[:1])
        self.assertFalse(walkthrough.is_showing)


if __name__ == "__main__":
    unittest.main()
