# Stage Gate — bootstrap-chapter-0-prototype (Gate 3B do Capítulo 0)

**Fase atual:** 3 — Vertical Slice (playtest cego e validação do *Fun Risk*)
**Gate em jogo:** Gate 3B → publicação pública do M1 no itch.io

Enquanto houver critério aberto aqui, o job `itch` do CI não publica (`python tools/openspec_check.py --gate-closed bootstrap-chapter-0-prototype`, requisito `G3A-P1`). A GitHub Release continua saindo.

Regras deste arquivo (validadas por `tools/openspec_check.py`):
- Só marque `[x]` com **evidência:** preenchida. Caminhos em crase precisam existir no repositório.
- Aprovação humana vira evidência no formato "Aprovado pelo criador em AAAA-MM-DD".

## Critérios de saída do Gate 3B (de `specs/ch00-m1-demo-release/spec.md`)
- [ ] Gate 3A fechado em `fix-ch00-gate-3a` — evidência:
- [ ] Playtest cego com 2–5 iniciantes registrado no `playtest-log.md` — evidência:
- [ ] Conclusão: 4 de 5 terminam o Capítulo 0 sem desistir (cortes completos em `playtest-log.md`) — evidência:
- [ ] Duração mediana de 15 a 25 minutos (trio até 12 min) — evidência:
- [ ] Humor: 3 de 5 riem ou reagem bem a pelo menos 1 cena de Yara/Lia — evidência:
- [ ] Interesse explícito em jogar o Capítulo 1 — evidência:
- [ ] *Script freeze* declarado, com EN/JA e vozes JP integradas — evidência:
- [ ] Build empacotado jogado de ponta a ponta numa pasta limpa — evidência:
- [ ] Aprovação do criador para publicar o M1 — evidência:
