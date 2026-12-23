"""Testes dos validadores do QA Gate (`tools/`): regras, tradução, OpenSpec/Stage Gate e lint."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import build_bundle
import openspec_check
import qa_gate
import repo_rules
import translation_check
from qa_common import REPO_ROOT


class TestRepoRules(unittest.TestCase):
    def test_store_default_only_at_column_zero(self):
        text = "default score = 0\nscreen s():\n    default local = 1\n"
        self.assertEqual(repo_rules.find_store_defaults(text), [1])

    def test_renpy_import_detected_but_not_mentions(self):
        text = '"""Sem dependência de renpy."""\nimport renpy\nfrom renpy import store\nx = 1\n'
        self.assertEqual(repo_rules.find_renpy_imports(text), [2, 3])

    def test_screen_count(self):
        self.assertEqual(repo_rules.count_screens("screen a():\n    pass\nscreen b():\n"), 2)
        self.assertEqual(repo_rules.count_screens("## screen comentada\n"), 0)

    def test_hex_colors(self):
        text = 'text "a" color "#FAF6EE"\nadd Solid(DJ_INK)\n$ c = \'#abc\'\n'
        self.assertEqual(repo_rules.find_hex_colors(text), [1, 3])

    def test_engine_is_tested(self):
        sources = ["from engines.data.glossary import X", "import engines.progression.service"]
        self.assertTrue(repo_rules.engine_is_tested("data.glossary", sources))
        self.assertTrue(repo_rules.engine_is_tested("progression.service", sources))
        self.assertFalse(repo_rules.engine_is_tested("data.gloss", sources))
        self.assertFalse(repo_rules.engine_is_tested("glossary", sources))

    def test_real_repository_follows_the_rules(self):
        self.assertEqual(repo_rules.check(REPO_ROOT).errors, [])


class TestTranslationCheck(unittest.TestCase):
    def test_finds_calls_and_menu_choices(self):
        text = 'text _("Olá") size 2\nmenu:\n    "Escolha A":\n    "Escolha B" if ok:\n    yara "fala"\n'
        self.assertEqual(translation_check.find_translatable_strings(text, False), ["Olá"])
        self.assertEqual(translation_check.find_translatable_strings(text, True), ["Olá", "Escolha A", "Escolha B"])

    def test_ignores_other_functions_named_like_underscore(self):
        self.assertEqual(translation_check.find_translatable_strings('x = foo_("no") + obj._("no")', False), [])

    def test_immediate_translation_call_is_collected(self):
        self.assertEqual(translation_check.find_translatable_strings('x = __("Agora")', False), ["Agora"])

    def test_formatting_right_after_mark_is_flagged(self):
        text = 'a = _("Faltam %(n)d") % {"n": 1}\nb = _("Oi {}").format(x)\nc = __("Ok %d") % 2'
        self.assertEqual(translation_check.find_formatted_after_mark(text), ["Faltam %(n)d", "Oi {}"])

    def test_escaped_quotes_survive(self):
        text = r'text _("Diga \"oi\"")'
        self.assertEqual(translation_check.find_translatable_strings(text, False), [r"Diga \"oi\""])

    def test_translated_and_missing(self):
        translated = translation_check.find_translated_strings(
            'translate english strings:\n    old "Sim"\n    new "Yes"\n'
        )
        self.assertEqual(translated, {"Sim"})
        sources = [("a.rpy", "Sim"), ("a.rpy", "Não")]
        self.assertEqual(translation_check.missing_translations(sources, translated), [("a.rpy", "Não")])

    def test_real_repository_has_no_ui_string_without_translation(self):
        self.assertEqual(translation_check.check(REPO_ROOT).errors, [])


TASKS_SAMPLE = """## Fase 1 — Fechamento do Conceito
- [x] 1.0 feito
## Grupo A
- [ ] A1 aberto
## Backlog pós-grupo D (Could Have)
- [ ] G1 depois
## Fechamento
- [ ] F1 QA
"""


class TestOpenSpecCheck(unittest.TestCase):
    def test_parse_tasks_tracks_sections(self):
        tasks = openspec_check.parse_tasks(TASKS_SAMPLE)
        self.assertEqual(tasks[0], ("Fase 1 — Fechamento do Conceito", True, "1.0 feito"))
        self.assertEqual(len(tasks), 4)

    def test_section_named_fechamento_do_conceito_is_not_closing(self):
        self.assertFalse(openspec_check.is_closing_section("Fase 1 — Fechamento do Conceito"))
        self.assertTrue(openspec_check.is_closing_section("Fechamento"))

    def test_premature_closing(self):
        self.assertEqual(openspec_check.premature_closing(openspec_check.parse_tasks(TASKS_SAMPLE)), [])
        closed = TASKS_SAMPLE.replace("- [ ] F1 QA", "- [x] F1 QA")
        self.assertEqual(openspec_check.premature_closing(openspec_check.parse_tasks(closed)), ["A1 aberto"])

    def test_gate_requires_valid_stage(self):
        problems = openspec_check.gate_problems("sem fase\n", False, lambda path: True)
        self.assertEqual(len(problems), 1)
        problems = openspec_check.gate_problems("**Fase atual:** 9\n", False, lambda path: True)
        self.assertEqual(len(problems), 1)

    def test_gate_checked_criterion_needs_evidence_and_real_paths(self):
        gate = (
            "**Fase atual:** 3\n"
            "- [x] sem prova — evidência:\n"
            "- [x] com prova — evidência: `docs/existe.md`\n"
            "- [x] prova quebrada — evidência: `docs/sumiu.md`\n"
            "- [ ] aberto — evidência:\n"
        )
        problems = openspec_check.gate_problems(gate, False, lambda path: path == "docs/existe.md")
        self.assertEqual(len(problems), 2)
        self.assertIn("sem evidência", problems[0])
        self.assertIn("docs/sumiu.md", problems[1])

    def test_gate_blocks_closing_with_open_criteria(self):
        gate = "**Fase atual:** 3\n- [ ] aberto — evidência:\n"
        self.assertEqual(openspec_check.gate_problems(gate, False, lambda path: True), [])
        self.assertEqual(len(openspec_check.gate_problems(gate, True, lambda path: True)), 1)

    def test_real_repository_openspec_is_coherent(self):
        self.assertEqual(openspec_check.check(REPO_ROOT).errors, [])


class TestLintParsing(unittest.TestCase):
    def test_clean_report(self):
        self.assertEqual(qa_gate.parse_lint_output("Ren'Py 8.6.2 lint report, generated at: x\nStatistics:\n"), [])

    def test_report_with_issues(self):
        output = "Ren'Py lint report\ngame/script.rpy:12 The image 'x' was not declared.\nStatistics:\n"
        self.assertEqual(qa_gate.parse_lint_output(output), ["game/script.rpy:12 The image 'x' was not declared."])

    def test_missing_report_is_an_error(self):
        self.assertEqual(len(qa_gate.parse_lint_output("Traceback: boom")), 1)


class TestSdkResolution(unittest.TestCase):
    ENV_SDK = "C:/env/renpy-sdk"
    SETTINGS_SDK = "C:/settings/renpy-sdk"

    def _repo_with_settings(self, content):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        settings = Path(folder.name) / qa_gate.LOCAL_SETTINGS_PATH
        settings.parent.mkdir(parents=True)
        settings.write_text(content, encoding="utf-8")
        return folder.name

    def test_environment_variable_wins(self):
        repo = self._repo_with_settings(json.dumps({"env": {qa_gate.SDK_ENV_VAR: self.SETTINGS_SDK}}))
        self.assertEqual(qa_gate.resolve_sdk_dir(repo, {qa_gate.SDK_ENV_VAR: self.ENV_SDK}), self.ENV_SDK)

    def test_falls_back_to_local_settings(self):
        repo = self._repo_with_settings(json.dumps({"env": {qa_gate.SDK_ENV_VAR: self.SETTINGS_SDK}}))
        self.assertEqual(qa_gate.resolve_sdk_dir(repo, {}), self.SETTINGS_SDK)

    def test_invalid_or_missing_settings_give_none(self):
        for content in ("{not json", "[]", json.dumps({"env": "x"}), json.dumps({})):
            with self.subTest(content=content):
                self.assertIsNone(qa_gate.resolve_sdk_dir(self._repo_with_settings(content), {}))
        with tempfile.TemporaryDirectory() as empty_repo:
            self.assertIsNone(qa_gate.resolve_sdk_dir(empty_repo, {}))


class TestBuildBundle(unittest.TestCase):
    def test_distribute_command(self):
        command = build_bundle.distribute_command("sdk", "proj", "out", "pc")
        self.assertEqual(Path(command[0]).name, qa_gate.renpy_launcher("sdk").name)
        self.assertEqual(
            command[1:], ["launcher", "distribute", "proj", "--destination", "out", "--package", "pc", "--no-update"]
        )

    def test_built_packages_filters_by_package(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("DataJourney-0.1-mac.zip", "DataJourney-0.1-pc.zip", "DataJourney-0.1-win"):
                (Path(folder) / name).touch()
            self.assertEqual([p.name for p in build_bundle.built_packages(folder, "mac")], ["DataJourney-0.1-mac.zip"])
            self.assertEqual(build_bundle.built_packages(folder, "linux"), [])

    def test_missing_sdk_fails_fast(self):
        self.assertEqual(build_bundle.main(["--sdk", ""]), build_bundle.EXIT_FAILED)


if __name__ == "__main__":
    unittest.main()
