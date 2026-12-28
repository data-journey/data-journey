# Delta Spec: Etapa Fase 4A — Roteiro Completo do Capítulo 0 (`ch00-prologue-script`)

## Propósito

Especificar os requisitos narrativos, estruturais, de ritmo (*pacing*), de estado e de qualidade *Anti-AI-Slop* para o roteiro completo de `game/chapters/ch00_prologue.rpy` (Task `4.2`), mantendo produção **100% em PT-BR primeiro** até o congelamento pós-playtest.

---

## ADDED Requirements

### Requirement: Fluxo Completo em 4 Batidas + Encerramento em `ch00_prologue.rpy`

O arquivo `game/chapters/ch00_prologue.rpy` DEVE encenar integralmente as 4 batidas aprovadas em `specs/chapter-0-prologue/beat-sheet.md` (duração alvo: **~20 minutos** com o trio de desafios), com controle rigoroso do HUD (`show_vn_hud`) e pontos de restauração (`renpy.checkpoint()`):

1. **Abertura, Crachá & Escolha 1 (Quebra-gelo no Lobby):**
   - Exibe `call screen name_badge` com `show_vn_hud = False`, grava `player_name`, executa `renpy.checkpoint()` e ativa `show_vn_hud = True`.
   - Abre no `bg pixelneko_lobby` com **1–2 âncoras sensoriais concretas** (o prazo de **7 semanas para o Mega Evento de Aniversário de 1 Ano** é dito pela Yara na sala de dados) e oferece a **Escolha 1** (o que observar no lobby: pôster do Dragão Estelar, telão de métricas ou cafeteira), dando protagonismo ativo ao `mc` e gravando um callback narrativo curto (`ch00_lobby_focus`) retomado na Batida 4.
2. **Batida 1 — Perrengue Cômico, Escolha 2 & Escolha 3 (3–4 min):**
   - Gafe do protagonista (*"dar 10 giros grátis pra todo mundo"*), entrada da **Yara** (`introduce_mentor("yara")`, `yara smug`, `play_voice_tag("yara", "hmph")`), entrada da **Lia** (`introduce_mentor("lia")`, `lia excited` + `hop`, `dj_impact(vpunch)`, `play_voice_tag("lia", "greet")`) e banter vivo de trio com participação ativa do `mc`.
   - **Escolha 2 (Reação à Yara e Lia — `+2` pts totais balanceados):**
     - Opção A (*"Me testa agora!"*) → `add_affinity("yara", 2)`;
     - Opção B (*"Dragão Estelar é elemento Luz"*) → `add_affinity("lia", 2)`;
     - Opção C (*"Posso servir café enquanto aprendo?"*) → `add_affinity("yara", 1)` e `add_affinity("lia", 1)`.
   - Transição para `bg pixelneko_data_room` disparada pelo alerta da **Limpeza Automática de Mochila** (conectada à queda de retenção a 6 semanas do Mega Evento), seguida pela **Escolha 3 (Pergunta-pegadinha de instinto lógico da Yara — `0` pontos de afinidade, puramente narrativa para manter simetria `Yara 5 / Lia 5`)** antes de abrir os painéis do Guia Mangá.
3. **Batida 2 — Explicação Estilo *Guia Mangá* (2–3 min):**
   - Invoca `call dj_run_manga_panel(CH00_NOTE_ALGO)` (que oculta HUD, exibe os 4 slides, desbloqueia `"algo_if_else"`, faz `renpy.checkpoint()` e restaura HUD) e confirma em cena o registro no **Caderno do Estagiário**. Em seguida, 3 falas explicam o NekoSlack do Cartão de Missão (sessão de visitante).
4. **Batida 3 — Desafio Prático no "Notebook do Estagiário" (3–5 min):**
   - Invoca `call dj_run_challenge(CH00_CHALLENGE_ID, CH00_MENTOR_YARA)` (que oculta HUD, executa `laptop_challenge`, aplica `record_challenge_completion(...)` distribuindo os pontos entre as mentoras configuradas em `reward_mentors = ("yara", "lia")`, faz `renpy.checkpoint()` e restaura HUD).
   - **Escolha da Lia (ponte 2 → 3, aprovada em 2026-12-27, `0` pontos):** ela pede que o bug do relatório "fique entre a gente" e o jogador responde como cúmplice, curioso ou acolhedor (`ch00_lia_reply`). Cada opção tem reação própria na hora e uma fala de retorno logo depois do desafio 3. Motivo: era o maior trecho do capítulo sem decisão na história.
5. **Batida 4 — Reação Dinâmica, Promoção, Escolha 4 (Cena Social Final) & Encerramento Navegável (3 min):**
   - Toda pontuação de afinidade do desafio DEVE vir **exclusivamente** de `record_challenge_completion(...)` (`+2` em Rank `S`/`A`, divididos como `+1 Yara / +1 Lia`; `+1` em Rank `B` com upgrade de `+1` no replay fechando o mesmo total) — zero exploit e simetria perfeita (`Yara máx. 5` / `Lia máx. 5` no Cap. 0).
   - Reação narrativa ramificada conforme o Rank de Maestria obtido (`S` → fala exclusiva de reconhecimento pela Yara sem dicas + `★ SELO SSR` no Caderno; `A` → Yara `blush`; `B` → Yara `happy` reconhece quem pediu ajuda e consertou, sem ponto paralelo).
   - Atualiza cargo via `set_player_role("pre_selecionado")` (*Pré-Selecionado — Lógica Aprovada*) e amarra o callback da Escolha 1 (ex.: *"Viu? Nenhum giro grátis."*).
   - **Escolha 4 (Cena Social de Encerramento — `+2` pts totais balanceados por opção, alto fator replay):**
     - Ficar 2 min com a **Yara** (`Yara +2` — pista sutil da armadura emocional dela, sem exposição pesada);
     - Tomar um café rápido com a **Lia** (`Lia +2` — lado humano da Lia + prévia de Python);
     - Ficar com **as duas** (`Yara +1`, `Lia +1` — comédia de trio equilibrada).
   - **Gancho do Cap. 1 (2026-12-26):** no incidente a Yara explica só metade da queda (medo do botão); no lobby final a linha "parou de cair, mas não subiu" e o protagonista se pergunta sobre a outra metade.
   - **Retornos por escolha:** foco do lobby, primeira impressão, primeira regra e despedida ficam em `ch00_*`. O foco do lobby volta em falas do lobby e da despedida; a primeira regra volta logo depois do desafio 1; a resposta à Lia volta logo depois do desafio 3; a primeira impressão volta na entrega do crachá. A despedida fica guardada para o Cap. 1. A música para na gafe e volta na entrada da Lia.
   - **Tela de Finalização da Demo (`chapter_end_card`):** após o encerramento narrativo da cena, oculta o HUD (`show_vn_hud = False`), grava `renpy.checkpoint()` e invoca `call screen chapter_end_card(...)` (`modal True`, `zorder 105`) exibindo resumo ao vivo (Cargo, Maestria atualizável pós-replay, vínculos Yara/Lia + gancho de Bond Event 1, teaser do Cap. 1) com botões diretos para **Rejogar: <desafio>** (some com tudo em Rank S), **Abrir Caderno**, **Salvar Progresso** e **Voltar ao Menu Principal** (sem saída abrupta).

#### Scenario: Execução completa de ponta a ponta sem vazamento de HUD
- **GIVEN** que o jogador inicia um Novo Jogo no Capítulo 0
- **WHEN** atravessa Crachá → Batida 1 → `manga_panel` → `laptop_challenge` → Batida 4
- **THEN** o HUD `vn_hud` DEVE ficar oculto durante `name_badge`, `manga_panel` e `laptop_challenge` e visível durante as cenas de diálogo
- **AND** `unlocked_notes` DEVE conter `"algo_if_else"` antes de abrir o desafio
- **AND** `player_role_id` DEVE encerrar o Prólogo como `"pre_selecionado"`

---

### Requirement: Qualidade Narrativa (Voice Cards & Revisão Obrigatória *Anti-AI-Slop*)

Todo diálogo de `game/chapters/ch00_prologue.rpy` DEVE obedecer à skill `storytelling-dialogue` e aos *Voice Cards* definidos em `openspec/specs/narrative-and-characters/spec.md`:
- **Orçamento de caixa:** no máximo **1 a 3 frases curtas** por clique (nenhum paredão de texto).
- **Teste do Crachá Coberto:** falas de Yara (curtas, secas, sarcasmo técnico, subtexto corado), Lia (aceleradas, metáforas de RPG/café/gambiarras) e Protagonista (*Tsukkomi* mental + *Boke* sincero) DEVEM ser distinguíveis sem olhar o nome.
- **Zero muletas de IA:** proibido usar aberturas robóticas (*"Com certeza!"*, *"Ótima pergunta!"*, *"Deixe-me explicar como funciona..."*, *"Em resumo..."*).
- **Impactos respeitando acessibilidade:** todo `vpunch`/`hpunch` DEVE passar por `dj_impact(...)` (nunca `with vpunch` direto) para honrar `persistent.reduce_motion`.
- **Produção escalonada:** escrever e revisar 100% em **PT-BR** nesta etapa; traduções EN/JA do roteiro ficam estritamente reservadas para pós-*script freeze* (Fase 4B).

#### Scenario: Auditoria narrativa antes de avançar para o QA Gate
- **GIVEN** que o rascunho de `game/chapters/ch00_prologue.rpy` foi finalizado
- **WHEN** o revisor aplica o checklist *Anti-AI-Slop*
- **THEN** nenhuma caixa de diálogo PODE exceder 3 frases curtas
- **AND** nenhuma linha de impacto PODE usar `with vpunch`/`with hpunch` fora de `dj_impact(...)`
- **AND** cada opção da Escolha 1 DEVE gerar 1–2 falas de reação distinta imediata antes de reconvergir
