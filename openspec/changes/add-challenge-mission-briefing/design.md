# Design: rascunhos de texto para aprovação (PT-BR)

> Status: **RASCUNHO, aguardando aprovação do criador.** EN/JA são escritos depois que o PT-BR for aprovado.
> Os tokens de código (`LOCK_SSR`, `sell_gold`, `for`...) ficam em inglês em todos os idiomas.

## 1. Enunciados curtos (topo da tela, 3 linhas)

### D1 · Filtro de Mochila (Yara)
> A mochila tem 4 raridades, mas você só tem 3 regras, e o SSR nunca pode ser vendido.
> Resultado certo: SSR → LOCK_SSR · R e SR → KEEP · C → SELL.
> Escolha condição e ação de cada regra (◄ ►), ajuste a ordem (▲ ▼) e teste.

### D2 · Quanto Rende a Venda? (Lia)
> O financeiro quer saber quanto ouro entra vendendo só os itens C da mochila.
> Resultado certo: `sell_total(items)` devolve 35 (10 + 25).
> A função já vem pronta, mas soma errado: troque os 4 ajustes (◄ ►) e teste.

### D3 · O Código das 3 da Manhã (Yara)
> As duas funções do relatório da Lia têm bugs, e os testes mostram onde.
> Resultado certo: `count_ssr` conta os SSR; `sell_total` soma o `sell_gold` dos C. Os 6 testes ficam verdes.
> Clique numa linha ► para trocar o código. Só as linhas culpadas precisam mudar.

### T1 · Treino: Filtro do Evento (Yara)
> O evento vai usar SR como material, então o filtro de ontem ficou velho.
> Resultado certo: SSR → LOCK_SSR · SR → KEEP · R e C → SELL.
> Escolha condição e ação de cada regra (◄ ►), ajuste a ordem (▲ ▼) e teste.

### T2 · Treino: Estoque de SR (Lia)
> O evento precisa saber quanto vale o estoque de material SR.
> Resultado certo: `sr_stock_value(items)` devolve 1600 (900 + 700).
> A função reaproveita o laço do D2 com vícios novos: clique nas linhas com ► para trocar o código e teste.

## 2. Cartão de Missão (abre na 1ª entrada; botão "Missão" reabre)

A estrutura é a mesma nos 5. Os **dados** e o **resultado esperado** vêm do motor (dataset + regra), nunca digitados no texto.

| Seção | De onde vem |
|---|---|
| 🎯 Missão (1–2 frases, na voz da mentora) | roteiro `briefing.situation` |
| 🎒 Dados da mochila (tabela `item_name · rarity · sell_gold`) | dataset canônico do desafio |
| 💡 Conceito novo (2–3 linhas + mini-exemplo) + "Ver no Caderno" | roteiro `briefing.concept` + `note_id` |
| ✅ Resultado esperado | motor (mapa de ações / total / 6 casos) |
| 🕹️ Controles | roteiro `briefing.controls` |

### D1
- **Missão (Yara):** "Um filtro errado e a Astral Dragon Blade vira 5000 de ouro e um post furioso no fórum. Monta as regras."
- **Conceito:** O `IF/ELIF/ELSE` testa as regras de cima para baixo, e a primeira que for verdadeira decide. O `ELSE` pega tudo que sobrou, então fica no fim.
  Mini-exemplo: `IF rarity == "SSR" -> LOCK_SSR` vem antes de tudo.
- **Esperado:** a tabela de 5 itens com a ação certa de cada um.
- **Controles:** ◄ ► troca a condição ou a ação · ▲ ▼ move a regra · ▶ TESTAR roda a mochila inteira.

### D2
- **Missão (Lia):** "Ninguém soma 200 mil mochilas na mão! A função faz a conta uma vez e o `for` repete. Só que a minha... repete errado."
- **Conceito:** O `for item in items:` roda o bloco de dentro uma vez para cada item. O acumulador (`total = 0`) começa **antes** do laço, cresce **dentro** dele (`total += ...`) e é devolvido **depois** dele.
  Mini-exemplo: total 0 → 10 → 35.
- **Esperado:** 35, com o rastro item por item (entra na soma? sim/não).
- **Controles:** ◄ ► em cada ajuste (S1–S4) · ▶ TESTAR mostra o total passo a passo.

### D3
- **Missão (Yara):** "Relatório da Lia, escrito às 3 da manhã. Ela jura que funciona. Os testes vão dizer."
- **Conceito:** Um teste é uma entrada conhecida mais o resultado esperado. Ver 1 teste verde não prova nada: o bug aparece em casos diferentes (mochila cheia, sem SSR, vazia). Compare o **Esperado** com o **Obtido** para achar a linha culpada.
- **Esperado:** os 6 casos (função · mochila · esperado).
- **Controles:** clique numa linha ► para escolher outra versão · ▶ TESTAR roda os 6 testes.

### T1 / T2
Usam o mesmo conceito de D1 / D2 (é treino, não tem conceito novo), com a missão do evento e a mochila do evento (6 itens, inclui o Starlit Hairpin).

## 3. Guia Mangá novo (4 painéis cada)

### G2 · Laço `for` + acumulador (antes do D2, ponte 1→2) — nota `NOTE_LOOP_ACCUMULATOR`
1. **Lia (explicando): "Uma conta, 200 mil mochilas"**: escreve a soma uma vez e o `for item in items:` repete para cada item, tipo auto-battle.
2. **Yara (explicando): "O placar: o acumulador"**: `total = 0` antes do laço; dentro, `total += item["sell_gold"]` soma em cima do que já tinha. Rastro: 0 → 10 → 35.
3. **Lia (pânico): "A pegadinha do auto-battle!"**: se o `total = 0` fica dentro do `for`, o placar zera a cada round; se o `return` fica dentro, a luta acaba no primeiro item.
4. **Yara (convencida): "O porteiro"**: um `if` dentro do `for` decide quem entra na soma. "Só os C. Abre o notebook."

Arquivos: `images/manga_panels/ch00_p5_loop.png`, `ch00_p6_accumulator.png`, `ch00_p7_loop_trap.png`, `ch00_p8_filter_sum.png`.

### G3 · Testes e depuração (antes do D3, ponte 2→3) — nota `NOTE_TESTING`
1. **Yara (convencida): "Funcionou na minha máquina"**: um teste é a entrada conhecida mais o resultado esperado. Se o obtido bater, ✓.
2. **Lia (pânico): "Um verde não prova nada!"**: é preciso testar casos diferentes (cheia, sem SSR, vazia), porque cada bug só aparece em alguns.
3. **Yara (explicando): "Leia o ✗ como pista"**: obteve 0 quando esperava 1? A condição está errada. Somou só o 1º item? O `return` está dentro do `for`.
4. **Lia (explicando): "Conserta o mínimo"**: muda só a linha culpada e roda tudo de novo. 6 verdes = pronto.

Arquivos: `images/manga_panels/ch00_p9_test_case.png`, `ch00_p10_edge_cases.png`, `ch00_p11_read_failure.png`, `ch00_p12_minimal_fix.png`.

## 4. Decisões técnicas
- `ChallengeLines` ganha `briefing: BriefingLines` (situation, concept, controls) + `note_id`. Mantém o `prompt`.
- A Session expõe `mission_briefing(lang) -> MissionBriefing` (dataclass congelado com linhas `BriefingItemRow`), montado com o dataset e a regra do motor. Nada computado na tela.
- `default mission_seen = []` em `game/state/`; o cartão abre automaticamente se o id não estiver na lista e é adicionado ao fechar. No treino (sem save), usa `persistent.dj_mission_seen`.
- Os painéis novos reutilizam `MangaDeckSession` e `dj_run_manga_panel`, sem tela nova.
