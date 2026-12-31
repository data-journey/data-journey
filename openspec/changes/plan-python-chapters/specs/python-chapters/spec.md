# Delta Spec (rascunho): Capítulos de Python, Estudos e mapa do jogo

## 1. Mapa do jogo
**Regra (criador, 2026-12-27):** o jogo vai até o fim do currículo, e o jogador termina sabendo de verdade. A duração se ajusta ao conteúdo; não se corta conceito para caber em horas.

O mapa vigente (49 episódios mais os finais, 7 semanas, 1 capítulo por semana) está em `openspec/specs/learning-curriculum/spec.md`; os conceitos por episódio, em `openspec/specs/story-script/spec.md`, seção 8.

- **Entrega por capítulo:** cada capítulo sai jogável e testado antes do próximo. Do Cap. 3 em diante, o número de episódios é revisto na entrada do capítulo.
- **Custo:** são 98 desafios (2 por episódio). O tempo gasto no Cap. 1 é anotado para prever o resto.

## 2. Regras contra o cansaço
Mais horas no total, nunca episódios mais pesados:
- Episódio de 15–25 min, com **2 desafios** (digitar é mais lento que clicar; o Cap. 0 tem 3) e um bom ponto de parada no fim.
- 1 conceito novo por desafio e até 4 painéis por conceito.
- No máximo ~6 min seguidos sem história ou escolha.
- Digitação em degraus, blocos e resultado do teste: regras em `openspec/specs/in-game-tech-engines/spec.md`, motor de Python.
- O tipo de tarefa varia: completar, consertar, prever a saída, escrever.
- O último desafio de cada capítulo não ensina nada novo: junta tudo.

## 3 e 4. Trilha e história
Substituídas em 2026-12-27 pelo roteiro detalhado: `openspec/specs/story-script/ch01.md` e `ch02.md` (9 episódios cada). A base de dados continua sendo `players` e `items`, com sujeira real. Os arquivos são simulados: o código do jogador nunca toca o disco.

## 5. Relacionamento e imersão
- **Lia (condutora):** medo de não ser boa o bastante. A história do Ctrl+V vira o Bond Event 1. No episódio 2.9, é uma ideia dela que salva o relatório, e a Yara reconhece isso do jeito dela.
- **Yara (contraponto):** quem promete não quebrar nada dá medo a ela. O Bond Event 1 mostra um pedaço do motivo, sem contar tudo.
- **Memória:** cada episódio retoma ao menos 1 escolha anterior (`ch00_lia_reply`, `ch00_farewell`, `ch00_lobby_focus`, `ch00_first_impression`).
- **Tempo livre:** 1 escolha por episódio, entre 2 lugares; regras em `openspec/specs/office-life-hub/spec.md`.
- **NekoSlack:** 1 conversa por episódio em que o jogador responde.
- **O código aparece na história:** o relatório que o jogador consertou é usado em cena por alguém.
- **Afinidade:** máximo por capítulo em `openspec/specs/story-script/spec.md`, seção 7.

## 6. Área de Estudos (evolução do menu "Desafios")
Uma linha por conceito, com:
1. **Ler:** a nota do Caderno com os painéis.
2. **Praticar:** desafio da história (repetir) e prática extra.
3. **Ir além:** links oficiais.

- **Liberação (aprovada em 2026-12-28):** nota, prática e desafio de um assunto abrem quando o episódio dele termina. Os links oficiais ficam sempre abertos.
- Conteúdo em dados por capítulo: publicar um tema novo não exige tela nova.
- A prática nova não paga afinidade; o Rank é a recompensa. Os 2 extras atuais continuam como estão.
- Link abre no navegador só depois de confirmação. O jogo continua 100% offline: nenhum desafio depende de link.
- O link segue o idioma do jogo (`pt-br`, `ja` ou inglês).

| Tema | Link (testado em 2026-12-27) |
| :--- | :--- |
| Começar | `https://docs.python.org/pt-br/3/tutorial/index.html` |
| Variáveis e textos | `https://docs.python.org/pt-br/3/tutorial/introduction.html` |
| `if`, `for` e funções | `https://docs.python.org/pt-br/3/tutorial/controlflow.html` |
| Listas e dicionários | `https://docs.python.org/pt-br/3/tutorial/datastructures.html` |
| Erros | `https://docs.python.org/pt-br/3/tutorial/errors.html` |
| Classes | `https://docs.python.org/pt-br/3/tutorial/classes.html` |
| Ver o código rodar passo a passo | `https://pythontutor.com/` |
| Instalar o Python | `https://www.python.org/downloads/` |

## 7. Protótipo do editor digitado (primeira entrega técnica)
Validar antes do roteiro:
- laço infinito para sozinho, com aviso da mentora, sem travar o jogo;
- só comandos permitidos rodam (sem disco, rede ou `import`);
- erro de Python vira frase curta no idioma do jogador, com a linha marcada;
- com um campo por linha, acentos, `Tab`, `Enter`, copiar e colar funcionam;
- "Montar com blocos" resolve o mesmo desafio e guarda o rascunho dos dois modos;
- salvar e carregar mantém o texto digitado;
- 2 iniciantes completam o desafio 1.1A sem ajuda.

## 8. Revisão-relâmpago da Lia (pedido do criador, 2026-12-27)
De vez em quando a Lia aparece e propõe revisar um assunto sorteado entre os que o jogador **já concluiu**.

- **Quando:** a partir do Cap. 1, no começo do episódio ou no tempo livre. Nunca durante um desafio nem em cena tensa ou emotiva.
- **Frequência:** no máximo 1 por episódio, com chance de 50%. Depois de 2 episódios sem aparecer, vem garantida: é o "pity" da Lia, e ela faz piada com isso.
- **Sorteio:** entre os conceitos concluídos, com mais peso para os que o jogador fez com mais dicas ou não vê há mais tempo. Não repete o último sorteado.
- **Opcional:** "Bora!", "Outro assunto" (1 novo sorteio) ou "Agora não". Recusar não custa nada.
- **Tamanho:** 1 a 2 min, 3 perguntas curtas: prever a saída, achar a linha errada, escolher o pedaço que falta.
- **Erro:** a Lia explica em 1 frase, com botão para a nota do Caderno, e o assunto volta a ter mais chance.
- **Recompensa:** falas e adesivos da Lia no notebook, sem afinidade (evita farm e desequilíbrio com a Yara).
- **Repetição:** mínimo de 6 perguntas por conceito, para a segunda revisão não ser igual à primeira.
- **Sob demanda:** o mesmo sorteio fica em Estudos, no botão "Revisão surpresa".
- **Técnica:** serviço em Python puro com testes; o sorteio fica no save, para rollback e load não trocarem o assunto.

#### Scenario: Sorteio só com o que já foi feito
- **GIVEN** que o jogador concluiu só os 3 conceitos do Cap. 0
- **WHEN** a Lia propõe uma revisão no episódio 1.1
- **THEN** o assunto DEVE ser um desses 3
- **AND** "Agora não" DEVE seguir a história sem perda nenhuma

## 9. Escopo e ordem do Cap. 1 (proposta do agente; o criador decide no bloco 5)
**Onde o projeto está no ciclo de vida:** fase 3, Vertical Slice. Os Gates 3A e 3B estão abertos: falta o playtest do Cap. 0. Até lá, dá para planejar, escrever e prototipar com arte provisória. Arte final e produção em série esperam.

| Ordem | Sistema | Prioridade | Pronto quando |
| :-- | :--- | :--- | :--- |
| 1 | Editor em degraus, "Esperado" e "Saiu" | Must Have | 2 iniciantes concluem o 1.1 A sem ajuda |
| 2 | Montar com blocos | Must Have | o mesmo desafio é concluído sem teclado |
| 3 | Roda de perguntas e histórico | Must Have | carregar e voltar mantêm as perguntas feitas |
| 4 | Save por episódio e passagem do Cap. 0 | Must Have | um save real do Cap. 0 entra no 1.1 |
| 5 | NekoSlack | Must Have | a conversa do 1.1 roda na tela própria |
| 6 | Tempo livre e convite de Bond Event | Must Have | o convite da Lia aparece e a cena vem no fim do episódio |
| 7 | Mapa da cidade e café com a Dalva | Should Have | as 3 paradas funcionam por mouse e teclado |
| 8 | Resumo ao voltar | Should Have | aparece depois de 3 dias e nunca antes |

Nada desta lista é cortado (criador, 2026-12-28). "Should Have" só indica o que é feito por último; se o custo passar do previsto, o prazo aumenta.
