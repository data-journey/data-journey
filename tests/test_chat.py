"""NekoSlack: mensagens viram linhas, sem mexer na lista que está no save."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

from engines.story.chat import MEMBER_PLAYER, chat_rows, with_message

BENTO, GAMER = "bento", "gamer"


class TestChat(unittest.TestCase):
    def test_new_message_goes_last_and_the_saved_list_is_untouched(self):
        saved = [[BENTO, "Oi!"]]
        self.assertEqual(with_message(saved, GAMER, "eu só fui dormir"), [[BENTO, "Oi!"], [GAMER, "eu só fui dormir"]])
        self.assertEqual(saved, [[BENTO, "Oi!"]])

    def test_name_shows_once_while_the_same_person_writes(self):
        rows = chat_rows([[GAMER, "a"], [GAMER, "b"], [BENTO, "c"], [GAMER, "d"]])
        self.assertEqual([row.is_first for row in rows], [True, False, True, True])

    def test_only_the_player_reply_is_mine(self):
        rows = chat_rows([[BENTO, "Oi!"], [MEMBER_PLAYER, "Oi! É Samu."]])
        self.assertEqual([row.is_mine for row in rows], [False, True])

    def test_empty_conversation_has_no_rows(self):
        self.assertEqual(chat_rows([]), ())


if __name__ == "__main__":
    unittest.main()
