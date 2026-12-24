"""Cobertura de idioma: nenhum texto do jogo pode ficar preso em um idioma só.

- Todo texto localizado dos motores (`{pt_br, en, ja}` em qualquer módulo de `engines/`) tem os 3 idiomas
  preenchidos, JA escrito em japonês, EN sem acentos do português e PT diferente do EN.
- Os nomes das mentoras nas telas (tradução do `_("Yara")`) batem com o crachá das falas (`SPEAKER_TAGS`).
- As janelas internas do Ren'Py que o jogador vê (sair, sobrescrever, carregar) têm PT-BR e JA.
- A reação da mentora depois do Testar troca de idioma junto com o jogo.
"""

import dataclasses
import importlib
import os
import pkgutil
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

import engines
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.screenplay.lines import SPEAKER_TAGS

REPO_ROOT = Path(__file__).resolve().parent.parent
TL_DIR = REPO_ROOT / "game" / "tl"
GAME_LANGUAGES = {LANG_PT_BR, LANG_EN, LANG_JA}
JAPANESE_SCRIPT = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")
PORTUGUESE_ONLY_LETTERS = re.compile(r"[ãõçêâÃÕÇÊÂ]")
TRANSLATION_PAIR = re.compile(r'^\s*old\s+"((?:[^"\\]|\\.)*)"\s*\n\s*new\s+"((?:[^"\\]|\\.)*)"', re.M)
SPEAKER_SEPARATORS = ": ："
CRITICAL_RENPY_STRINGS = (
    "Are you sure you want to quit?",
    "Are you sure you want to overwrite your save?",
    "Are you sure you want to return to the main menu?\\nThis will lose unsaved progress.",
    "Loading will lose unsaved progress.\\nAre you sure you want to do this?",
    "Self-Voicing",
)
# The speaker tags are the one place where PT and EN are the same on purpose ("Lia: ").
# Sanity floor: the walk must reach the screenplay, not stop at an empty package.
MIN_EXPECTED_ENGINE_TEXTS = 100
SAME_IN_PT_AND_EN = {tag[LANG_PT_BR] for tag in SPEAKER_TAGS.values()}
# Modelo só com {campos}, `código` e símbolos (ex.: "`{function}` · {case} → {expected}"): nada a traduzir.
PLACEHOLDERS_AND_CODE = re.compile(r"\{[^}]*\}|`[^`]*`")
ANY_WORD_LETTER = re.compile(r"[^\W\d_]")


def _is_symbol_template(text):
    return not ANY_WORD_LETTER.search(PLACEHOLDERS_AND_CODE.sub("", text))


def _engine_modules():
    for module_info in pkgutil.walk_packages(engines.__path__, prefix="engines."):
        yield importlib.import_module(module_info.name)


def _children(value):
    """The values nested inside a container or a dataclass instance (nothing for plain values)."""
    if isinstance(value, dict):
        return value.values()
    if isinstance(value, (list, tuple, set, frozenset)):
        return value
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return [getattr(value, field.name) for field in dataclasses.fields(value)]
    return ()


def _is_localized_text(value):
    return isinstance(value, dict) and bool(value) and set(value) <= GAME_LANGUAGES


def _localized_texts(value, seen):
    """Every `{lang: text}` dict reachable from `value` (dicts, sequences and dataclasses)."""
    if id(value) in seen:
        return
    seen.add(id(value))
    if _is_localized_text(value):
        yield value
        return
    for child in _children(value):
        yield from _localized_texts(child, seen)


def _all_engine_texts():
    seen = set()
    for module in _engine_modules():
        for name, value in vars(module).items():
            if not name.startswith("_"):
                yield from ((module.__name__, name, text) for text in _localized_texts(value, seen))


def _translations(language):
    pairs = {}
    for path in sorted((TL_DIR / language).glob("**/*.rpy")):
        pairs.update(TRANSLATION_PAIR.findall(path.read_text(encoding="utf-8")))
    return pairs


class TestEngineTextsHaveEveryLanguage(unittest.TestCase):
    def test_texts_found(self):
        self.assertGreater(len(list(_all_engine_texts())), MIN_EXPECTED_ENGINE_TEXTS)

    def test_three_languages_filled(self):
        for module, name, text in _all_engine_texts():
            with self.subTest(module=module, name=name, text=text.get(LANG_PT_BR)):
                self.assertEqual(set(text), GAME_LANGUAGES)
                self.assertTrue(all(value.strip() for value in text.values()))

    def test_japanese_is_written_in_japanese(self):
        for module, name, text in _all_engine_texts():
            with self.subTest(module=module, name=name, ja=text[LANG_JA]):
                self.assertRegex(text[LANG_JA], JAPANESE_SCRIPT)

    def test_english_has_no_portuguese_letters(self):
        for module, name, text in _all_engine_texts():
            with self.subTest(module=module, name=name, en=text[LANG_EN]):
                self.assertNotRegex(text[LANG_EN], PORTUGUESE_ONLY_LETTERS)

    def test_portuguese_is_not_a_copy_of_english(self):
        for module, name, text in _all_engine_texts():
            if text[LANG_PT_BR] in SAME_IN_PT_AND_EN or _is_symbol_template(text[LANG_PT_BR]):
                continue
            with self.subTest(module=module, name=name, pt_br=text[LANG_PT_BR]):
                self.assertNotEqual(text[LANG_PT_BR], text[LANG_EN])


class TestMentorNamesMatchSpeakerTags(unittest.TestCase):
    def test_screen_names_equal_dialogue_tags(self):
        for language, tl_folder in ((LANG_EN, "english"), (LANG_JA, "japanese")):
            translated = _translations(tl_folder)
            for mentor_id in (MENTOR_YARA, MENTOR_LIA):
                base_name = SPEAKER_TAGS[mentor_id][LANG_PT_BR].rstrip(SPEAKER_SEPARATORS)
                with self.subTest(mentor=mentor_id, language=language):
                    expected = SPEAKER_TAGS[mentor_id][language].rstrip(SPEAKER_SEPARATORS)
                    self.assertEqual(translated.get(base_name), expected)


class TestRenpyInterfaceIsTranslated(unittest.TestCase):
    def test_confirm_and_accessibility_strings_have_pt_br_and_ja(self):
        for tl_folder in ("None", "japanese"):
            translated = _translations(tl_folder)
            for string in CRITICAL_RENPY_STRINGS:
                with self.subTest(language=tl_folder, string=string):
                    self.assertIn(string, translated)
                    self.assertNotEqual(translated[string], string)

    def test_base_language_file_targets_none(self):
        text = (TL_DIR / "None" / "renpy_common.rpy").read_text(encoding="utf-8")
        self.assertIn("translate None strings:", text)


class TestMentorReactionFollowsLanguage(unittest.TestCase):
    def test_reaction_switches_language_after_the_test(self):
        session = BackpackFilterSession()
        session.run_tests(LANG_PT_BR)
        _mentor, _expression, message_pt = session.mentor_panel.content(LANG_PT_BR)
        _mentor, _expression, message_ja = session.mentor_panel.content(LANG_JA)
        self.assertNotEqual(message_pt, message_ja)
        self.assertRegex(message_ja, JAPANESE_SCRIPT)

    def test_results_without_texts_keep_the_resolved_line(self):
        session = BackpackFilterSession()
        result = session.run_tests(LANG_PT_BR)
        result.feedback_texts = None
        _mentor, _expression, message = session.mentor_panel.content(LANG_JA)
        self.assertEqual(message, result.feedback_message)


if __name__ == "__main__":
    unittest.main()
