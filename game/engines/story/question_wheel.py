"""Roda de perguntas: quais aparecem, em que ordem e quais já foram feitas.

O jogador pergunta quanto quiser e sai quando quiser. Só os ids das perguntas feitas vão para o save.
Spec: openspec/changes/add-question-wheel/proposal.md
"""

from dataclasses import dataclass

MAX_WHEEL_BUTTONS = 6
EXIT_BUTTONS = 1
MAX_VISIBLE_QUESTIONS = MAX_WHEEL_BUTTONS - EXIT_BUTTONS


@dataclass(frozen=True)
class Question:
    """Uma pergunta: o texto do botão, o label da resposta e os ids das perguntas que ela abre."""

    question_id: str
    caption: str
    answer_label: str
    opens: tuple = ()


@dataclass(frozen=True)
class WheelRow:
    """Um botão da roda, pronto para a tela."""

    question: Question
    is_asked: bool


class QuestionWheel:
    """Perguntas de uma conversa. Não guarda estado: recebe os ids já feitos."""

    def __init__(self, *questions):
        self._by_id = {question.question_id: question for question in questions}
        if len(self._by_id) != len(questions):
            raise ValueError("Duas perguntas com o mesmo id na roda.")
        opened_ids = [opened_id for question in questions for opened_id in question.opens]
        unknown_ids = sorted(set(opened_ids) - set(self._by_id))
        if unknown_ids:
            raise ValueError(f"A roda abre perguntas que não existem: {', '.join(unknown_ids)}")
        self._root_ids = tuple(question_id for question_id in self._by_id if question_id not in opened_ids)
        reachable_ids = [question.question_id for question in self._unlocked(self._root_ids, self._by_id, ())]
        if sorted(reachable_ids) != sorted(self._by_id):
            raise ValueError("Cada pergunta precisa ser aberta por um caminho só, sem ciclo.")

    def question(self, question_id):
        """A pergunta com esse id."""
        return self._by_id[question_id]

    def rows(self, asked_ids, hidden_ids=()):
        """Botões na ordem da tela, no limite de `MAX_VISIBLE_QUESTIONS`.

        Se não couber tudo, as perguntas já feitas cedem o lugar; o que ainda sobrar espera uma vaga.
        `hidden_ids` são as que dependem de uma escolha que o jogador não fez.
        """
        unlocked = self._unlocked(self._root_ids, asked_ids, hidden_ids)
        by_priority = sorted(unlocked, key=lambda question: question.question_id in asked_ids)
        visible = by_priority[:MAX_VISIBLE_QUESTIONS]
        return tuple(
            WheelRow(question, question.question_id in asked_ids) for question in unlocked if question in visible
        )

    def _unlocked(self, question_ids, asked_ids, hidden_ids):
        """Perguntas disponíveis, cada uma seguida das que ela abriu."""
        unlocked = []
        for question_id in question_ids:
            if question_id in hidden_ids:
                continue
            question = self._by_id[question_id]
            unlocked.append(question)
            if question_id in asked_ids:
                unlocked += self._unlocked(question.opens, asked_ids, hidden_ids)
        return unlocked


def with_asked(asked_by_wheel, wheel_name, question_id):
    """Novo registro com a pergunta marcada; o original não muda, e o rollback desfaz a troca."""
    asked_ids = asked_by_wheel.get(wheel_name, [])
    if question_id in asked_ids:
        return asked_by_wheel
    return {**asked_by_wheel, wheel_name: [*asked_ids, question_id]}
