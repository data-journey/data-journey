# Stage Gate — add-episode-saves

**Fase atual:** 3 — Vertical Slice
**Gate em jogo:** save por episódio e passagem do Cap. 0, item 4 da ordem dos sistemas do Capítulo 1

Regras deste arquivo: validadas por `tools/openspec_check.py` (critério marcado exige evidência).

## Critérios de saída
- [x] Decisões E1 a E4 tomadas pelo criador — evidência: `openspec/changes/add-episode-saves/proposal.md`
- [x] Um save real do Cap. 0 entra no primeiro episódio com nome, pontos e escolhas — evidência: conferido no jogo com saves das versões 0.1.0 a 0.1.3; `game/chapters/ch00_prologue.rpy`
- [x] Carregar o save do episódio volta ao cartão de abertura, sem repetir pontos — evidência: conferido no jogo; `game/screens/dj_episode_opening.rpy`
- [x] A lista guarda os 10 últimos episódios e nunca apaga save manual — evidência: `tests/test_episode_saves.py`
- [ ] Aprovação do criador — evidência:
