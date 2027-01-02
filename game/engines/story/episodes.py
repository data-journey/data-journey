"""O que é um episódio e como ele aparece no cartão de abertura e na lista de saves.

Os episódios do jogo estão em `engines/screenplay/episodes.py`.
Spec: openspec/changes/add-episode-saves/proposal.md
"""

from dataclasses import dataclass

from engines.core.contracts import LocalizedText, resolve_localized

LABEL_SEPARATOR = " • "

# Chaves gravadas nos dados de cada save
KEY_RUN = "dj_run"
KEY_EPISODE = "dj_episode"
KEY_PLAYER = "dj_player"


@dataclass(frozen=True)
class Episode:
    """Um episódio. `code` é o número, como "1.4", e `when`, a semana e o dia. O Cap. 0 não tem os dois."""

    episode_id: str
    code: str
    title: LocalizedText
    when: LocalizedText | None = None


def next_episode_id(episode_id, episode_ids):
    """O episódio seguinte na ordem da história; vazio no último e em id desconhecido."""
    order = list(episode_ids)
    following = order[order.index(episode_id) + 1 :] if episode_id in order else []
    return following[0] if following else ""


def save_metadata(run_id, episode_id, player_name):
    """Dados que identificam um save: a partida, o episódio e o protagonista."""
    return {KEY_RUN: run_id, KEY_EPISODE: episode_id, KEY_PLAYER: player_name}


def save_label(metadata, episodes, language):
    """Texto do save na lista, no idioma ativo. Vazio em slot livre e em save anterior a esta mudança."""
    metadata = metadata or {}
    episode = episodes.get(metadata.get(KEY_EPISODE))
    parts = [episode.code, resolve_localized(episode.title, language)] if episode else []
    parts.append(metadata.get(KEY_PLAYER, ""))
    return LABEL_SEPARATOR.join(part for part in parts if part)
