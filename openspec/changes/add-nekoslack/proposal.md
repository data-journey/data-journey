# Proposta: NekoSlack, o chat da empresa

**Situação:** feita com a autorização do criador para seguir com as recomendações (2026-12-28); falta ele jogar. Decisão S6 (`openspec/changes/plan-python-chapters/gdd-bloco4.md`); item 5 da ordem dos sistemas.

## Por quê
Todo episódio do Cap. 1 tem 1 conversa em que o jogador responde. As 9 já escritas misturam mensagem, narração e fala com rosto, então o chat não pode cobrir a cena.

## O que muda
- **Janela à direita:** fica aberta enquanto a cena continua, com a mentora à esquerda e a caixa de texto embaixo.
- **Uma mensagem por clique,** com som curto. Mensagens seguidas da mesma pessoa mostram o nome uma vez.
- **Resposta ali mesmo:** com o chat aberto, as opções aparecem no pé da janela, e a escolhida vira mensagem dele.
- **Histórico:** guarda mensagens e respostas na ordem.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| N1 | Opção que é ação ("Virar o celular pra baixo") não vira mensagem: leva `(is_action=True)` | 4 das opções do Cap. 1 são ações |
| N2 | Reação ("a Yara reage com um ponto") continua só na narração | A piada está na narração; desenhar reações é outra peça |
| N3 | Sem ícone pronto, aparece a inicial na cor da pessoa | Os 8 ícones ainda não existem; ao pôr o arquivo no caminho previsto, ele entra sozinho |
| N4 | Só as últimas mensagens que cabem ficam na janela | A maior conversa do Cap. 1 cabe; o resto está no Histórico |
| N5 | Canal `#manutencao` entra na lista | O 1.8 já usa |
| N6 | Nomes de canal traduzidos em EN e JA | São texto de interface |

## Peças
| Peça | Onde |
| :-- | :--- |
| Mensagens e linhas | `game/engines/story/chat.py` |
| Janela, canais, pessoas e `chat_<nome>` | `game/screens/dj_nekoslack.rpy` |
| Mensagem, espera do clique e respostas | `game/screens/dj_chat_message.rpy`, `dj_chat_line.rpy`, `dj_chat_reply.rpy` |
| Emoji só em mensagem e só da lista fechada | `tools/glyph_check.py` |

## Fora desta mudança
Reler conversas antigas, reações desenhadas, "está digitando", ícones definitivos e as cenas do 1.1.
