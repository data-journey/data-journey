"""Testes dos validadores do QA Gate (`tools/`): regras, tradução, OpenSpec/Stage Gate e lint."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import autopilot
import build_bundle
import openspec_check
import qa_gate
import repo_rules
import translation_check
import ui_snapshots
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

    def test_uncredited_audio(self):
        credits = "| Efeitos | `game/audio/sfx/click.ogg` | origem |"
        paths = ["game/audio/sfx/click.ogg", "game/audio/bgm/office.ogg"]
        self.assertEqual(repo_rules.uncredited_audio(paths, credits), ["game/audio/bgm/office.ogg"])

    def test_audio_rule_reads_the_disk(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "game/audio/bgm").mkdir(parents=True)
            (root / "game/audio/bgm/office.ogg").touch()
            (root / "CREDITS.md").write_text("sem áudio", encoding="utf-8")
            errors = []
            repo_rules._check_audio_credits(root, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("game/audio/bgm/office.ogg", errors[0])

    def test_screen_without_snapshot(self):
        scripts = "screen seen():\n    use piece\nscreen piece():\n    pass\nscreen forgotten():\n    pass\n"
        self.assertEqual(repo_rules.screens_without_snapshot(scripts, 'shoot("seen")'), ["forgotten"])

    def test_dev_files_must_stay_out_of_the_package(self):
        options = 'build.classify("docs/**", None)\nbuild.classify("README.md", None)\n'
        names = ["game", "docs", "README.md", ".git", "ui-snapshots"]
        self.assertEqual(repo_rules.unclassified_root_entries(names, options), ["ui-snapshots"])

    def test_preference_bars_have_a_visible_style(self):
        """`bar value Preference(...)` usa o estilo `slider`: sem ele as barras existiam e ninguém via."""
        self.assertRegex((REPO_ROOT / "game/screens.rpy").read_text(encoding="utf-8"), r"(?m)^style slider\b")

    def test_scene_silence_survives_a_load(self):
        """O load religava a música no meio do silêncio da gafe: a cena marca o save e o load respeita."""
        chapter = (REPO_ROOT / "game/chapters/ch00_prologue.rpy").read_text(encoding="utf-8")
        state = (REPO_ROOT / "game/state/player_state.rpy").read_text(encoding="utf-8")
        self.assertNotIn("$ dj_stop_bgm()", chapter)
        resume = state.partition("def resume_bgm_after_load")[2]
        self.assertLess(resume.index("if dj_bgm_silenced"), resume.index("dj_play_bgm("))

    def test_challenge_remembers_the_silence_before_its_own_music(self):
        bridge = (REPO_ROOT / "game/screens/dj_screen_bridge.rpy").read_text(encoding="utf-8")
        run = bridge.partition("label dj_run_challenge(")[2]
        self.assertLess(run.index("dj_was_silent = dj_bgm_silenced"), run.index("dj_play_bgm(DJ_BGM_CHALLENGE)"))

    def test_hex_colors(self):
        text = 'text "a" color "#FAF6EE"\nadd Solid(DJ_INK)\n$ c = \'#abc\'\n'
        self.assertEqual(repo_rules.find_hex_colors(text), [1, 3])

    def test_unsafe_alt_interpolations(self):
        text = (
            'alt _("Linha [line_no]: ver correções")\n'
            'alt __("Linha %(line_no)d: ver correções") % {"line_no": line_no}\n'
            'alt _("Fechar")\n'
        )
        self.assertEqual(repo_rules.find_unsafe_alt_interpolations(text), [1])

    def test_mono_translatable_texts(self):
        text = (
            'text _("[n]/5 passaram") font DJ_MONO_FONT size 21\n'
            'text _("[n]/5 passaram") font gui.name_text_font size 21\n'
            'text "TABLE: items" font DJ_MONO_FONT size 21\n'
        )
        self.assertEqual(repo_rules.find_mono_translatable_texts(text), [1])

    def test_modal_screens_declare_the_close_key(self):
        text = (
            "screen a():\n    modal True\n    key \"game_menu\" action Hide(\"a\")\n"
            "screen b():\n    modal True\nscreen c():\n    text \"x\"\n"
        )
        self.assertEqual(repo_rules.find_modals_without_close_key(text), [5])

    def test_modal_screens_block_rollback(self):
        text = (
            "screen guarded():\n    modal True\n    key \"rollback\" action N()\n    key \"rollforward\" action N()\n"
            "screen half_guarded():\n    modal True\n    key \"rollback\" action N()\n"
            "screen challenge():\n    modal True\n    use dj_ide_window(session):\n        text \"x\"\n"
            "screen open_one(a):\n    modal True\n"
            "screen not_modal():\n    text \"x\"\n"
        )
        self.assertEqual(repo_rules.find_modals_without_rollback_guard(text), ["half_guarded", "open_one"])

    def test_return_none_is_flagged_outside_comments(self):
        screen = "## Return(None)\naction Return(None)\naction Return(False)\n"
        self.assertEqual(repo_rules.find_return_none(screen), [2])

    def test_fixed_escape_key(self):
        self.assertEqual(repo_rules.find_fixed_escape_keys('key "game_menu" action A\nkey "K_ESCAPE" action A\n'), [2])

    def test_engine_is_tested(self):
        sources = ["from engines.data.glossary import X", "import engines.progression.service"]
        self.assertTrue(repo_rules.engine_is_tested("data.glossary", sources))
        self.assertTrue(repo_rules.engine_is_tested("progression.service", sources))
        self.assertFalse(repo_rules.engine_is_tested("data.gloss", sources))
        self.assertFalse(repo_rules.engine_is_tested("glossary", sources))

    def test_oversized_panels(self):
        limit = repo_rules.MAX_MANGA_PANEL_KB * repo_rules.BYTES_PER_KB
        self.assertEqual(repo_rules.oversized_panels({"ok.png": limit, "pesado.png": limit + 1}), ["pesado.png"])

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

    def test_open_task_needs_an_owner(self):
        tasks = openspec_check.parse_tasks("- [ ] sem dono\n- [ ] ok (dono: criador)\n- [x] feita\n")
        self.assertEqual(openspec_check.tasks_without_owner(tasks), ["sem dono"])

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

    def test_finished_active_change_asks_to_be_archived(self):
        root, change_dir = self._change(None)
        tasks = change_dir / openspec_check.TASKS_FILE
        tasks.write_text("- [x] feita\n", encoding="utf-8")
        self.assertEqual(len(openspec_check.finished_change_warning(change_dir, root)), 1)
        tasks.write_text("- [x] feita\n- [ ] falta (dono: criador)\n", encoding="utf-8")
        self.assertEqual(openspec_check.finished_change_warning(change_dir, root), [])

    def _change(self, gate_text, folder="openspec/changes/demo"):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        change_dir = Path(temp.name) / folder
        change_dir.mkdir(parents=True)
        if gate_text is not None:
            (change_dir / openspec_check.GATE_FILE).write_text(gate_text, encoding="utf-8")
        return Path(temp.name), change_dir

    def test_gate_closed_needs_every_criterion_with_evidence(self):
        header = "**Fase atual:** 3\n"
        approved = "- [x] ok — evidência: Aprovado pelo criador em 2026-12-25\n"
        cases = {
            header + approved: True,
            header + approved + "- [ ] aberto — evidência:\n": False,
            header + "- [x] sem prova — evidência:\n": False,
            header + "- [x] caminho sumiu — evidência: `docs/sumiu.md`\n": False,
            header: False,
            approved: False,
            None: False,
        }
        for gate_text, expected in cases.items():
            with self.subTest(gate=gate_text):
                repo_root, change_dir = self._change(gate_text)
                self.assertEqual(openspec_check.gate_closed(change_dir, repo_root), expected)

    def test_gate_is_found_after_the_change_is_archived(self):
        repo_root, change_dir = self._change("", "openspec/changes/archive/2027-01-10-demo")
        self.assertEqual(openspec_check.find_change_dir("demo", repo_root), change_dir)

    def test_archived_change_with_a_similar_name_is_not_a_match(self):
        repo_root, change_dir = self._change("", "openspec/changes/archive/2027-01-10-demo")
        (change_dir.parent / "2027-02-01-outra-demo").mkdir()
        self.assertEqual(openspec_check.find_change_dir("demo", repo_root), change_dir)

    def test_unknown_change_keeps_the_public_release_locked(self):
        self.assertEqual(openspec_check.main(["--gate-closed", "nao-existe"]), openspec_check.EXIT_GATE_OPEN)

    def test_active_change_needs_a_gate(self):
        with tempfile.TemporaryDirectory() as folder:
            change_dir = Path(folder) / openspec_check.CHANGES_DIR / "fix-x"
            change_dir.mkdir(parents=True)
            for name in ("proposal.md", openspec_check.TASKS_FILE):
                (change_dir / name).write_text("# x\n", encoding="utf-8")
            self.assertEqual(openspec_check.check(folder).errors, ["openspec/changes/fix-x: falta gate.md"])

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


class TestSkippedTests(unittest.TestCase):
    def test_skipped_tests_become_a_warning(self):
        self.assertEqual(qa_gate.skipped_tests_warning("Ran 9 tests in 0.1s\n\nOK"), [])
        self.assertIn("1 teste(s)", qa_gate.skipped_tests_warning("OK (skipped=1)")[0])


class TestSnapshotFailureReport(unittest.TestCase):
    """Uma captura só conta como boa sem arquivo de erro e com código de saída 0."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project_dir = Path(folder.name)

    def test_clean_run_has_no_report(self):
        self.assertIsNone(ui_snapshots.failure_report(self.project_dir, 0))

    def test_exit_code_is_reported(self):
        self.assertIn("3", ui_snapshots.failure_report(self.project_dir, 3))

    def test_renpy_error_file_wins_even_with_exit_zero(self):
        (self.project_dir / "traceback.txt").write_text("NameError", encoding="utf-8")
        self.assertEqual(ui_snapshots.failure_report(self.project_dir, 0), "NameError")

    def test_empty_or_uneven_folders_are_problems(self):
        self.assertEqual(ui_snapshots.count_problems({"en": 3, "ja": 3}), [])
        self.assertEqual(len(ui_snapshots.count_problems({"en": 0, "ja": 0})), 1)
        self.assertIn("ja", ui_snapshots.count_problems({"en": 3, "ja": 2})[0])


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


class TestAutopilot(unittest.TestCase):
    def test_only_a_log_that_closes_with_the_mark_reached_the_end(self):
        self.assertTrue(autopilot.reached_the_end("ch02_ep9 | lobby | Lia: oi\nch02_ep9 | lobby | FIM\n"))
        self.assertFalse(autopilot.reached_the_end("ch02_ep9 | lobby | FIM\nch02_ep9 | lobby | Lia: oi\n"))
        self.assertFalse(autopilot.reached_the_end(""))


class TestBuildBundle(unittest.TestCase):
    def test_released_version_gets_a_warning(self):
        self.assertIn("v0.2.1-alpha", build_bundle.version_tag_warning("0.2.1-alpha", ["v0.2.1-alpha"]))
        self.assertIsNone(build_bundle.version_tag_warning("0.3.0-alpha", ["v0.2.1-alpha"]))

    def test_game_version_is_readable(self):
        options_text = (REPO_ROOT / build_bundle.OPTIONS_FILE).read_text(encoding="utf-8")
        self.assertRegex(build_bundle.VERSION_PATTERN.search(options_text).group(1), r"^\d+\.\d+\.\d+")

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
