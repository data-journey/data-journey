# Proposta: Enunciado claro + Cartão de Missão + Guia Mangá dos desafios 2 e 3

## Por quê
O criador jogou os desafios e achou os enunciados confusos (2026-12-23). Diagnóstico:
- O enunciado é 1 frase densa no topo (`dj_challenge_header.rpy`), misturando o objetivo, a regra e os controles.
- Os tokens de código aparecem antes do sentido (`proteger rarity == "SSR" ("LOCK_SSR")`).
- O verbo está errado: o desafio 2 e o treino 2 dizem "Monte", mas a função já vem pronta e quebrada.
- Falta informação: "o resto" não diz que é o C, a restrição das "3 regras para 4 raridades" só aparece na dica 1, "o certo é 35" não diz de qual mochila, e o desafio 3 não diz que há bugs nem que os testes são a pista.
- Os dados da mochila só aparecem depois do 1º Testar.
- Só o desafio 1 tem Guia Mangá ensinando o conceito. O 2 (`for` + acumulador) e o 3 (testes) vêm só de falas de ponte.

## Decisões do criador (2026-12-23)
1. **Enunciado curto de 3 linhas** no topo: Situação · Resultado certo · O que você mexe.
2. **O resultado certo é sempre explícito** (mapa de ações ou número esperado).
3. **Cartão de Missão:** abre sozinho na 1ª entrada do desafio e reabre por um botão "Missão" no topo.
4. **O cartão contém:** dados da mochila (tabela antes do 1º teste), conceito novo em 2–3 linhas com mini-exemplo e link para o Caderno, resultado esperado e controles da tela.
5. **Guia Mangá novo** (4 painéis cada) antes do desafio 2 (`for` + acumulador) e do desafio 3 (testes e depuração), com nota nova no Caderno.
6. **Escopo:** os 5 desafios (3 do Cap. 0 + 2 de treino), em PT-BR, EN e JA.

## O que muda
- `screenplay/`: `prompt` reescrito (3 linhas) e um campo novo `briefing` em `ChallengeLines` (situação, conceito, controles). Os dados e o resultado esperado saem do motor, não do texto.
- Motor: `MissionBriefing` (dataclass congelado) montado pela Session a partir do roteiro + dataset, testável.
- Tela nova `dj_mission_card` (modal, `zorder` abaixo do Caderno) + botão "Missão" no `dj_challenge_header`.
- Estado: `default mission_seen = []` (ids de desafio, primitivo e save-safe).
- `glossary.py`: notas `NOTE_LOOP_ACCUMULATOR` e `NOTE_TESTING` com 4 slides cada. `ch00_prologue.rpy` chama os painéis nas pontes 1→2 e 2→3.
- Assets: 8 placeholders novos em `images/manga_panels/` (pipeline em `manga-assets-pipeline`).

## Fora de escopo
- Arte final dos painéis, desafios de arcos futuros e mudança de regras ou pontuação.

## Capacidades impactadas
- `in-game-tech-engines`, `ui-ux-wireframes`, `learning-curriculum` (o conceito do desafio passa a ser ensinado antes), `manga-assets-pipeline`, `narrative-and-characters` (pontes do Cap. 0).
