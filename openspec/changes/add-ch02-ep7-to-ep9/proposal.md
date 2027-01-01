# Proposta: fim do Capítulo 2 (episódios 2.7, 2.8 e 2.9) e os dois Bond Events de Rank 2

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep6`.

## O que muda
- **Três episódios na história principal:** `game/chapters/ch02_ep7.rpy`, `ch02_ep8.rpy` e `ch02_ep9.rpy`. Cada um começa quando o anterior termina. O texto está em `openspec/specs/story-script/dialogue/ch02-ep7.md` a `ch02-ep9.md`.
- **Bond Events:** Lia 2, "Pasta feia" (convite a partir do 2.8), e Yara 2, "Em homologação" (a partir do 2.9), sempre depois do Rank 1 da mesma mentora.
- **Executor de Python:** aceita `class`, `self`, uma classe mãe, `super().__init__` e `raise`. Ganha duas mensagens: erro levantado pelo jogador e parênteses com dado demais ou de menos.
- **Guia Mangá:** notas de classe, método, herança, `super()` e `raise`, 4 quadros cada.
- **Arte:** sala de dados à noite, padaria na chuva, duas ilustrações, a tampa da pizza e a fita da copa (2.3).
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
| E4 | Ninguém convida no 2.5 e no 2.7 | O 2.5 termina de dia; o 2.7 emenda na madrugada do 2.8 |
| E5 | O total do script é 5.152 contra 4.812 da Íris | A diferença é 340, a mesma de 458 menos 118 |
| E6 | Os sprites da Lia saem nas duas ilustrações | A arte já traz as personagens |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5), a música da madrugada e os sons de chuva e de elevador.
