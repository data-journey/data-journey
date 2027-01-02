# Percursos do piloto automático, episódios 1.1 a 2.9

Um script joga o episódio de verdade no Ren'Py, sem teclado nem pessoa. Ele prova que o episódio chega ao fim; não prova que é divertido, claro ou do tamanho certo. Dados tirados dos registros de 2026-12-28 (1.7 a 1.9: 2026-12-30).

| Episódio | Percursos que chegaram ao fim | Desafios | Pontos no fim (Yara / Lia) |
| :-- | :-- | :-- | :-- |
| 1.1 | A, B, C, D, E | 2 com Rank S | 0 / 0 |
| 1.2 | A, B, C, D, E | 2 com Rank S | A 2 / 0 · B 0 / 2 · C, D, E 1 / 1 |
| 1.3 | A, B, C, D, E | 2 com Rank S | 0 / 0 |
| 1.4 | A, B, C, D, E | 2 com Rank S | 0 / 2 |
| 1.5 | A, B, C, D, E | 2 com Rank S | 0 / 2 |
| 1.6 | A, B, C, D, E | 2 com Rank S | A 1 / 2 · B a E 0 / 3 |
| 1.7 | A, B, C, D, E | 2 com Rank S | 0 / 2 |
| 1.8 e 1.9, em sequência | A, B, C, D, E | 4 com Rank S | 2 / 2 (começa com 2 / 2) |
| 2.1 | A, B, C, D, E | 2 com Rank S | 2 / 2 (começa com 2 / 2) |
| 2.2 | A, B, C, D, E | 2 com Rank S | A e E 4 / 2 · B e D 2 / 4 · C 3 / 3 (começa com 2 / 2) |
| 2.3 | A, B, C, D, E | 2 com Rank S | 2 / 2 (começa com 2 / 2) |
| 2.4 | A, B, C, D, E | 2 com Rank S | 2 / 2 (começa com 2 / 2) |
| 2.5 | A, B, C, D, E | 2 com Rank S | 2 / 2 (começa com 2 / 2) |
| 2.6 | A, B, C, D, E | 2 com Rank S | 3 / 2 ou 2 / 3 (começa com 2 / 2) |
| 2.7 a 2.9 | A, B, C, D, E | 6 com Rank S | 2 / 4 (começa com 2 / 2) |

- **A e B:** escolhas diferentes. **C:** salva no meio do chat. **D:** carrega esse save e vai até o fim. **E:** volta atrás numa escolha, para conferir que nada soma duas vezes.
- Nos episódios 1.4 a 1.7 o percurso começa com 2 pontos da Lia, para o convite do Bond Event poder aparecer.
- **Em sequência, depois da revisão:** 1.1 até 1.6, em três trechos seguidos (1.1 a 1.2, 1.3 a 1.4, 1.5 a 1.6), cada um passando sozinho para o episódio seguinte.
- Nenhum percurso registrou erro do Ren'Py.
- **1.7:** o percurso D também salva e carrega no meio do desafio B, e o texto e o recuo voltam iguais. O A aperta Tab e Shift+Tab de verdade nos 2 modos do editor.
- **1.8 e 1.9:** os 3 nomes da função aparecem nos desafios. O D salva e carrega no meio do 1.8 A, e o texto, o recuo e o nome voltam iguais. B, C e D passam no café e A e E vão direto ao trabalho. O cargo termina em Estagiário Sobrevivente. O A aceita o Bond Event da Yara e o E, o da Lia.
- **2.1:** o percurso D salva e carrega no chat e no meio do desafio A, e o texto digitado volta igual. Nenhuma escolha mudou os pontos. A e B passam na copa; C, D e E, na sala de servidores.
- **2.2:** as 3 opções de `ch02_method` pagam 2 pontos. O D salva e carrega no chat e no desafio A. O A aceita o Bond Event da Yara e o E, o da Lia.
- **2.3:** nenhuma escolha mudou os pontos. O E começa no 2.2 e passa sozinho para o 2.3, pela história principal. O D salva e carrega no chat e no desafio A. O A e o E aceitam um Bond Event.
- **2.4:** jogado sem janela (`SDL_VIDEODRIVER=dummy RENPY_RENDERER=sw`), porque a tela do computador estava bloqueada. Nenhuma escolha mudou os pontos. O E começa no 2.3 e passa sozinho para o 2.4. O D salva e carrega no chat e no desafio A. O A aceita o Bond Event da Lia e o E, o da Yara.
- **2.5:** também sem janela. Nenhuma escolha mudou os pontos. O E começa no 2.4 e passa sozinho para o 2.5. O D salva e carrega no chat e no desafio A. O A aceita o Bond Event da Yara.
- **2.6:** também sem janela. Só a pausa do café paga, 1 ponto. O E começa no 2.5 e passa sozinho para o 2.6. O D salva e carrega no chat e no desafio A.
- **2.7 a 2.9:** também sem janela, os três episódios em sequência. Nenhuma escolha mudou os pontos; a Lia ganha os 2 fixos em todos. O E começa no 2.6 e passa sozinho para o 2.7. O D salva e carrega no chat e no desafio 2.8 A. A e B aceitam Lia 2 no 2.8 e Yara 2 no 2.9; C aceita só Lia 2. Os Bond Events foram liberados pelo piloto, e não por pontos ganhos desde o Cap. 0. Repetido depois das correções da revisão, com registro da música e da chuva em cada cena. Um sexto percurso, F, aceita Lia 2 só no 2.9 e vê a padaria no sábado, depois do gancho.
- Não medido: teclado de verdade e duração com uma pessoa lendo.

## 2027-01-01 · `tools/autopilot.py`
O piloto virou ferramenta do repositório. Do 2.1 ao fim do conteúdo, 3 percursos (um por coluna de opções), 18 desafios resolvidos pelos blocos em cada um, todas as perguntas das rodas. Os 3 chegaram ao fim. Lia 2 toca no sábado às 6h10 e a mensagem "Segunda-feira eu desço" é a última cena. Não cobre salvar e carregar no meio nem voltar atrás: isso foi provado nos percursos C, D e E acima.
