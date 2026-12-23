# Docs — Como o Data Journey funciona

Manual prático do projeto: **como as peças funcionam e como mexer nelas**.
As decisões (o *quê* e o *porquê*) continuam no `openspec/`; as regras obrigatórias continuam no `AGENTS.md`.
Aqui fica o *como fazer*.

| Guia | Quando ler |
|---|---|
| [Como o projeto funciona](como-funciona.md) | Primeiro contato: pastas, camadas, fluxo de uma partida, QA Gate e git |
| [Roteiro (screenplay)](roteiro.md) | Escrever ou ajustar falas de desafio: título, enunciado, dicas, passo a passo, reações |
| [Micro-engine de desafios](micro-engine.md) | Entender o motor, a Session e a tela, ou criar um tipo de desafio novo |
| [Criar um capítulo](capitulos.md) | Montar um capítulo novo do começo ao fim: cena, desafios, afinidade, fechamento |
| [Agentes e skills](agentes-e-skills.md) | Saber quem pode ajudar: agentes especialistas (revisor Python, narrativa, UI/UX, arte) e skills por domínio |

## Mapa rápido: "quero mudar X, onde mexo?"

| Quero mudar… | Arquivo |
|---|---|
| Uma fala de desafio (dica, erro, passo a passo, enunciado) | `game/engines/screenplay/<capitulo>.py` |
| Um diálogo da história (cena, escolha) | `game/chapters/<capitulo>.rpy` |
| Quem reage a um erro e com que expressão | `game/engines/challenges/<desafio>/rules.py` (`ERROR_MENTOR_DISPATCH`) |
| A regra que decide se o desafio passou | `game/engines/challenges/<desafio>/engine.py` |
| Rascunho inicial, opções de bloco, itens da mochila | `game/engines/challenges/<desafio>/rules.py` / `content.py` |
| Os dados canônicos (`items`, `players`…) | `game/engines/data/datasets.py` |
| Rank S/A/B, pontos de afinidade, vínculo | `game/engines/progression/services/` |
| Layout ou visual de uma tela | `game/screens/<tela>.rpy` + `game/gui.rpy` |
| Texto de interface (botões, menus) | `_("...")` na tela + `game/tl/english/`, `game/tl/japanese/` |
| Variável salva no save | `game/state/player_state.rpy` |

## Manter estes guias vivos

Mudou um *como fazer* (pasta nova, peça nova, passo novo numa receita)? Atualize o guia no mesmo commit,
junto com o Doc-Sync do `openspec/`.
