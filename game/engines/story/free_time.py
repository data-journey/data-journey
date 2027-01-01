"""Tempo livre: os lugares que o jogador escolhe e o Bond Event que espera convite em cada um.

Spec: openspec/changes/add-free-time/proposal.md
"""

from dataclasses import dataclass

# Primeiro episódio em que o convite de cada Bond Event pode aparecer (openspec/specs/story-script/ch01.md)
BOND_INVITE_EPISODES = {
    "lia_bond_1": "ch01_ep4",
    "yara_bond_1": "ch01_ep9",
    "lia_bond_2": "ch02_ep8",
    "yara_bond_2": "ch02_ep9",
}
# Episódios com o tempo livre de dia, ou que emendam no seguinte (2.7): as cenas são à noite, então ninguém convida
# e o evento segue na fila.
DAYTIME_EPISODES = frozenset({"ch01_ep5", "ch01_ep7", "ch01_ep8", "ch02_ep1", "ch02_ep3", "ch02_ep5", "ch02_ep7"})
# A madrugada do 2.8 só tem lugar para a padaria das 6h: a pizza fria de Lia 1 não cabe depois da quente.
ONLY_EVENT_OF_EPISODE = {"ch02_ep8": "lia_bond_2"}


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
    e episódio que termina de dia também não.
    """
    first_episode_id = BOND_INVITE_EPISODES.get(event_id)
    if first_episode_id is None or episode_id not in episode_ids or episode_id in DAYTIME_EPISODES:
        return None
    if ONLY_EVENT_OF_EPISODE.get(episode_id, event_id) != event_id:
        return None
    order = list(episode_ids)
    return event_id if order.index(episode_id) >= order.index(first_episode_id) else None
