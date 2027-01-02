# Roteiro (screenplay): as falas dos desafios

Todo texto que o jogador lê **dentro de um desafio** fica num lugar só: `game/engines/screenplay/`.
O Cap. 0 é 1 arquivo; do Cap. 1 em diante, cada capítulo é uma pasta com 1 arquivo por episódio. As falas seguem a ordem da tela.

```
game/engines/screenplay/
  lines.py        as peças: say, line, step, walkthrough, ChallengeLines
  chapter_00.py   Cap. 0: BACKPACK_FILTER, LOOP_SUM, FIX_FUNCTIONS
  chapter_01/     Cap. 1: ep1.py (GREETING_LABEL, WELCOME_MESSAGE) … ep6.py (HOURLY_TOTAL, PARTY_LIST)
  training.py     modo treino: EVENT_FILTER, SR_STOCK
```

> As falas da **história** (cenas entre os desafios) não ficam aqui: elas ficam no `.rpy` do capítulo,
> em `game/chapters/`. O roteiro cobre só o que aparece no Notebook.

## As peças

| Peça | Para quê | Exemplo |
|---|---|---|
| `say(MENTOR_X, pt_br=…, en=…, ja=…)` | Fala com dono. O nome não entra no texto: o painel já mostra a mentora | dicas, fala antes do 1º teste |
| `line(pt_br=…, en=…, ja=…)` | Texto sem dono | título, enunciado, reações a erro |
| `step(foco, pt_br=…, en=…, ja=…)` | Um passo do passo a passo, só a ideia | `step(SLOT_RETURN, pt_br="…")` |
| `walkthrough(step(…), step(…))` | Junta os passos na ordem; o painel mostra "PASSO N/M" | campo `walkthrough=` |
| `ChallengeLines(…)` | Junta todas as falas de um desafio | `LOOP_SUM = ChallengeLines(...)` |

Não escreva o nome de quem fala nem "Passo 2 —" no texto: a tela já mostra os dois.

## Anatomia de um desafio no roteiro

```python
LOOP_SUM = ChallengeLines(
    title=line(pt_br="Quanto Rende a Venda?", en="How Much Does It Sell For?", ja="売ればいくら？"),
    # Enunciado: sempre 3 linhas (\n) — a situação, "Resultado certo: …" e o que fazer na tela.
    prompt=line(pt_br="O financeiro quer…\nResultado certo: `sell_total(items)` devolve 35.\nTroque os ajustes…", en="…", ja="…"),
    # Cartão de Missão (abre sozinho na 1ª entrada; botão "Missão" reabre). A tabela da mochila
    # e o resultado esperado vêm do motor (`briefing_column` / `expected_lines`), nunca daqui.
    briefing=briefing(
        situation=line(pt_br="O financeiro quer o ouro dos itens C…", en="…", ja="…"),
        concept=line(pt_br="O `for item in items:` roda o bloco…", en="…", ja="…"),  # 2–3 linhas
        example="total = 0\nfor coin in [3, 4]:\n    total += coin",  # mini-exemplo que não entrega a resposta
        controls=line(pt_br="Clique numa linha ► para trocar o código…", en="…", ja="…"),
        note_id=NOTE_LOOP_ACCUMULATOR,  # nota do Caderno ("Ver no Caderno")
    ),
    pretest=say(MENTOR_LIA, pt_br="Já deixei a função montada…", en="…", ja="…"),  # antes do 1º teste
    hints={
        1: say(MENTOR_LIA, …),   # dica 1: o conceito
        2: say(MENTOR_YARA, …),  # dica 2: o andaime
        3: say(MENTOR_LIA, …),   # dica 3: a cola com buraco
    },
    walkthrough=walkthrough(      # destrava depois da dica 3 + 1 teste errado
        step(SLOT_TOTAL_INIT, pt_br="A função devolve UMA soma…", en="…", ja="…"),
        step(SLOT_CONDITION, …),
    ),
    feedback={                    # 1 reação por código de erro + 2 de aprovação
        ERR_ACCUMULATOR_RESET: line(pt_br="Olha a coluna Obtido…", en="…", ja="…"),
        FEEDBACK_PASS_HIGH: line(…),  # passou com S ou A
        FEEDBACK_PASS_B: line(…),     # passou usando a cola
    },
)
```

**Foco do passo** (`step(foco, …)`): é o slot ou a linha que a tela destaca enquanto a Lia explica
(`SLOT_*` no desafio de laço, `LINE_*` no de consertar código). Use `None` quando o passo não aponta para nada
(é o padrão: `step(pt_br=…)`).

**Quem reage a cada erro:** as reações em `feedback` são `line(...)` porque a mentora e a expressão vêm de
`ERROR_MENTOR_DISPATCH`, em `challenges/<desafio>/rules.py`. Para trocar quem fala, mude lá, não no texto.

## Ajustar uma fala

1. Abra `game/engines/screenplay/<capitulo>/ep<n>.py` (no Cap. 0, `chapter_00.py`) e ache o desafio (cada um tem um comentário
   `# Desafio N — …` em cima).
2. Mude o texto nos **3 idiomas**. Se só tiver o PT-BR pronto, mantenha EN/JA coerentes até a tradução final.
   O teste barra idioma vazio.
3. Rode `python -m unittest tests.test_screenplay` (ou o QA Gate).

Cuidados:
- Fala de desafio deve caber em 1–3 linhas na caixa do mentor e seguir os Voice Cards
  (`openspec/specs/narrative-and-characters/spec.md`).
- Nomes de função, coluna e valor ficam em inglês e entre crases: `` `total += item["sell_gold"]` ``.
- Números nas falas (ex.: "Resultado esperado: 35") precisam bater com os dados em `data/datasets.py`.
  Se os itens mudarem, revise as falas.
- **Dica 3 é cola com buraco:** mostra a linha com `___` no pedaço que é o conceito novo e nunca a resposta inteira.
  Quem ainda travar tem o passo a passo. `tests/test_challenge_fairness.py` reprova dica 3 que não acrescenta nada à 2.
- Strings longas podem ser quebradas em pedaços dentro de parênteses; o Python junta tudo:
  ```python
  pt_br = (("Primeira parte da frase, segunda parte."),)
  ```

## Criar o roteiro de um desafio novo

1. No arquivo do episódio (`chapter_NN/epN.py`; crie o arquivo ou a pasta se ainda não existir), declare uma `ChallengeLines`
   com título, enunciado, `pretest`, as dicas 1–3, o passo a passo e uma reação por código de erro,
   mais `FEEDBACK_PASS_HIGH` e `FEEDBACK_PASS_B`.
2. Importe os códigos `ERR_*` e os focos (`SLOT_*`/`LINE_*`) de `challenges/<desafio>/rules.py`
   (ou de `challenges/shared/item_code.py`, se forem compartilhados). Nunca escreva o código do erro como texto.
3. No `content.py` do desafio, só plugue:
   ```python
   from engines.screenplay.chapter_01.ep7 import MEU_DESAFIO

   MEU_DESAFIO_DEFINITION = ChallengeDefinition(
       ...,
       title=MEU_DESAFIO.title,
       prompt=MEU_DESAFIO.prompt,
       hints=MEU_DESAFIO.hints,
       pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
       pretest_message=MEU_DESAFIO.pretest,
       walkthrough=MEU_DESAFIO.walkthrough,
       briefing=MEU_DESAFIO.briefing,
   )
   # e na variante (ou no atributo do motor): feedback_messages=MEU_DESAFIO.feedback
   ```
4. Acrescente o desafio em `REQUIRED_FEEDBACK` e nas listas de `tests/test_screenplay.py`. O teste confere
   que todo erro com mentora definida tem fala.

## Rótulos curtos da tela (`screenplay/ui_labels.py`)

O que não é fala de mentora, mas o jogador lê, também é roteiro: por que "Entregar" está travado
(`BLOCKER_*`), "antes/dentro/depois do for" (`POSITION_LABELS`),
a coluna "Entrou?" (`ENTERED_LABELS`) e o nome de cada caso de teste (`CASE_LABELS`). Cada tabela é
chaveada pelo id que vem de `rules.py`; o `tests/test_review_invariants.py` confere os 3 idiomas e que
todo id tem rótulo.

## Reaproveitar fala (modo treino e variantes)

Um extra que usa a mesma tela de um desafio do capítulo **referencia** a fala, nunca copia:

```python
ERR_INVALID_DRAFT: LOOP_SUM.feedback[ERR_INVALID_DRAFT],
```

O `EVENT_FILTER` vai além: o `feedback` dele só tem as reações que mudam, e o `event_filter.py` junta com as
do Filtro de Mochila (`{**CH00_FILTER_VARIANT.feedback_messages, **EVENT_FILTER.feedback}`).

## Mentora nova

Para uma mentora nova falar no roteiro, adicione o nome dela em `SPEAKER_NAMES` (`screenplay/lines.py`),
com a constante `MENTOR_*` declarada em `core/mentors.py`. Um `say()` com mentora desconhecida falha na hora
(`KeyError`), em vez de aceitar um nome errado.
