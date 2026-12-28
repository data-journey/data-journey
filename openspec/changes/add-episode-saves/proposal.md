# Proposta: save por episódio e passagem do Capítulo 0 para o 1

**Situação:** E1 a E4 aprovadas como recomendado em 2026-12-28; implementada, falta o criador jogar. As regras S9, S10 e a abertura do S11 vêm de `openspec/changes/plan-python-chapters/gdd-bloco4.md`. Item 4 da ordem dos sistemas.

## Por quê
O Cap. 1 tem 9 episódios de 15 a 25 minutos. Hoje:
- o card final do Cap. 0 não leva a lugar nenhum;
- os saves mostram só foto e data, sem episódio nem nome;
- o jogo guarda 10 saves automáticos, mas a página "Auto" mostra 6: os 4 mais antigos ficam escondidos;
- um save automático nasce a cada menu e empurra os antigos para fora.

## Como fica para o jogador
1. **Card final do Cap. 0:** se o Cap. 1 existir no jogo, o botão principal vira "Continuar para o Capítulo 1". Se não existir, o card fica como hoje.
2. **Cartão de abertura:** todo episódio começa com semana, dia, número e título. Um clique, `Enter` ou `Espaço` segue.
3. **Save do episódio:** o jogo salva sozinho enquanto o cartão está na tela. Carregar esse save volta para o cartão.
4. **Tela Salvar / Carregar:** ganha a página "Episódios", com os 10 últimos e rolagem. Todo save novo mostra o episódio e o nome, por exemplo `1.4 • Sentimos sua falta • Samu`.
5. **"Continuar" no menu principal:** não muda. Abre o save mais recente, de qualquer tipo.

## O que passa do Cap. 0 para o Cap. 1
É o mesmo save, então nada é copiado nem convertido.

| Passa | Onde está |
| :-- | :--- |
| Nome do jogador e cargo | `player_name`, `player_role_id` |
| Pontos com a Yara e a Lia | `affinity_points` |
| Rank de cada desafio | `challenge_mastery` |
| Notas do Caderno | `unlocked_notes` |
| As 4 escolhas e o foco no lobby, que o 1.1 lembra | `ch00_first_impression`, `ch00_first_rule`, `ch00_lia_reply`, `ch00_farewell`, `ch00_lobby_focus` |

Depois de "Continuar", voltar (rollback) não atravessa o card: senão daria para refazer o fim do Cap. 0 com o Cap. 1 em andamento.

## Saves do alpha atual
- **Parado no card final:** o botão novo aparece ao carregar.
- **Parado no meio do Cap. 0:** segue até o card, como já acontece hoje entre versões. A história pode voltar ao começo da cena ou do último desafio.
- **Na lista:** saves antigos continuam só com a data, porque o episódio e o nome não foram gravados neles.
- **Dentro do Cap. 1:** a abertura de cada episódio também vira ponto de volta. Sem isso, um save de versão antiga poderia cair no fim do episódio anterior.

## Decisões do criador
| # | Decisão | Recomendação | Alternativa e custo |
| :-- | :--- | :--- | :--- |
| E1 | Jogar o mesmo episódio de novo | Na mesma partida, o save dele é trocado, sem ocupar outro lugar | Guardar todos: repetir um episódio 3 vezes gasta 3 dos 10 lugares |
| E2 | Os 10 lugares com mais de uma partida | Um conjunto só para todas as partidas; os saves manuais ficam fora dele e nunca são empurrados | 10 por partida: precisa de uma tela para escolher a partida |
| E3 | O Cap. 0 tem save de episódio | Não: ele começa antes de o jogador digitar o nome e dura cerca de 20 min. Os saves automáticos e manuais já cobrem | Salvar logo depois do crachá: mais uma linha na lista |
| E4 | O jogador pode salvar por cima na página "Episódios" | Não: ali só se carrega ou apaga, como em "Auto" | Permitir: o próximo episódio empurraria um save que a pessoa fez à mão |

## Peças
| Peça | Onde |
| :-- | :--- |
| Lista de episódios: id, número, semana, dia, título em 3 idiomas; regra de trocar ou empurrar | `game/engines/story/episodes.py`, em Python puro |
| Cartão de abertura | `game/screens/dj_episode_opening.rpy` |
| Label `dj_run_episode_opening(episode_id)`, chamado com `from after_<episode_id>` | mesmo arquivo; usa o `dj_last_step` que já existe |
| Episódio atual e número da partida | `game/state/player_state.rpy`, tipos simples |
| Episódio e nome gravados em cada save | `config.save_json_callbacks`; a lista traduz ao mostrar |
| Página "Episódios" e rolagem em "Auto" | `game/screens.rpy` |
| Botão "Continuar para o Capítulo 1" | `game/screens/chapter_end_card.rpy` |

As cenas do 1.1 ainda não estão no jogo. Para testar, `game/prototype.rpy` ganha 2 episódios de mentira, só em desenvolvimento.

## Provar primeiro
O maior risco é técnico: salvar com o cartão aberto e carregar tem que voltar ao mesmo cartão, sem repetir pontos. Isso é testado no jogo antes de fazer as telas.

## Fora desta mudança
Resumo de 3 linhas ao voltar depois de 3 dias (item 8), cenas do 1.1, mapa, NekoSlack e saves na nuvem.
