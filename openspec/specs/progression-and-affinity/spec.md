# Especificação: Progressão, Afinidade (Ranks 1–5), Maestria e Bond Events

## Propósito

Definir com precisão matemática e de UX as regras de afinidade do harém, o sistema de Ranks 1–5 e *Bond Events*, o Rank de Maestria técnica (`S / A / B`) nos desafios in-game e os critérios de encerramento — garantindo que o estado do jogo (`player_state.rpy`) e o HUD nasçam prontos sem retrabalho.

---

## Requisitos

### Requirement: Escala de Vínculo (Ranks 1 a 5 por Personagem)

Cada interesse romântico/mentora do elenco principal (`yara`, `lia`, `dba` = Íris, `analytics` = Maya) DEVE possuir pontos acumulados de afinidade convertidos automaticamente em **5 Níveis de Vínculo (Rank 1 a Rank 5)**:

| Rank | Título do Vínculo | Pontos Acumulados Necessários | Desbloqueio Narrativo |
| :--- | :--- | :--- | :--- |
| **Rank 0** | Desconhecido / Novato | `0` | Estado inicial antes do primeiro contato significativo |
| **Rank 1** | Colega de Escritório | `2` | **Bond Event 1** (Pausa do café / primeiro quebra-gelo curto) |
| **Rank 2** | Parceiro de Bugs | `6` | **Bond Event 2** (Almoço perto da PixelNeko / conversa pessoal) |
| **Rank 3** | Confiança em Produção | `11` | **Bond Event 3** (Estudo pós-expediente / momento *slice-of-life* próximo) |
| **Rank 4** | Quase Mais que Colegas | `17` | **Bond Event 4** (Cena emocional/comédia romântica marcante; ciúmes mais evidentes) |
| **Rank 5** | Vínculo Máximo (*SSR Bond*) | `24` | **Bond Event 5** + Elegibilidade prioritária para o **Final Romântico** da personagem |

#### Scenario: Subida de Rank e desbloqueio de Bond Event
- **GIVEN** que o protagonista está no Rank 0 com a Yara (`0` pontos)
- **WHEN** ganha `+2` pontos de afinidade por uma escolha de diálogo ou desafio no Capítulo 0
- **THEN** o sistema DEVE atualizar o vínculo da Yara para **Rank 1**
- **AND** DEVE sinalizar o **Bond Event 1** como disponível na próxima janela social (*intervalo entre episódios*)

---

### Requirement: Feedback Visual Discreto de Afinidade (Toast Estilo Anime)

Sempre que o jogador ganhar pontos de afinidade durante o diálogo ou após um desafio, o jogo DEVE exibir uma notificação visual discreta estilo anime no canto superior direito da tela (ex.: `Yara +2 ♪` ou `Lia +2 ♪`, com ícone temático de nota/coração), sem interromper o clique nem bloquear a caixa de texto.

#### Scenario: Exibição de toast de afinidade após micro-escolha
- **GIVEN** que o jogador seleciona uma opção de diálogo que favorece a Yara (`+2`)
- **WHEN** a resposta imediata da Yara começa a ser exibida
- **THEN** um toast discreto (`Yara +2 ♪`) DEVE deslizar suavemente no canto superior direito por ~2,5 segundos e desaparecer automaticamente
- **AND** o jogador DEVE poder desligar esse indicador nas preferências se desejar jogar no modo purista

---

### Requirement: Rank de Maestria Técnica (`S / A / B`) Sem Punição

Todo desafio prático concluído no "Notebook do Estagiário" DEVE atribuir um **Rank de Maestria** baseado no nível máximo de dica utilizado e, nos desafios com limite (todos menos o 1º), em até 5 testes reprovados para o Rank S (acima disso, Rank A), recompensando resolução limpa sem nunca punir ou frustrar iniciantes:

**Quem paga afinidade (aprovado em 2026-12-27):** só os desafios que já pagam no Cap. 0 e no treino dele. Do Cap. 1 em diante, todo desafio DEVE usar `awards_affinity=False`: o Rank muda a fala da mentora e o selo, e os pontos vêm das cenas (`story-script/spec.md`, seção 7).

| Rank de Maestria | Critério | Bônus de Afinidade (só Cap. 0 e treino dele) | Reação Narrativa |
| :--- | :--- | :--- | :--- |
| **Rank S** | Concluído sem usar nenhuma dica (`max_hint_tier == 0`) | `+2` | Reação especial impressionada (ex.: Yara cora e disfarça surpresa) |
| **Rank A** | Concluído usando Dica Nível 1 ou 2 (`max_hint_tier in (1, 2)`) | `+2` | Reação muito positiva reconhecendo o raciocínio |
| **Rank B** | Concluído usando Dica Nível 3 (`max_hint_tier == 3`) | `+1` | Reação encorajadora valorizando a persistência (zero punição / zero Game Over) |

- O melhor Rank obtido em cada desafio DEVE ficar registrado no **Caderno do Estagiário** (permitindo que o jogador refaça um desafio depois para buscar Rank S, sem farmar pontos infinitos de afinidade).

#### Scenario: Conclusão de desafio sem farm infinito de afinidade
- **GIVEN** que o jogador já concluiu o desafio `ch00_backpack_filter` com Rank B (`+1` afinidade)
- **WHEN** reabre o desafio pelo Caderno do Estagiário e consegue Rank S
- **THEN** o Rank salvo DEVE atualizar de `B` para `S`
- **AND** o sistema DEVE conceder no máximo a diferença pendente de afinidade (`+1`, totalizando o teto de `+2` daquele desafio), impedindo ganho infinito por repetição

#### Scenario: Desafio do Cap. 1 em diante
- **GIVEN** que o jogador conclui um desafio do Cap. 1 com Rank S
- **WHEN** o resultado é registrado
- **THEN** o selo e a fala DEVEM refletir o Rank S
- **AND** nenhuma mentora DEVE ganhar afinidade pelo desafio

---

### Requirement: Alvo de Replay e Afinidade Restante do Capítulo

- `MasteryService.next_replay_target` DEVE devolver o desafio de Rank mais fraco do capítulo (empate: ordem do capítulo) e `None` quando todos estão em Rank S ou não há desafio. Desafio sem registro, ou com Rank desconhecido, conta como B.
- `MasteryService.remaining_chapter_affinity` DEVE somar o que falta até o teto só dos desafios recebidos, que são os que pagam afinidade (`ChallengeRegistry.awards_affinity`; id desconhecido conta como pagante).

#### Scenario: Nada a rejogar
- **GIVEN** que todos os desafios do capítulo estão em Rank S
- **WHEN** `next_replay_target` é chamado
- **THEN** retorna `None` e a tela final não mostra o botão de replay

---

### Requirement: Regra de Desfecho dos Finais (Tronco Comum)

Ao concluir o último arco (Efetivação Júnior), o **jogador escolhe** o final na cena do segundo café (`story-script/endings.md`). Aprovado pelo criador em 2026-12-27:
- O menu DEVE mostrar uma opção para **cada mentora com Rank 4 ou mais**, que leva ao **Final Romântico** dela, mais uma opção que leva ao **Final Comédia de Equipe**.
- Se nenhuma mentora atingir o Rank 4, não há menu: o jogo exibe o **Final Comédia de Equipe**.
- As opções aparecem em ordem de pontos, sem mostrar números nem indicar "a certa". Liderar em pontos não decide o final.

#### Scenario: Escolha entre mentoras com Rank 4 ou mais
- **GIVEN** que a Yara está no Rank 5, a Íris no Rank 4 e as outras abaixo do Rank 4
- **WHEN** a cena do segundo café começa
- **THEN** o menu DEVE oferecer a Yara, a Íris e o final de equipe
- **AND** escolher a Íris DEVE levar ao final dela, mesmo com a Yara à frente em pontos

#### Scenario: Nenhuma mentora no Rank 4
- **GIVEN** que nenhuma mentora chegou ao Rank 4
- **WHEN** a cena do segundo café começa
- **THEN** o jogo DEVE seguir direto para o Final Comédia de Equipe, sem menu

---

### Requirement: Contrato de Estado Save-Safe (`default` + `persistent`)

Para compatibilidade total com Save/Load e Rollback do Ren'Py, o estado de progressão DEVE ser padronizado em `game/state/player_state.rpy`:
- `default player_name = "Ren"`
- `default player_role = "Aspirante Zero"`
- `default affinity_points = {"yara": 0, "lia": 0, "dba": 0, "analytics": 0}`
- `default completed_bond_events = []`
- `default challenge_mastery = {}` *(ex.: `{"ch00_backpack_filter": {"rank": "S", "affinity_awarded": 2}}`)*
- `default unlocked_notes = []`
- `default prologue_completed = False` *(marcado por `complete_prologue()`; só então o save recebe pontos de treino — `G3A-D4`)*
- `persistent.unlocked_endings = set()` *(desbloqueios entre playthroughs)*
