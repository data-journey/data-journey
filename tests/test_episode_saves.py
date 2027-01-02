"""Saves por episódio: texto da lista, páginas e qual save dá lugar ao novo."""

import re
import sys
import unittest
from itertools import pairwise
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "game"))

from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR
from engines.screenplay.episodes import EPISODE_CH00, EPISODES
from engines.story.episodes import next_episode_id, save_label, save_metadata
from engines.story.save_pages import (
    AUTO_PAGE,
    EPISODE_PAGE,
    RECENT_SLOTS,
    next_page,
    previous_page,
    slot_to_replace,
)

RUN, OTHER_RUN = "run-a", "run-b"
PLAYER = "Samu"
EPISODE_1, EPISODE_4 = "ch01_ep1", "ch01_ep4"
CHAPTER_OUTLINES = tuple(REPO_ROOT / f"openspec/specs/story-script/{name}.md" for name in ("ch01", "ch02"))
OUTLINE_EPISODE = re.compile(r"^## (\d\.\d) · (.+)$\n\*\*(\w+),", re.MULTILINE)


def store(slots, metadata):
    """O mesmo que o jogo faz com os arquivos: libera uma posição, desce as anteriores e grava na 1ª."""
    replaced = slot_to_replace(slots, metadata)
    return [metadata, *slots[: replaced - 1], *slots[replaced:]]


class TestSaveLabel(unittest.TestCase):
    def test_shows_number_title_and_player(self):
        label = save_label(save_metadata(RUN, EPISODE_4, PLAYER), EPISODES, LANG_PT_BR)
        self.assertEqual(label, "1.4 • Sentimos sua falta • Samu")

    def test_chapter_zero_follows_the_language(self):
        metadata = save_metadata(RUN, EPISODE_CH00, PLAYER)
        self.assertEqual(save_label(metadata, EPISODES, LANG_PT_BR), "Capítulo 0 • Samu")
        self.assertEqual(save_label(metadata, EPISODES, LANG_EN), "Chapter 0 • Samu")
        self.assertEqual(save_label(metadata, EPISODES, LANG_JA), "第0章 • Samu")

    def test_empty_slot_and_old_save_have_no_label(self):
        self.assertEqual(save_label(None, EPISODES, LANG_PT_BR), "")
        self.assertEqual(save_label({"_version": "0.1.3-alpha"}, EPISODES, LANG_PT_BR), "")

    def test_episode_from_a_newer_version_still_shows_the_player(self):
        self.assertEqual(save_label(save_metadata(RUN, "ch09_ep1", PLAYER), EPISODES, LANG_PT_BR), PLAYER)


class TestNextEpisode(unittest.TestCase):
    def test_an_old_save_finds_the_episode_after_the_one_it_played(self):
        self.assertEqual(next_episode_id("ch01_ep9", EPISODES), "ch02_ep1")

    def test_last_and_unknown_episodes_have_no_next(self):
        self.assertEqual(next_episode_id(list(EPISODES)[-1], EPISODES), "")
        self.assertEqual(next_episode_id("ch99_ep1", EPISODES), "")


class TestPages(unittest.TestCase):
    def test_next_and_previous_walk_the_same_order(self):
        order = [AUTO_PAGE, EPISODE_PAGE, "1", "2", "3"]
        for page, following in pairwise(order):
            self.assertEqual(next_page(page), following)
            self.assertEqual(previous_page(following), page)

    def test_first_page_has_no_previous(self):
        self.assertIsNone(previous_page(AUTO_PAGE))

    def test_unknown_page_has_a_way_out(self):
        self.assertEqual(next_page("quick"), "1")
        self.assertEqual(previous_page("quick"), EPISODE_PAGE)


class TestSlotToReplace(unittest.TestCase):
    def setUp(self):
        self.slots = [None] * RECENT_SLOTS

    def test_twelve_episodes_keep_the_last_ten_newest_first(self):
        for number in range(1, 13):
            self.slots = store(self.slots, save_metadata(RUN, f"ep{number}", PLAYER))
        self.assertEqual([slot["dj_episode"] for slot in self.slots], [f"ep{number}" for number in range(12, 2, -1)])

    def test_same_episode_in_the_same_run_is_replaced(self):
        for episode_id in (EPISODE_1, EPISODE_4, EPISODE_1):
            self.slots = store(self.slots, save_metadata(RUN, episode_id, PLAYER))
        self.assertEqual([slot["dj_episode"] for slot in self.slots if slot], [EPISODE_1, EPISODE_4])

    def test_another_run_keeps_its_own_save(self):
        for run_id in (RUN, OTHER_RUN):
            self.slots = store(self.slots, save_metadata(run_id, EPISODE_1, PLAYER))
        self.assertEqual([slot["dj_run"] for slot in self.slots if slot], [OTHER_RUN, RUN])

    def test_a_deleted_slot_is_used_before_losing_the_oldest(self):
        self.slots = [save_metadata(RUN, f"ep{number}", PLAYER) for number in range(RECENT_SLOTS)]
        self.slots[3] = None
        self.assertEqual(slot_to_replace(self.slots, save_metadata(RUN, EPISODE_1, PLAYER)), 4)

    def test_same_episode_wins_over_an_earlier_free_slot(self):
        self.slots[2] = save_metadata(RUN, EPISODE_1, PLAYER)
        self.assertEqual(slot_to_replace(self.slots, save_metadata(RUN, EPISODE_1, PLAYER)), 3)


class TestEpisodeList(unittest.TestCase):
    def test_episodes_match_the_approved_outlines(self):
        outlines = "\n".join(path.read_text(encoding="utf-8") for path in CHAPTER_OUTLINES)
        outline = OUTLINE_EPISODE.findall(outlines)
        listed = [
            (episode.code, episode.title[LANG_PT_BR], episode.when[LANG_PT_BR].split()[-1])
            for episode in EPISODES.values()
            if episode.code
        ]
        # O capítulo em produção entra um episódio por vez, sempre na ordem do roteiro.
        self.assertEqual(listed, outline[: len(listed)])


if __name__ == "__main__":
    unittest.main()
