# Proposta: Menu "Desafios" (modo treino)

## Por quê
O criador quer uma sessão de desafios separada dos capítulos, para o jogador refazer desafios e ganhar mais pontos com Yara, Lia ou outras mentoras.

## Decisões do criador (2026-12-23)
1. Fica no **menu principal**, como modo treino (sem save aberto).
2. **Anti-farm:** cada desafio paga no máximo o teto do Rank (+2 no S), 1 vez; refazer paga só a diferença.
3. **Cada desafio tem a sua mentora** (`definition.mentor_id`); a lista mostra "com Yara" ou "com Lia".
4. **Conteúdo:** os 3 desafios do Cap. 0 + 2 extras novos (1 da Yara com `IF/ELSE`, 1 da Lia com `for`).
5. **Onde ficam os pontos** (o menu roda sem save): opção recomendada aplicada quando o criador disse "pode iniciar". Os pontos ficam em `persistent` e entram em cada save 1 vez por desafio, quando ele continua ou começa um jogo. **Revisado em 2026-12-25 (`G3A-D4`):** só entram em saves que já terminaram o Prólogo; Novo Jogo começa com afinidade zerada.

## O que muda
- Motor puro `game/engines/progression/services/training.py` (`TrainingService`) + `TRAINING_CHALLENGE_IDS` / `DEFAULT_TRAINING` em `registry.py`, com testes.
- Botão "Desafios" no menu principal → tela `dj_training_menu`; liberada ao terminar o Prólogo (`persistent.dj_training_unlocked`).
- `label dj_training_run` roda o desafio em contexto novo; `record_training_completion` grava em `persistent.dj_training_mastery`; `sync_training_points` (em `complete_prologue()`, no fim do Prólogo, e em `config.after_load_callbacks`) entrega os pontos pendentes ao save (`training_delivered`).

## Fora de escopo
- Limite por dia do jogo, escolher a mentora antes do desafio, desafios de arcos futuros.

## Capacidades impactadas
- `progression-and-affinity` (nova fonte de afinidade com teto), `in-game-tech-engines` (peça compartilhada), `ui-ux-wireframes` (menu principal).
