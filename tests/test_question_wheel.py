"""Roda de perguntas: ordem, limite de botões, marcas e montagem inválida."""

import copy
import itertools
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

from engines.story.question_wheel import MAX_VISIBLE_QUESTIONS, Question, QuestionWheel, with_asked

WHEEL_NAME = "lia_before_typing"
PYTHON, ANSWERS, STORE, SWAP, QUOTES = "python", "answers", "store", "swap", "quotes"
YARA, GOOD, LIA, CTRL_V = "yara", "good", "lia", "ctrl_v"


def question(question_id, *opens):
    return Question(question_id, f"{question_id}?", f"answer_{question_id}", opens)


def lia_wheel():
    """Mesma forma da maior roda do Cap. 1: 5 perguntas que abrem outras 4."""
    return QuestionWheel(
        question(PYTHON, ANSWERS),
        question(ANSWERS),
        question(STORE, SWAP, QUOTES),
        question(SWAP),
        question(QUOTES),
        question(YARA, GOOD),
        question(GOOD),
        question(LIA),
        question(CTRL_V),
    )


def shown_ids(wheel, asked_ids, hidden_ids=()):
    return [row.question.question_id for row in wheel.rows(asked_ids, hidden_ids)]


class TestQuestionWheel(unittest.TestCase):
    def test_starts_only_with_the_questions_nobody_opens(self):
        self.assertEqual(shown_ids(lia_wheel(), []), [PYTHON, STORE, YARA, LIA, CTRL_V])

    def test_opened_question_comes_right_below_and_the_asked_one_keeps_its_mark(self):
        rows = lia_wheel().rows([PYTHON], hidden_ids=[CTRL_V])
        self.assertEqual([row.question.question_id for row in rows], [PYTHON, ANSWERS, STORE, YARA, LIA])
        self.assertEqual([row.is_asked for row in rows], [True, False, False, False, False])

    def test_asked_questions_give_their_place_when_the_list_is_full(self):
        self.assertEqual(shown_ids(lia_wheel(), [PYTHON]), [ANSWERS, STORE, YARA, LIA, CTRL_V])

    def test_question_without_room_waits_and_then_appears(self):
        asked_ids = [PYTHON, STORE]
        self.assertNotIn(CTRL_V, shown_ids(lia_wheel(), asked_ids))
        self.assertIn(CTRL_V, shown_ids(lia_wheel(), [*asked_ids, ANSWERS]))

    def test_every_question_can_be_asked_in_any_order(self):
        wheel = lia_wheel()
        for positions in itertools.product((0, -1, 2), repeat=4):
            asked_ids = []
            for position in itertools.cycle(positions):
                fresh = [row for row in wheel.rows(asked_ids) if not row.is_asked]
                self.assertLessEqual(len(wheel.rows(asked_ids)), MAX_VISIBLE_QUESTIONS)
                if not fresh:
                    break
                asked_ids.append(fresh[position % len(fresh)].question.question_id)
            self.assertEqual(len(asked_ids), 9)

    def test_hidden_question_hides_what_it_would_open(self):
        self.assertEqual(shown_ids(lia_wheel(), [YARA], [YARA, CTRL_V]), [PYTHON, STORE, LIA])

    def test_finds_a_question_by_id(self):
        self.assertEqual(lia_wheel().question(SWAP).answer_label, "answer_swap")

    def test_rejects_broken_wheels(self):
        broken = {
            "id repetido": (question(LIA), question(LIA)),
            "abre o que não existe": (question(LIA, "ghost"),),
            "ciclo": (question(LIA), question(YARA, GOOD), question(GOOD, YARA)),
            "aberta por duas": (question(LIA, GOOD), question(YARA, GOOD), question(GOOD)),
        }
        for reason, questions in broken.items():
            with self.subTest(reason=reason), self.assertRaises(ValueError):
                QuestionWheel(*questions)


class TestAskedRecord(unittest.TestCase):
    def test_marks_once_without_changing_the_original(self):
        original = {WHEEL_NAME: [PYTHON]}
        before = copy.deepcopy(original)
        updated = with_asked(original, WHEEL_NAME, STORE)
        self.assertEqual(original, before)
        self.assertEqual(updated, {WHEEL_NAME: [PYTHON, STORE]})
        self.assertEqual(with_asked(updated, WHEEL_NAME, STORE), updated)

    def test_each_wheel_has_its_own_marks(self):
        self.assertEqual(with_asked({"other": [LIA]}, WHEEL_NAME, LIA), {"other": [LIA], WHEEL_NAME: [LIA]})


if __name__ == "__main__":
    unittest.main()
