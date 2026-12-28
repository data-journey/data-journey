# Proposta: roda de perguntas e histórico de escolhas

## Por quê
Todo episódio do Cap. 1 tem pelo menos 2 rodas de perguntas, e o 1.1 já começa com uma. Sem a peça pronta, nenhum episódio vira cena. Decisões S5 e S7 (`openspec/changes/plan-python-chapters/gdd-bloco4.md`), aprovadas em 2026-12-28; é o item 3 da ordem dos sistemas.

## O que muda
- **Roda:** a lista volta depois de cada resposta. Pergunta feita ganha `✓` e pode ser repetida; a que ela abre entra logo abaixo; a saída é sempre o último botão, com outra cor.
- **Histórico:** guarda a opção escolhida em qualquer `menu:` e cada pergunta feita, antes da resposta. O chat entra junto com a mudança do NekoSlack.
- **Save:** só os ids das perguntas feitas, em `dj_questions_asked`. A roda não usa `menu:`, então não gera save automático.

## Quando há mais perguntas do que lugar
A tela aceita 6 botões, contando a saída. A roda "À Lia, antes de digitar", do 1.1, pode chegar a 9 perguntas. Regra, sem cortar fala:
1. Pergunta ainda não feita tem prioridade; as já feitas cedem o lugar.
2. Se ainda não couber, as últimas da lista esperam uma vaga.

Custo: numa roda cheia, uma pergunta já feita pode sair da lista e não ser repetida. A resposta continua no Histórico. Das rodas escritas até aqui, só essa passa do limite.

## Peças
| Peça | Onde |
| :-- | :--- |
| Ordem, limite e marcas | `game/engines/story/question_wheel.py` |
| Tela, label e registro no Histórico | `game/screens/dj_question_wheel.rpy` |
| Estado | `game/state/player_state.rpy` |

**Uso no capítulo:** `define` um `QuestionWheel` com as perguntas e `call dj_ask_questions("nome_da_roda", _("Saída"))`. Cada resposta é um `label` que termina em `return`. Perguntas com condição entram em `hidden_ids`. Quem responde fica à esquerda (`at left`), porque a lista ocupa a direita.

## Fora desta mudança
NekoSlack, saves por episódio, mapa e as cenas definitivas do 1.1.
