# Proposta: correções da revisão do Capítulo 2

## Por quê
Em 2027-01-01, seis agentes revisaram o Capítulo 2 (PRs #34 a #42): código, processo, narrativa, falas, UI/UX e arte. A história fecha e os saves não quebram, mas há telas que escondem conteúdo, diagnósticos que acusam o erro errado, furos de continuidade e arte que contradiz a lição. O auditor de processo reprovou o fechamento do capítulo.

Esta mudança junta os achados num contrato só, sem repetições, e diz quem resolve cada um.

## O que muda
- **Grupo A (`CH2-A`)**: o que impede o criador de jogar o capítulo direito.
- **Grupo B (`CH2-B`)**: desafios (validação, dicas e testes).
- **Grupo C (`CH2-C`)**: telas.
- **Grupo D (`CH2-D`)**: história e continuidade.
- **Grupo E (`CH2-E`)**: falas.
- **Grupo F (`CH2-F`)**: arte e som.
- **Grupo G (`CH2-G`)**: processo, versão e documentos.

Os requisitos estão em `specs/ch02-review-fixes/spec.md`. As tarefas estão em `tasks.md`.

## Decisões
O criador pediu em 2027-01-01 para detalhar e fechar tudo numa branch `fix/`. As decisões que os agentes deixaram abertas seguem a recomendação deles. Qualquer uma pode ser revertida antes do merge.

| # | Decisão | Escolha |
| :-- | :-- | :-- |
| 1 | Nome do erro no terminal | Nome técnico antes da frase amigável, em todos os desafios digitados |
| 2 | Dica 3 | Mostra a linha real com uma lacuna; o cartão de missão fica como está |
| 3 | Bond Event Lia 1 visto depois do 2.7 | Variante em que ela reconhece a confissão |
| 4 | Quando acontece Lia 2 | Só no sábado de manhã, antes da última mensagem da Íris |
| 5 | Escolha do crédito no 2.9 | A Yara pergunta "Quem assina isto no relatório?" |
| 6 | Contagem do Mega Evento | O Bento diz "seis semanas" na segunda e "cinco" na sexta |
| 7 | Escolhas com ilustração na tela | O menu vai para baixo, no lugar da caixa de fala |
| 8 | Fim do capítulo | Save automático e aviso melhor agora; cartão final antes do release |
| 9 | Número na tampa das ilustrações | Texto por código, como já faz o objeto `pizza_lid_marked` |
| 10 | Luz automática do 2.8 | O cenário fica; o ajuste é só na ilustração |
| 11 | Objetos citados e sem arte | Mapa e projetor serão desenhados; pôster e onze relógios saem do texto |
| 12 | Acabamento dos cenários antigos | Adiado para a Fase 4 |
| 13 | Música do incidente | Faixa provisória feita por `tools/make_bgm.py` |
| 14 | Código parecido dos 18 desafios | Não mexer agora: as classes de Session estão fixadas nos saves |

## Fora de escopo
- **Publicar.** Tag, GitHub Release e itch.io dependem do playtest e de OK do criador.
- **Playtest.** Só uma pessoa jogando fecha os Gates 3A e 3B.
- EN e JA das cenas (esperam o *script freeze*), gerar por tabela os 18 desafios e refazer os cenários diurnos.

## Riscos
- **Conta das 340.** `9h02`, `4.812`, `5.152`, `118` e `458` sustentam o mistério e não podem mudar.
- **Saves.** Nenhum módulo de Session ou dataclass salva pode mudar de lugar.
