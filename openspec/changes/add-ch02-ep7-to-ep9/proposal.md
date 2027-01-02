# Proposta: fim do Capítulo 2 (episódios 2.7, 2.8 e 2.9) e os dois Bond Events de Rank 2

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep6`.

## O que muda
- **Três episódios na história principal:** `game/chapters/ch02_ep7.rpy`, `ch02_ep8.rpy` e `ch02_ep9.rpy`. Cada um começa quando o anterior termina. O texto está em `openspec/specs/story-script/dialogue/ch02-ep7.md` a `ch02-ep9.md`.
- **Bond Events:** Lia 2, "Pasta feia" (convite a partir do 2.8), e Yara 2, "Em homologação" (a partir do 2.9), sempre depois do Rank 1 da mesma mentora.
- **Executor de Python:** aceita `class`, `self`, uma classe mãe, `super().__init__` e `raise`. Ganha duas mensagens: erro levantado pelo jogador e parênteses com dado demais ou de menos.
- **Guia Mangá:** notas de classe, método, herança, `super()` e `raise`, 4 quadros cada.
- **Arte:** sala de dados à noite, padaria na chuva, duas ilustrações, a tampa da pizza, a fita da copa (2.3) e as versões noturnas do quarto, do corredor, da copa e da sala de reunião.
- **Som:** música da madrugada, chuva em loop e elevador, feitos por `tools/make_bgm.py` e `tools/make_sfx.py`.
- **Estado:** `ch02_credit` guarda de quem ele disse que foi a ideia.

## Pontos de afinidade
Lia +2 fixos no "Boa, Lia", para todo jogador. Nenhuma escolha dos três episódios paga pontos.

## Desafios
| Desafio | Conceito novo | O que ele escreve |
| :-- | :--- | :--- |
| 2.7 A (`player_mould`) | `class`, `__init__` e `self` | as linhas 5 e 6, que guardam nível e país na ficha |
| 2.7 B (`player_answers`) | método | o `return` da linha 6, com `self.days` |
| 2.8 A (`suspect_account`) | herança | a classe mãe, na linha 4 |
| 2.8 B (`call_mother`) | `super().__init__` | a linha 6, com o nome e os dias |
| 2.9 A (`stop_report`) | `raise` com recado | a linha 4, dentro do `if` |
| 2.9 B (`same_second`) | nenhum: junta 2.4 e 2.6 | as linhas 4, 5 e 6 |

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | No 2.8 B, `player.py` limpa o nome e um teste traz espaços | Copiar a linha da mãe passaria nos testes sem usar `super()` |
| E2 | No 2.8 e no 2.9, o Bond Event toca antes do gancho | A padaria é às 6h10, e o gancho do 2.8 é às 9h |
| E3 | O 2.8 só convida para Lia 2 | Lia 1 é sobre pizza fria, e a cena acabou de ter pizza quente |
| E4 | Ninguém convida no 2.3, no 2.5 e no 2.7; no 2.4 o evento toca antes do gancho | O 2.3 e o 2.5 são de dia; o 2.7 emenda na madrugada do 2.8; o gancho do 2.4 é às 3h07 |
| E5 | O total do script é 5.152 contra 4.812 da Íris | A diferença é 340, a mesma de 458 menos 118 |
| E7 | No terceiro teste do 2.8 B, `player.py` guarda os dias em outra gaveta | Copiar as linhas da mãe, mesmo limpando o nome, quebra; `super()` acompanha |
| E8 | Rank S aceita 4 testes reprovados com 2 linhas e 5 com 3 linhas | Mesma regra dos outros desafios |
| E9 | A lista da Íris é de quarta, e ela reconta na sexta; as 340 passam pelo corte por não terem primeiro dia de jogo (aprovado em 2027-01-01) | Com o arquivo de segunda, a diferença se explicava por arquivo velho |
| E10 | Lia 2 aceita no 2.9 toca depois do gancho, no sábado às 6h10 (aprovado em 2027-01-01) | Antes do gancho, a manhã vinha antes da noite |
| E11 | Mapa e café nas manhãs, editor livre e treinos de `None` e `with open` ficam para depois do teste com jogadores; a tradução das cenas espera o PT-BR aprovado (aprovado em 2027-01-01) | Nada obrigatório depende deles |
| E6 | Os sprites da Lia saem nas duas ilustrações | A arte já traz as personagens |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5).
