"""Tempo livre: os lugares que o jogador escolhe e o Bond Event que espera convite em cada um.

Spec: openspec/changes/add-free-time/proposal.md
"""

from dataclasses import dataclass
from enum import Enum, auto

from engines.progression.services.bond import MAX_BOND_RANK

# Primeiro episódio em que o convite de cada Bond Event pode aparecer (openspec/specs/story-script/ch01.md)
BOND_INVITE_EPISODES = {
    "lia_bond_1": "ch01_ep4",
    "yara_bond_1": "ch01_ep9",
    "lia_bond_2": "ch02_ep9",
    "yara_bond_2": "ch02_ep9",
}
# Episódios sem convite: o tempo livre é de dia, a história emenda no seguinte (2.7) ou a noite já é com a Lia e a
# pizza (2.8). As cenas dos Bond Events são à noite ou no sábado, e o evento segue na fila.
NO_INVITE_EPISODES = frozenset(
    {"ch01_ep5", "ch01_ep7", "ch01_ep8", "ch02_ep1", "ch02_ep3", "ch02_ep5", "ch02_ep7", "ch02_ep8"}
)


@dataclass(frozen=True)
class FreeTimePlace:
    """Um cartão do tempo livre: o lugar, a mentora que está lá e o label da cena."""

    name: str
    mentor_id: str
    scene_label: str


def next_bond_event(mentor_id, available_events, completed_events):
    """O Bond Event mais antigo que a mentora ainda deve, ou None. A ordem de 1 a 5 nunca é pulada."""
    waiting = [
        event_id
        for event_id in available_events
        if event_id.startswith(f"{mentor_id}_bond_") and event_id not in completed_events
    ]
    return min(waiting, default=None)


def bond_invite(event_id, episode_id, episode_ids):
    """O próprio evento, se este episódio já pode fazer o convite; senão None.

    `episode_ids` traz os episódios na ordem da história. Evento sem data marcada não convida,
    e os episódios de `NO_INVITE_EPISODES` também não.
    """
    first_episode_id = BOND_INVITE_EPISODES.get(event_id)
    if first_episode_id is None or episode_id not in episode_ids or episode_id in NO_INVITE_EPISODES:
        return None
    return event_id if has_reached(first_episode_id, episode_id, episode_ids) else None


def has_reached(target_id, episode_id, episode_ids):
    """True se a história já está em `target_id` ou depois dele. Episódio desconhecido ainda não chegou a nada."""
    order = list(episode_ids)
    return episode_id in order and order.index(episode_id) >= order.index(target_id)


class BondEventStatus(Enum):
    """O que o Caderno diz sobre o próximo Bond Event de uma mentora."""

    INVITING = auto()
    LATER = auto()
    LOCKED = auto()
    ALL_SEEN = auto()


def bond_event_status(mentor_id, available_events, completed_events, episode_id, episode_ids):
    """Situação do próximo evento: convida agora, espera um episódio que ainda vem, depende de Rank ou acabou."""
    event_id = next_bond_event(mentor_id, available_events, completed_events)
    if event_id is None:
        seen = [done for done in completed_events if done.startswith(f"{mentor_id}_bond_")]
        return BondEventStatus.ALL_SEEN if len(seen) == MAX_BOND_RANK else BondEventStatus.LOCKED
    first_episode_id = BOND_INVITE_EPISODES.get(event_id)
    if first_episode_id is not None and has_reached(first_episode_id, episode_id, episode_ids):
        return BondEventStatus.INVITING
    return BondEventStatus.LATER
