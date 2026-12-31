# Stage Gate — bootstrap-chapter-0-prototype (Gate 3B do Capítulo 0)

**Fase atual:** 3 — Vertical Slice (playtest cego e validação do *Fun Risk*)
**Gate em jogo:** Gate 3B → publicação pública do M1 no itch.io

Enquanto houver critério aberto aqui, o job `itch` do CI não envia a versão final, só as de teste com sufixo `-alpha`, `-beta` ou `-rc` (`python tools/openspec_check.py --gate-closed bootstrap-chapter-0-prototype`, requisito `G3A-P1`). A GitHub Release continua saindo.

Regras deste arquivo (validadas por `tools/openspec_check.py`):
- Só marque `[x]` com **evidência:** preenchida. Caminhos em crase precisam existir no repositório.
- Aprovação humana vira evidência no formato "Aprovado pelo criador em AAAA-MM-DD".

## Critérios de saída do Gate 3B (de `specs/ch00-m1-demo-release/spec.md`)
- [ ] Gate 3A fechado em `fix-ch00-gate-3a` — evidência:
- [ ] Playtest cego com 5 iniciantes registrado no `playtest-log.md` (menos de 5 é indício, não aprovação) — evidência:
- [ ] Os 7 cortes do *Fun Risk* de `playtest-log.md` atingidos (conclusão, duração, humor, gancho, compreensão, clareza, clima) — evidência:
- [ ] *Script freeze* declarado em PT-BR; a página da demo diz que a história EN/JA e as vozes chegam numa atualização — evidência:
- [ ] Origem e licença de toda arte confirmadas no `CREDITS.md`, e uso de IA declarado na página — evidência:
- [ ] Build empacotado jogado de ponta a ponta numa pasta limpa — evidência:
- [ ] Aprovação do criador para publicar o M1 — evidência:
