# Delta Spec: Correção dos Gaps da Sessão 1 (`ch00-gap-fixes`)

## Propósito

Contrato verificável de cada issue da auditoria da Sessão 1. Cada requisito tem um **ID estável** (`GAP-xx`), a **âncora** no código (trecho para buscar, pois números de linha mudam), a **correção esperada** e um **cenário de aceite**. Uma issue só fecha quando o cenário passa e a QA da seção final é cumprida.

---

## ADDED Requirements

## Grupo A — Bloqueia o playtest

### Requirement: GAP-A1 — Fala de sucesso coerente com o histórico de tentativas

**Âncora:** `game/chapters/ch00_prologue.rpy` → `mc "CARAMBA, FICOU TUDO VERDE! ... quando eu vendi a espada na primeira tentativa!"`

O MC NÃO DEVE afirmar que vendeu a espada se o jogador nunca executou um teste com falha. O número de tentativas já existe na sessão do desafio (`attempts` em `game/engines/backpack_filter_engine.py`) e DEVE chegar ao roteiro pelo payload de conclusão (ex.: `last_challenge_attempts` como `default` em `game/state/`). A escolha da fala DEVE vir de um helper testado (ex.: `had_failed_attempt(attempts)`), não de comparação solta no `.rpy`.

#### Scenario: Acerto de primeira
- **GIVEN** que o jogador concluiu o desafio sem nenhum teste com FAIL
- **WHEN** a Batida 4 começa
- **THEN** o MC comemora sem citar a venda da espada (ex.: `mc "FICOU TUDO VERDE! Eu tava suando mais que no pity do banner do Dragão!"`)

#### Scenario: Acerto após falhar
- **GIVEN** que o jogador teve ao menos 1 teste com FAIL
- **WHEN** a Batida 4 começa
- **THEN** o MC pode citar o susto de ter vendido a espada no rascunho

---

### Requirement: GAP-A2 — Rollback bloqueado dentro e logo após telas modais

**Âncoras:** `game/screens/laptop_challenge.rpy` (`default session`), `game/screens/manga_panel.rpy`, `label dj_run_challenge` em `game/screens/dj_screen_bridge.rpy`.

Durante `laptop_challenge` e `manga_panel` (modo história) a roda do mouse/PageUp NÃO DEVE recriar a sessão (`key "rollback" action NullAction()` e `key "rollforward" action NullAction()`). Após `record_challenge_completion`, o label DEVE chamar `renpy.block_rollback()`, impedindo refazer o desafio com o contador de dicas zerado.

#### Scenario: Exploit de Rank via rollback
- **GIVEN** que o jogador usou a dica de nível 3 e concluiu com Rank B
- **WHEN** ele tenta voltar com rollback para antes da conclusão
- **THEN** o rollback para na fala seguinte ao desafio e o Rank B permanece

#### Scenario: Rascunho preservado
- **GIVEN** que o jogador montou 2 regras no Notebook
- **WHEN** ele gira a roda do mouse para cima
- **THEN** a tela permanece igual, com as 2 regras

---

### Requirement: GAP-A3 — Texto traduzível nunca usa a fonte mono

**Âncora:** `game/screens/laptop_challenge.rpy` → cabeçalho de verificação em tempo real com `font DJ_MONO_FONT`.

`JetBrains Mono` não tem kana/kanji nem `★♪`. Todo texto envolvido em `_()` DEVE usar a fonte principal (`gui.text_font` / `gui.name_text_font`); `DJ_MONO_FONT` fica restrita a identificadores técnicos em inglês (`TABLE: items`, `rarity`, `LOCK_SSR`, condições e ações das regras).

#### Scenario: Notebook em japonês
- **GIVEN** que o idioma ativo é `JA`
- **WHEN** o Notebook do Estagiário abre
- **THEN** nenhum texto aparece como □ e os identificadores técnicos continuam em fonte mono

---

### Requirement: GAP-A4 — Enter confirma o nome no Crachá

**Âncora:** `game/screens/name_badge.rpy` → `ScreenVariableInputValue("draft_name", default=True, returnable=False)` e `key "K_RETURN" action Return(...)`.

O `input` consome o Enter, então o `key "K_RETURN"` não dispara. O Crachá DEVE confirmar com Enter usando uma `InputValue` própria cujo `enter()` retorna o nome já sanitizado por `sanitize_player_name`. Nome vazio DEVE cair no padrão `Ren`.

#### Scenario: Confirmação por teclado
- **GIVEN** que o jogador digitou `  Kai  ` no Crachá
- **WHEN** ele pressiona Enter
- **THEN** a tela fecha e `player_name` vale `Kai`

---

### Requirement: GAP-A5 — Rótulo do capítulo traduzível

**Âncoras:** `game/chapters/ch00_prologue.rpy` → `$ current_chapter_label = "CAP. 0 • OPEN HOUSE"`; `define DEFAULT_CHAPTER_LABEL` em `game/state/player_state.rpy`; exibição em `vn_hud.rpy` e `notebook_glossary.rpy`.

O rótulo DEVE ser marcado com `_()` na origem (reutilizando `DEFAULT_CHAPTER_LABEL`, sem duplicar o literal) e exibido com `[current_chapter_label!t]`, com entradas em `game/tl/english/` e `game/tl/japanese/`.

#### Scenario: HUD em inglês
- **GIVEN** que o idioma ativo é `EN`
- **WHEN** o HUD e o Caderno são exibidos
- **THEN** o rótulo aparece traduzido nos dois

---

### Requirement: GAP-A6 — Estado do capítulo declarado em `game/state/` com constantes

**Âncoras:** `default ch00_rank = "B"` e `default ch00_lobby_focus = "poster"` em `game/chapters/ch00_prologue.rpy`; `record.get("rank", "B")` em `game/screens/notebook_glossary.rpy`.

Conforme `AGENTS.md`, todo `default` DEVE ficar em `game/state/` e usar constantes nomeadas: `default ch00_rank = RANK_B` e uma constante para o foco inicial do lobby. DEVE existir **exatamente um** `default` por nome (o duplicado quebra o `renpy lint`). O literal `"B"` do Caderno DEVE virar `RANK_B`.

#### Scenario: Lint limpo e save antigo
- **GIVEN** um save feito antes da correção, parado após o desafio
- **WHEN** o jogador o carrega e o `renpy lint` é rodado
- **THEN** não há `NameError` nem erro de "default a second time", e o lint reporta 0 erros

---

## Grupo B — Sistema e consistência

### Requirement: GAP-B1 — Alinhamento real em `hbox`/`vbox`

**Âncoras:** `xalign 1.0`/`yalign 1.0` em filhos de `hbox`/`vbox` em `vn_hud.rpy` (mentoras e Caderno), `manga_panel.rpy` (`Próximo ►`), `laptop_challenge.rpy` (Concluir), `name_badge.rpy`.

Grupos que o wireframe põe à direita/embaixo DEVEM usar `side "l r"`, `fixed` com âncoras ou `null` expansível, não `xalign` dentro de box.

#### Scenario: HUD conforme wireframe
- **GIVEN** o HUD visível em 1920x1080
- **WHEN** o jogador o observa
- **THEN** Cargo fica à esquerda e mentoras + botão Caderno ficam encostados à direita

---

### Requirement: GAP-B2 — Rodapé do Guia Mangá sem estouro

**Âncora:** `ysize 210` em `game/screens/manga_panel.rpy`.

O rodapé DEVE comportar 2 linhas de legenda no idioma mais longo (PT-BR) mais a navegação, sem cortar texto (ex.: altura dinâmica ou `ysize` ≥ 250, ou navegação fora do card).

#### Scenario: Legenda longa
- **GIVEN** uma legenda PT-BR de 180 caracteres
- **WHEN** o painel é exibido
- **THEN** o texto inteiro e os botões de navegação ficam visíveis sem sobreposição

---

### Requirement: GAP-B3 — Acessibilidade de alvos, estados e movimento

**Âncoras:** `screen quick_menu` em `game/screens.rpy`; toggles de acessibilidade em `screen preferences`; `transform dj_toast_slide` em `game/state/player_state.rpy`.

- Botões do menu rápido DEVEM ter alvo ≥ 44 px e não cobrir a 4ª linha do diálogo.
- Toggles DEVEM mostrar o estado em texto (ex.: "Ligado/Desligado"), não só por cor.
- Com `persistent.reduce_motion = True`, o toast DEVE usar apenas fade.

#### Scenario: Movimento reduzido
- **GIVEN** que `reduce_motion` está ligado
- **WHEN** o jogador ganha afinidade
- **THEN** o toast `+N ♪` aparece sem deslizar

---

### Requirement: GAP-B4 — Barra de progresso de vínculo no Caderno

**Âncora:** cards de mentora na aba Vínculos de `game/screens/notebook_glossary.rpy`.

Conforme `ui-ux-wireframes`, cada card DEVE mostrar uma barra até o próximo Rank, com valores vindos do motor de progressão (sem número fixo na tela).

#### Scenario: Progresso visível
- **GIVEN** Yara com 3 pontos e próximo Rank em 5
- **WHEN** o Caderno abre na aba Vínculos
- **THEN** a barra mostra 3/5

---

### Requirement: GAP-B5 — Conteúdo do glossário e "Sobre" localizados

**Âncoras:** `key_syntax` em `game/engines/glossary.py` (placeholder `<condicao_prioritaria>`); `gui.about` em `game/options.rpy`.

`key_syntax` DEVE ter versão `pt_br`/`en`/`ja` como os demais campos do motor (placeholders em inglês simples são aceitos se forem identificadores). `gui.about` DEVE ter entrada em `game/tl/`. Testes do glossário DEVEM cobrir os 3 idiomas.

#### Scenario: Glossário em inglês
- **GIVEN** o idioma `EN`
- **WHEN** o jogador abre o conceito de IF/ELSE
- **THEN** nenhum termo em português aparece na sintaxe

---

### Requirement: GAP-B6 — Zero hex solto nas telas

**Âncoras:** `#1D4ED8`, `#283449`, `#94A3B8`, `#CBD5E1`, `#0F172A..`, `#0284C7`, `#F1ECE1`, `#7DD3FC` em `game/screens*.rpy` e cores dos `Character` em `player_state.rpy`.

Toda cor DEVE vir de uma constante `DJ_*` em `game/gui.rpy` (criar `DJ_SCRIM`, `DJ_MUTED_ON_DARK`, `DJ_SELECTED_BG` etc. quando faltar).

#### Scenario: Busca por hex
- **GIVEN** a correção aplicada
- **WHEN** se busca `"#[0-9A-Fa-f]{6}` em `game/screens/`, `game/screens.rpy` e `game/state/`
- **THEN** não há ocorrências fora das definições em `gui.rpy`

---

### Requirement: GAP-B7 — Totais vindos do motor, não fixos na tela

**Âncoras:** `"/5"` em `laptop_challenge.rpy`; `"/ 2 (anti-farm ativo)"` em `notebook_glossary.rpy`.

O total de itens testados e o teto de afinidade DEVEM vir da sessão/motor (`MASTERY_AFFINITY_CAP`, número de linhas do dataset).

#### Scenario: Teto alterado no motor
- **GIVEN** que o teto de afinidade do Rank A muda no motor
- **WHEN** o Caderno exibe o desafio
- **THEN** o texto reflete o novo teto sem editar a tela

---

### Requirement: GAP-B8 — Doc-Sync dos specs com o código

Os specs DEVEM refletir o código atual:
- `bootstrap-chapter-0-prototype/design.md`: listar `player_role_id`, `known_mentors`, `ch00_rank`, `last_challenge_rank`, `last_challenge_delta`, `show_vn_hud`;
- `ch00-qa-gate`: "Micro-Escolha 1" → nome usado no script ("Escolha 1");
- duração alvo única entre `ch00-prologue-script` e `game-concept` (proposta: 10–15 min);
- specs que citam emoji (📖, 💡) em rótulos: trocar por glifos que a `M PLUS 1p` cobre (★ ♪ ▶ ✓).

#### Scenario: Revisão cruzada
- **GIVEN** a issue fechada
- **WHEN** um agente compara `design.md` com `game/state/`
- **THEN** toda variável `default` do código está documentada

---

## Grupo C — Narrativa (reescritas sem decisão pendente)

Cada issue C DEVE passar no Teste do Crachá Coberto e no Anti-AI-Slop (`storytelling-dialogue`), em caixas de 1–3 linhas.

### Requirement: GAP-C1 — Yara não repete o feedback da tela
**Âncora:** falas da Yara logo após o desafio (Rank S/A e Rank B), que repetem `FEEDBACK_PASS_HIGH` / `FEEDBACK_PASS_B` do motor.
A Yara DEVE reagir com fala nova. Proposta Rank B: `yara "Quebrou, pediu ajuda, consertou."` / `yara "Metade dos candidatos para no 'quebrou'."`

### Requirement: GAP-C2 — Convergência para a sala de dados na Escolha 2
**Âncora:** opções B e C da Escolha 2, antes de `scene bg pixelneko_data_room`.
Todas as opções DEVEM justificar a ida à sala (proposta: `yara "Sala de dados. Agora. Antes que eu mude de ideia."`).

### Requirement: GAP-C3 — Sem tutorial de UI na boca das personagens
**Âncoras:** `yara "Anotei o resumo no seu Caderno do Estagiário ali no topo..."`, `lia "E se travar, aperta o botão de Dica! Não tem Game Over aqui..."`.
Instruções de interface ficam na tela; a fala vira personagem (proposta: `yara "Anotei no seu Caderno. Colar do caderno pode. Colar da Lia, não."` / `mc "Bora salvar essa espada."`).

### Requirement: GAP-C4 — Voice Card da Yara na entrega do crachá
**Âncora:** `yara "Parabéns, [player_name]. Você passou no filtro de lógica."`
Proposta: `yara "Crachá provisório. Não perde, que o RH cobra."`

### Requirement: GAP-C5 — Voice Card da Lia na confissão
**Âncora:** falas calmas/explicativas da Lia sobre impostor (Escolha 4 / encerramento).
Proposta: `lia "Eu? Eu sou a da fita isolante. Ela é a da arquitetura."` / `lia "...Funciona, tá? Quase sempre."`

### Requirement: GAP-C6 — Falas com cara de IA ou fora de ordem didática
**Âncoras:** `mc "Sem código ainda?! Espera — como eu monto uma lógica..."`; `lia "Tranquilo! Quatro quadrinhos estilo Guia Mangá..."`; fala truncada do MC com o jargão "produção" no lobby.
Propostas: `mc "Tá, mas... eu nunca montei regra nenhuma. Eu só sei apertar 'vender tudo'."`; `lia "Pera, pera — eu desenho! Quatro quadrinhos, mais rápido que o manual da Yara!"`; `mc "Prometer que não vou quebrar nada eu não prometo... mas desistir fácil não é comigo."`

#### Scenario: Leitura em voz alta (vale para C1–C6)
- **GIVEN** a cena reescrita
- **WHEN** as falas são lidas sem os nomes
- **THEN** dá para identificar quem fala em cada caixa e nenhuma caixa explica a interface

---

## Grupo D — Decisões do criador (bloqueadas até aprovação)

Cada issue D DEVE registrar aqui a opção aprovada e a data antes de ser implementada.

### Requirement: GAP-D1 — Equilíbrio de afinidade no Cap. 0
Hoje o máximo é Yara 7 pts (Rank 2) x Lia 5 pts (Rank 1); o desafio pontua só a Yara e a Escolha 3 dá Lia +1 nas respostas erradas, liberando `yara_bond_2` sem conteúdo.
**Opções:** (a) Escolha 3 sem afinidade + desafio dividido +1/+1; (b) desafio pontua a mentora da Escolha 3; (c) manter.
**Recomendado:** (a). **Aceite:** as duas mentoras terminam o Cap. 0 com o mesmo teto e nenhum Bond Event sem conteúdo fica disponível.
**Decisão:** **(a) Aprovada em 2026-12-22** — Escolha 3 sem afinidade; desafio `ch00_backpack_filter` divide recompensa (`+1 Yara / +1 Lia`, teto máximo igual de `5 pts` = Rank 1 para ambas).

### Requirement: GAP-D2 — Recompensa própria do Rank S
`MASTERY_AFFINITY_CAP` dá A=2 e S=2.
**Opções:** (a) fala exclusiva da Yara + selo dourado no Caderno, sem mudar afinidade; (b) S=3 de afinidade; (c) manter.
**Recomendado:** (a) (preserva o anti-farm).
**Decisão:** **(a) Aprovada em 2026-12-22** — Fala exclusiva da Yara no Rank S + Selo Dourado `★ SSR` no Caderno (Aba Desafios & Maestria), mantendo o teto anti-farm (`A=2 / S=2`).

### Requirement: GAP-D3 — Plantar o Mega Evento e unir os incidentes do fórum
O Cap. 0 não menciona o Mega Evento de 1 Ano; a queda de retenção e o botão de mochila não se ligam.
**Opções:** (a) uma fala da Yara com o prazo de 6 semanas + a queda de retenção causada pelo pânico do botão, com callback `yara "Viu? Nenhum giro grátis."` na Batida 4; (b) deixar para o Cap. 1.
**Recomendado:** (a).
**Decisão:** **(a) Aprovada em 2026-12-22** — Yara conecta a queda de retenção do lobby ao pânico do botão e planta o prazo de 6 semanas do Mega Evento de 1 Ano, fechando na Batida 4 com `yara "Viu? Nenhum giro grátis."`.

### Requirement: GAP-D4 — Quanto do trauma da Yara revelar
A Escolha 4 conta o trauma inteiro no Dia 1 (viola o Iceberg e gasta o Bond Event).
**Opções:** (a) só uma pista: `yara "...Você apertou 'testar' antes de 'entregar'."` / beat / `yara "Tem sênior que nunca aprendeu isso."`; (b) manter.
**Recomendado:** (a).
**Decisão:** **(a) Aprovada em 2026-12-22** — Substituir o desabafo completo pela pista sutil preservando o impacto dos Bond Events futuros. Texto atual da pista: `yara "Quem promete é quem me dá medo."`.

### Requirement: GAP-D5 — Requisito do Menu Principal
O `ui-ux-wireframes` não define o menu principal; o print mostra ~300 px vazios e não há "Continuar".
**Opções:** (a) key art de Yara e Lia (placeholder) no lado direito + botão "Continuar" + seletor de idioma, como Must do M1; (b) só "Continuar"; (c) manter.
**Recomendado:** (a).
**Decisão:** **(a) Aprovada em 2026-12-22** — Menu Principal exibe key art real de Yara (`yara smug`) e Lia (`lia excited`) no lado direito + card editorial compacto + botão `"Continuar"` + seletor de idioma PT-BR/EN/JA.

---

## Grupo E — Polimento

### Requirement: GAP-E1 — Confirmação antes de "Resetar"
O botão Resetar do Notebook DEVE pedir confirmação na própria tela (sem modal de sistema), e cancelar mantém o rascunho.

### Requirement: GAP-E2 — Data do save por idioma
O formato `%d/%m` DEVE ser localizado (ex.: `%m/%d` em EN, `%m月%d日` em JA).

### Requirement: GAP-E3 — Convite para rejogar por Rank S só uma vez
Remover o convite repetido da fala da Lia no ramo Rank B; manter só no encerramento.

### Requirement: GAP-E4 — Resumo final em card, não na caixa do narrador
**Âncora:** `narrator "Fim do Capítulo 0 — ... | Cargo atualizado: ... | Maestria: RANK [ch00_rank]."`
O resumo DEVE ir para um card de encerramento (Cargo, Rank, vínculos), e a narração fica com voz de personagem.

### Requirement: GAP-E5 — Ajustes de texto menores do roteiro
- Aparte em itálico com voz de narrador externo no início → 1ª pessoa;
- Escolha do estande x fala do MC sobre "estátua" → alinhar;
- Ciúme cômico da Yara (`yara "Lia, quando terminar de adotar o candidato, devolve ele pra entrevista."`);
- Callback para quem escolheu a cafeteira na Escolha 1;
- Fala diferente para Rank S ("sem dica nenhuma") e Rank A.

---

## QA obrigatória por issue

Toda issue DEVE, antes de ser marcada como concluída:
1. Passar `python -m unittest discover -s tests` (com teste novo quando houver lógica nova em `game/engines/`).
2. Passar `renpy lint` com 0 erros/avisos.
3. Ter o cenário de aceite verificado no Launcher (issues de tela/roteiro).
4. Atualizar `tasks.md` desta mudança e o spec vivo afetado (Doc-Sync).
