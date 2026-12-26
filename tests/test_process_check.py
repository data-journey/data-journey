"""Testes do validador de processo: MoSCoW, riscos, lista do auditor e crédito da arte."""

import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import process_check
from qa_common import REPO_ROOT, read_text

AI_TOOL_MARKER = b"NovelAI"
RAW_CHARACTERS_DIR = REPO_ROOT / "art" / "raw" / "characters"


def moscow_row(status, priority="**Must Have**"):
    return {"Feature / Elemento": "X", "Prioridade": priority, "Situação": status}


class TestMoscow(unittest.TestCase):
    def test_delivered_needs_a_real_path(self):
        self.assertEqual(process_check.moscow_problems([moscow_row("Entregue: `a/b.py`")], lambda _: True), ([], []))
        for status in ("Entregue", "Entregue: `a/sumiu.py`", "", "Quase"):
            with self.subTest(status=status):
                errors, _ = process_check.moscow_problems([moscow_row(status)], lambda _: False)
                self.assertEqual(len(errors), 1)

    def test_only_pending_must_and_should_warn(self):
        for priority, expected in (("**Must Have**", 1), ("**Should Have**", 1), ("**Could Have**", 0)):
            with self.subTest(priority=priority):
                errors, warnings = process_check.moscow_problems([moscow_row("Pendente", priority)], lambda _: True)
                self.assertEqual((errors, len(warnings)), ([], expected))

    def test_missing_table_is_an_error(self):
        self.assertTrue(process_check.moscow_problems([], lambda _: True)[0])
        self.assertTrue(process_check.risk_problems([]))


class TestRisksAndChecklist(unittest.TestCase):
    def test_risk_needs_owner_and_moment(self):
        row = {"Risco Identificado": "R", "Dono": "Criador", "Quando checar": "", "Situação": "Aberto"}
        self.assertEqual(process_check.risk_problems([row]), ["risco sem 'Quando checar': R"])

    def test_asset_needs_a_real_state(self):
        rows = [{"Categoria": "A", "Estado": state} for state in ("Final", "Placeholder (MVP)", "a decidir", "")]
        self.assertEqual(len(process_check.art_problems(rows)), 2)

    def test_checklist_needs_every_area_and_unique_ids(self):
        ids = [f"{area}-01" for area in process_check.REQUIRED_AREAS]
        self.assertEqual(process_check.checklist_problems(ids), [])
        self.assertEqual(len(process_check.checklist_problems([*ids[1:], ids[1]])), 2)

    def test_report_cannot_skip_items(self):
        ids = ["MOS-01", "GAT-01", "SOM-01"]
        report = "| MOS-01 | OK | visto em x |\n| GAT-01 | talvez | y |\n| SOM-01 | **NÃO VERIFICADO** | |\n"
        self.assertEqual(len(process_check.report_problems(report, ids)), 2)
        self.assertEqual(process_check.report_problems(report, [*ids, "RIS-01"])[0], "RIS-01: sem resposta")
        complete = "| MOS-01 | OK | visto |\n| GAT-01 | FALHA | y |\n| SOM-01 | NÃO VERIFICADO | só ouvindo |\n"
        self.assertEqual(process_check.report_problems(complete, ids), [])

    def test_real_repository(self):
        self.assertEqual(process_check.check(REPO_ROOT).errors, [])


class TestArtCredits(unittest.TestCase):
    def test_tool_in_metadata_is_the_one_credited(self):
        """O CREDITS.md dizia outra ferramenta para sprites cujo próprio arquivo cita a NovelAI."""
        lines = [line for line in read_text(REPO_ROOT / "CREDITS.md").splitlines() if "NovelAI" in line]
        credited = " ".join(lines).partition("**Nano Banana**")[0]
        for sprite in sorted(RAW_CHARACTERS_DIR.glob("*.png")):
            with self.subTest(sprite=sprite.name):
                self.assertEqual(AI_TOOL_MARKER in sprite.read_bytes(), f"`{sprite.stem}`" in credited)


if __name__ == "__main__":
    unittest.main()
