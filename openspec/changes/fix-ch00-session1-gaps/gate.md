# Stage Gate — fix-ch00-session1-gaps (piloto)

**Fase atual:** 3 — Vertical Slice (Cap. 0 jogável de ponta a ponta com placeholders)
**Gate em jogo:** Gate 3A (unificado em `fix-ch00-gate-3a`)

Regras deste arquivo (validadas por `tools/openspec_check.py`):
- Só marque `[x]` com **evidência:** preenchida. Caminhos em crase precisam existir no repositório.
- Aprovação humana vira evidência no formato "Aprovado pelo criador em AAAA-MM-DD".
- Nenhuma tarefa de Fechamento do `tasks.md` pode ser marcada enquanto houver critério aberto aqui.

## Critérios de saída desta mudança
- [ ] QA automático verde (espelhos, regras, tradução de UI, OpenSpec, unittest, renpy lint; reaberto em 2026-12-26: a prova antiga era `--fast`, sem lint) — evidência:
- [ ] Aceite manual no Launcher dos cenários A2, A3, A4, B1/B2, B3, D1–D5, E1, E4, G1 e apagar save (na sessão única de `fix-ch00-gate-3a`) — evidência:
- [x] Decisões D1–D5 registradas nos specs pelo criador — evidência: Aprovado pelo criador em 2026-12-22, registrado em `openspec/changes/fix-ch00-session1-gaps/specs/ch00-gap-fixes/spec.md`, `openspec/specs/ui-ux-wireframes/spec.md` e `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-prologue-script/spec.md`
- [ ] Gargalos da Sessão 1 (jogada pelo criador) tratados; o playtest com iniciantes é do Gate 3B — evidência:
- [ ] Aprovação do criador para encerrar a mudança — evidência:
