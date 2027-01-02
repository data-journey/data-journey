"""Apoio dos testes do Capítulo 2: o que todo desafio digitado precisa cumprir, escrito uma vez só."""

import pickle
from collections.abc import Mapping
from types import MappingProxyType

from engines.python_runner.runner import run_code


def tested(session_class, pieces):
    """Resultado do TESTAR com `pieces` nas linhas do jogador; um texto sozinho vale para desafio de uma linha."""
    session = session_class()
    written = (pieces,) if isinstance(pieces, str) else pieces
    for slot, piece in zip(session.engine.slots, written, strict=True):
        session.set_piece(slot.line_id, piece)
    return session.run_tests()


def failures_going_down_the_blocks(session_class):
    """Testes reprovados de quem escolhe a mesma posição em todas as listas; None se nenhuma posição passa."""
    engine = session_class().engine
    for position in range(max(len(slot.blocks) for slot in engine.slots)):
        tokens = (slot.blocks[min(position, len(slot.blocks) - 1)] for slot in engine.slots)
        if tested(session_class, tuple(engine.block_codes[token] for token in tokens)).passed:
            return position
    return None


class ChallengeChecks:
    """Cada classe filha diz a Session, as regras, as falas, as linhas, os erros e as respostas certas."""

    example_files: Mapping[str, str] = MappingProxyType({})

    def test_each_mistake_has_its_error(self):
        for pieces, error_code in self.cases:
            with self.subTest(pieces=pieces):
                self.assertEqual(tested(self.session_class, pieces).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _pieces, error_code in self.cases}, set(self.rules.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(self.rules.ERROR_MENTOR_DISPATCH), set(self.lines.feedback))

    def test_right_answers_pass(self):
        for pieces in self.right_answers:
            with self.subTest(pieces=pieces):
                self.assertTrue(tested(self.session_class, pieces).passed)

    def test_going_down_the_blocks_costs_the_s_or_never_passes(self):
        engine = self.session_class().engine
        failures = failures_going_down_the_blocks(self.session_class)
        if len(engine.slots) > 1:
            self.assertIsNone(failures)
        else:
            self.assertGreater(failures, engine.definition.max_failed_tests_for_s)

    def test_the_fields_are_the_lines_the_prompt_names(self):
        editable = [line.line_no for line in self.session_class().code_lines() if line.line_id]
        self.assertEqual(editable, self.line_numbers)

    def test_the_example_prints_what_it_says(self):
        """O que o exemplo promete vem nos comentários do fim; um `#` na primeira linha mostra o outro arquivo."""
        example = self.definition.briefing.example
        said = []
        for text in reversed(example.splitlines()):
            if not text.startswith("# "):
                break
            said.insert(0, text[2:])
        self.assertEqual(run_code(example, self.example_files).output, tuple(said))

    def test_the_session_survives_a_save(self):
        session = self.session_class()
        session.run_tests()
        self.assertEqual(pickle.loads(pickle.dumps(session)).file_label, session.file_label)
