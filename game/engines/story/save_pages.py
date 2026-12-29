"""Páginas da tela de saves e qual save de episódio dá lugar ao novo.

Spec: openspec/changes/add-episode-saves/proposal.md
"""

from engines.story.episodes import KEY_EPISODE, KEY_RUN

AUTO_PAGE = "auto"
EPISODE_PAGE = "episode"
FIRST_MANUAL_PAGE = "1"
AUTOMATIC_PAGES = (AUTO_PAGE, EPISODE_PAGE)

# Quantos saves o jogo guarda em cada página automática
RECENT_SLOTS = 10


def next_page(page):
    """Página do botão `>`: Auto, Episódios, 1, 2, 3..."""
    if page == AUTO_PAGE:
        return EPISODE_PAGE
    return str(int(page) + 1) if page.isdigit() else FIRST_MANUAL_PAGE


def previous_page(page):
    """Página do botão `<`; None na primeira."""
    if page == AUTO_PAGE:
        return None
    if page == EPISODE_PAGE:
        return AUTO_PAGE
    if not page.isdigit() or int(page) <= int(FIRST_MANUAL_PAGE):
        return EPISODE_PAGE
    return str(int(page) - 1)


def slot_to_replace(saved_metadata, new_metadata):
    """Posição (a partir de 1) que o novo save libera; as anteriores a ela descem um lugar.

    `saved_metadata` traz os dados de cada posição, com None nas livres. Primeiro sai o save do mesmo
    episódio na mesma partida; sem ele, usa a primeira posição livre; com tudo cheio, sai o mais antigo.
    """
    for position, metadata in enumerate(saved_metadata, 1):
        if metadata is not None and _is_same_episode(metadata, new_metadata):
            return position
    for position, metadata in enumerate(saved_metadata, 1):
        if metadata is None:
            return position
    return len(saved_metadata)


def _is_same_episode(metadata, other):
    return all(metadata.get(key) == other[key] for key in (KEY_RUN, KEY_EPISODE))
