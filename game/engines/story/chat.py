"""NekoSlack: quem escreve, em que canal, e como as mensagens viram linhas na tela.

No save, cada mensagem é uma lista simples `[id de quem escreveu, texto]`.
Spec: openspec/changes/add-nekoslack/proposal.md
"""

from dataclasses import dataclass

MEMBER_PLAYER = "me"


@dataclass(frozen=True)
class ChatMember:
    """Quem escreve no chat. `avatar` é o ícone definitivo; sem o arquivo, a tela desenha a inicial."""

    member_id: str
    name: str
    color: str
    avatar: str = ""


@dataclass(frozen=True)
class ChatRow:
    """Uma mensagem pronta para a tela. `is_first` é falso quando a mesma pessoa continua escrevendo."""

    member_id: str
    text: str
    is_first: bool
    is_mine: bool


def with_message(messages, member_id, text):
    """Nova lista com a mensagem no fim; a original não muda, e o rollback desfaz a troca."""
    return [*messages, [member_id, text]]


def chat_rows(messages):
    """Linhas da conversa, da mais antiga para a mais nova."""
    rows = []
    previous_id = None
    for member_id, text in messages:
        rows.append(ChatRow(member_id, text, member_id != previous_id, member_id == MEMBER_PLAYER))
        previous_id = member_id
    return tuple(rows)
