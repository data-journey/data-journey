# Proposta: mapa da cidade e café

**Situação:** feita com a autorização do criador para seguir com as recomendações (2026-12-28); falta ele jogar. Decisões S13a a S13d (`openspec/changes/plan-python-chapters/gdd-bloco4.md`); item 7 da ordem dos sistemas.

## O que muda
- **Mapa de manhã,** com o dia no alto e 3 lugares: Casa, Padaria da esquina e Trabalho.
- **O boneco anda sozinho** pela rua até o lugar clicado. Clique ou Enter no caminho faz ele chegar na hora.
- **Café:** 1 visita por manhã, com a Dalva. As 5 manhãs do Cap. 1 estão em `game/chapters/ch01_cafe.rpy`.
- **Trabalho** é o único que segue a história.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| M1 | Casa abre os Desafios de treino, por enquanto | A área de Estudos e a "Revisão surpresa" são outra mudança (tarefa D4 do plano) |
| M2 | O mapa vem antes do cartão de abertura do episódio | É a ordem do spec: visitas, depois o episódio |
| M3 | A barra do alto fica escondida até o Trabalho | Ela mostraria o episódio do dia anterior |
| M4 | Mapa provisório em SVG próprio (`images/backgrounds/city_map.svg`); as outras artes seguem provisórias | As imagens definitivas entram sozinhas nos caminhos `images/backgrounds/city_map.png`, `corner_bakery.png`, `player_bedroom.png`, `images/characters/dalva_*.png` e `images/map/player_token.png` |
| M5 | O cartão fica do outro lado da rua, com a ponta virada para a porta. O clique vale no prédio, na rua em frente e no cartão | O cartão solto no meio do cenário não se ligava a lugar nenhum |

**Posições do mapa provisório (1920x1080):** portas em x = 330, 960 e 1590, com o boneco parado em y = 672; centro da rua em y = 800 (`STREET_Y`); cartões entre y = 900 e 1040; dia no alto, no centro. Sem texto na imagem.

**Novo rumo (criador, 2026-12-30):** o mapa vai ser 8-bit visto de cima, com o boneco andando também dentro dos lugares. Depende de decisões do criador; até lá vale este mapa provisório.

Os pontos dos treinos extras seguem a regra que já existe (até +2 por mentora, uma vez por save, somados ao carregar o save). A visita em si não dá pontos.

## Fora desta mudança
Ligação das manhãs aos episódios 1.3, 1.5, 1.7 e 1.8 (entra com cada episódio), área de Estudos, "Revisão surpresa" e arte definitiva.
