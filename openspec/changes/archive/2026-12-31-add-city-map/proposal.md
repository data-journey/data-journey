# Proposta: mapa da cidade e café

**Situação:** feita com a autorização do criador para seguir com as recomendações (2026-12-28); ele jogou e aprovou o mapa andável (2026-12-31). Decisões S13a a S13d (`openspec/changes/plan-python-chapters/gdd-bloco4.md`); item 7 da ordem dos sistemas.

## O que muda
- **Mapa de manhã,** com o dia no alto e 3 lugares: Casa, Padaria da esquina e Trabalho.
- **O boneco anda** pela rua e dentro dos lugares, por teclado ou clique.
- **Café:** 1 visita por manhã, com a Dalva. As 5 manhãs do Cap. 1 estão em `game/chapters/ch01_cafe.rpy`.
- **Trabalho** é o único que segue a história.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| M1 | Casa abre os Desafios de treino, por enquanto | A área de Estudos e a "Revisão surpresa" são outra mudança (tarefa D4 do plano) |
| M2 | O mapa vem antes do cartão de abertura do episódio | É a ordem do spec: visitas, depois o episódio |
| M3 | A barra do alto fica escondida até o Trabalho | Ela mostraria o episódio do dia anterior |

## Mapa andável (2026-12-31, pedido do criador)
Substitui o mapa provisório de cartões. 4 cenários: rua, casa, padaria e estúdio.

| # | Escolha | Motivo |
| :-- | :--- | :--- |
| W1 | Setas, WASD ou clique; porta abre ao pisar; Enter, Espaço ou clique usam a mesa e o balcão | Uma ação só para aprender: andar |
| W2 | Atalhos Casa, Padaria e Trabalho sempre no alto | O mapa abre 5 vezes no Cap. 1; andar não pode virar obrigação |
| W3 | Depois do café, o boneco volta para a rua | As cenas do café terminam com ele saindo |
| W4 | No capítulo, o estúdio fica vazio de manhã. As quatro só passeiam em "Protótipos > Mapa andável" | A abertura de cada episódio diz quem já chegou; ver alguém antes contradiz a cena |
| W5 | Carregar um save feito no mapa volta à entrada do cenário | O mapa não dá pontos nem itens; nada se perde |

**Arte:** originais em `art/raw/map/`. No jogo, `game/images/map/`: 1 fundo 1920x1080 por cenário e 1 folha `<nome>_walk.png` por pessoa, com 3 colunas (passo, parado, passo) por 4 linhas (baixo, esquerda, direita, cima), quadros de 72x104 e pés na linha 100.
**Colisão, portas e áreas de clique:** `WALK_SCENES`, em `game/engines/story/city_map.py`. Trocar um fundo exige conferir essas posições.

Os pontos dos treinos extras seguem a regra que já existe (até +2 por mentora, uma vez por save, somados ao carregar o save). A visita em si não dá pontos.

## Fora desta mudança
Ligação das manhãs aos episódios 1.3, 1.5, 1.7 e 1.8 (entra com cada episódio), área de Estudos e "Revisão surpresa".
