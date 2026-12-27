# Stage Gate — fix-ch00-gate-3a (Gate 3A do Capítulo 0)

**Fase atual:** 3 — Vertical Slice (Cap. 0 jogável de ponta a ponta com placeholders)
**Gate em jogo:** Gate 3A → playtest cego (Gate 3B) — ver `.agents/skills/game-design-gdd/references/game-lifecycle.md`

Este arquivo é a **definição de pronto única do Gate 3A**. As mudanças `fix-ch00-session1-gaps`, `add-ch00-challenge-trio`, `add-challenge-mission-briefing`, `add-training-challenges-menu` e `add-notebook-os-frame` citam este arquivo como evidência dos aceites manuais.

Regras deste arquivo (validadas por `tools/openspec_check.py`):
- Só marque `[x]` com **evidência:** preenchida. Caminhos em crase precisam existir no repositório.
- Aprovação humana vira evidência no formato "Aprovado pelo criador em AAAA-MM-DD".
- Nenhuma tarefa de Fechamento do `tasks.md` pode ser marcada enquanto houver critério aberto aqui.

## Critérios de saída do Gate 3A
- [x] Decisões G3A-D1..D5 registradas nos specs pelo criador — evidência: D1–D4 aprovadas pelo criador em 2026-12-25; D5 e o Esc abrindo o menu (G3A-U5), Aprovado pelo criador em 2026-12-27. Registro em `openspec/changes/fix-ch00-gate-3a/specs/ch00-gate-3a/spec.md`
- [x] QA automático verde (espelhos, regras, tradução, OpenSpec, unittest, glifos, contraste, renpy lint) — evidência: `python tools/qa_gate.py` completo, com renpy lint, APROVADO em 2026-12-27 depois das correções N14
- [ ] QA-01..10 executados no Launcher (PT-BR e JA) sem bug bloqueador — evidência:
- [ ] Aceites manuais pendentes de gaps (A2, A3, A4, B1/B2, B3, D1–D5, E1, E4, G1, apagar save), trio, briefing e treino — evidência:
- [ ] QA visual com `tools/ui_snapshots.py` revisado (telas × estados × 3 idiomas) — evidência:
- [ ] Build empacotado testado numa pasta limpa, fora do ambiente de dev — evidência:
- [x] Publicação pública no itch.io travada até o Gate 3B (G3A-P1) — evidência: `python tools/openspec_check.py --gate-closed bootstrap-chapter-0-prototype` responde "Gate aberto" em 2026-12-27, e o job `itch` de `.github/workflows/ci.yml` depende dessa resposta
- [ ] Aprovação do criador para fechar o Gate 3A — evidência:
