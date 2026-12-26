# Stage Gate — fix-ch00-session1-gaps (piloto)

**Fase atual:** 3 — Vertical Slice (Cap. 0 jogável de ponta a ponta com placeholders)
**Gate em jogo:** Gate 3 → Stage 4 (ver `.agents/skills/game-design-gdd/references/game-lifecycle.md`)

Regras deste arquivo (validadas por `tools/openspec_check.py`):
- Só marque `[x]` com **evidência:** preenchida. Caminhos em crase precisam existir no repositório.
- Aprovação humana vira evidência no formato "Aprovado pelo criador em AAAA-MM-DD".
- Nenhuma tarefa de Fechamento do `tasks.md` pode ser marcada enquanto houver critério aberto aqui.

## Critérios de saída desta mudança
- [x] QA automático verde (espelhos, regras, tradução de UI, OpenSpec, unittest, renpy lint) — evidência: `tools/qa_gate.py` aprovado em 2026-12-22, registro em `openspec/changes/fix-ch00-session1-gaps/tasks.md`
- [ ] Aceite manual no Launcher dos cenários A2, A3, A4, B1/B2, B3, E1, E4 e apagar save (na sessão única de `fix-ch00-gate-3a`) — evidência:
- [x] Decisões D1–D5 registradas nos specs pelo criador — evidência: Aprovado pelo criador em 2026-12-22, registrado em `openspec/changes/fix-ch00-session1-gaps/specs/ch00-gap-fixes/spec.md`, `openspec/specs/ui-ux-wireframes/spec.md` e `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-prologue-script/spec.md`
- [ ] Playtest completo da Sessão 1 com gargalos de ritmo/clareza/diversão anotados e tratados — evidência:
- [ ] Aprovação do criador para encerrar a mudança — evidência:
