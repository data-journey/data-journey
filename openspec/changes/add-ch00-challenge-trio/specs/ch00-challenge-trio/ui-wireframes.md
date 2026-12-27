# Wireframes de UI: Trio de Desafios do Notebook (Cap. 0)

> **Moldura (2026-12-25):** as telas agora são a janela do NekoCode descrita em `openspec/changes/add-notebook-os-frame/proposal.md`. Medidas da moldura, cabeçalho e card da mentora valem de lá e das constantes `DJ_IDE_*` (`game/gui.rpy`). As tabelas dos 3 desafios mostram Esperado e depois Obtido; "Entrou?" mostra sim/não.

> Desenho de UI das telas novas `laptop_loop_challenge` (desafio 2) e `laptop_debug_challenge` (desafio 3), e do indicador de progresso que também entra na tela 1 (`laptop_challenge`). Conteúdo (textos, opções, bugs, falas) vive em `spec.md`, do Level Designer. Este arquivo trata só de layout, estados e contrato tela ↔ Session.
>
> Base: resolução `1920x1080` (`gui.init(1920, 1080)` em `game/gui.rpy`). Medidas em px. Referência viva: `game/screens/laptop_challenge.rpy`.

---

> **Atualização 2026-12-25 (vale sobre o que segue):** as 3 telas e o treino usam a mesma IDE (`dj_ide_window` + `dj_code_editor` + `dj_line_picker` + `dj_terminal_*`). Todo desafio se edita igual: clicar numa linha ► abre as versões dela ali mesmo. Saíram os ajustes S1–S4, as setas ◄ ►, as linhas-fantasma e as tags; o arquivo do desafio 3 é numerado de 1 a 13. Contrato: `CodeEditorSession` (`game/engines/core/code_editor.py`). Detalhes: `openspec/changes/add-notebook-os-frame/proposal.md`.

## 1. Princípio: as 3 telas são irmãs

As telas 2 e 3 copiam o **esqueleto exato** da tela 1, para que trocar de desafio não mexa em nada além do miolo da coluna esquerda e da tabela da direita (o layout não pula):

| Bloco | Tela 1 (existe) | Telas 2 e 3 |
| :--- | :--- | :--- |
| Fundo | `Solid(DJ_DARK_BG)` | igual |
| Container | `vbox` `xpos 36` `ypos 24` `xsize 1848` `ysize 1032` `spacing 16` | igual |
| Barra superior | `frame` `dj_bordered_box(DJ_INK, DJ_DARK_BORDER, 2)` `padding (24,16)`; linha título + linha enunciado (22 px) | igual + indicador do trio (seção 2) |
| Corpo | `hbox` `spacing 20`: esquerda `xsize 850`, direita preenche (978) | igual |
| Coluna esquerda | `frame` `dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, 2)` `padding (22,18)` → miolo 806 de largura | igual, miolo novo |
| CTA Testar | botão ciano largo no pé da coluna esquerda, borda dourada quando há edição pendente | igual (rótulo próprio) |
| Tabela da direita | `frame` `ysize 494` `padding (24,20)` → miolo 930 de largura | **mesmos 494 px**, colunas próprias |
| Card da mentora | preenche o resto da coluna direita (~305–340 px); retrato 140x210; `viewport` na fala; linha final com Maestria + botão de entrega | **igual, sem mudança** |
| zorder | `DJ_ZORDER_LAPTOP_CHALLENGE = 115` | **o mesmo constante** (nunca há 2 telas de desafio abertas) |
| Esc / clique direito | fecha o replay, sai do treino; na história abre o menu do jogo | igual (tela 3: antes fecha o seletor, seção 4.4) |
| Rollback | `key "rollback"`/`"rollforward"` → `NullAction()` | igual |

**Orçamento vertical do corpo:** barra superior = 16 + 47 (linha de botões) + 10 + enunciado (32 por linha) + 16 = **121 px (1 linha) / 153 px (2 linhas)**. Corpo = 1032 − 16 − barra = **895 / 863 px**. Miolo da coluna esquerda (menos padding 18+18) = **859 / 827 px**. Todas as contas abaixo cabem em **827 px** (pior caso, enunciado com 2 linhas em PT-BR). ~~Enunciado com 3 linhas é proibido~~ **Revisto em 2026-12-23 (`add-challenge-mission-briefing`):** o enunciado passa a ter sempre 3 linhas (barra 185 px, miolo 795 px). O orçamento definitivo das colunas será refeito na moldura PixelNeko OS (`add-notebook-os-frame`, tarefa 1.1).

### 1.1 Peças compartilhadas (extrair na implementação)
Para não triplicar ~150 linhas de `.rpy`, as partes iguais viram sub-telas usadas com `use`, cada uma no seu arquivo:

| Arquivo novo | Sub-tela | Conteúdo (hoje dentro de `laptop_challenge.rpy`) |
| :--- | :--- | :--- |
| `game/screens/dj_challenge_header.rpy` | `dj_challenge_header(session, active_lang, screen_name, is_replay, reset_label, reset_confirm_label, reset_alt)` | barra superior inteira: chip `NOTEBOOK`, indicador do trio, título, Caderno, Dica, Resetar/confirmação, Fechar ✕, enunciado. O `confirm_reset` vira `default` da sub-tela. |
| `game/screens/dj_mentor_card.rpy` | `dj_mentor_card(session, active_lang)` (replay lido de `session.is_replay`) | card da mentora com retrato (shake), fala com `viewport`, rótulo DICA/RETESTE, Maestria atual / motivo do bloqueio, botão de entrega. |

- Os helpers Python de `laptop_challenge.rpy` (`format_hint_button_label`, `format_status_parts`, `resolve_mentor_panel_background`, `resolve_row_transform`, `complete_replay_challenge`) passam para um `init python` em `game/screens/dj_challenge_helpers.rpy`, sem mudar comportamento.
- `complete_replay_challenge(session)` hoje faz `renpy.hide_screen("laptop_challenge")`: passa a receber `screen_name` (ou usa `screen_for_challenge(session.engine.challenge_id)`), senão o replay das telas 2 e 3 não fecha.
- Quem abre a tela por nome também usa `screen_for_challenge(challenge_id)` (já existe em `game/engines/registry.py`): `dj_run_challenge` (`dj_screen_bridge.rpy:40`), `chapter_end_card.rpy:201/207`, `notebook_glossary.rpy:294`, e a lista de telas que escondem o HUD em `vn_hud.rpy:20` (usar `CHALLENGE_SCREENS`).

---

## 2. Indicador de progresso do trio (telas 1, 2 e 3)

Fica na linha do título, logo depois do chip `NOTEBOOK`:

```text
[NOTEBOOK] [DESAFIO 2 DE 3  ▬ ▬ ▬]  O Ouro da Mochila          [Caderno] [Dica 1/3] [Resetar] [Fechar ✕]
```

- `frame` `dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)` `padding (12, 6)`, `hbox spacing 10`.
- Texto `_("DESAFIO [seq_index] DE [seq_total]")`, `gui.name_text_font`, 19 px, `DJ_SOFT_ON_DARK`. O texto carrega a informação; os traços são reforço visual.
- 3 traços `Solid` de 28x8 (`spacing 6`, `yalign 0.5`): já feitos `DJ_PASS`, atual `DJ_CYAN`, próximos `DJ_DARK_BORDER`. "Já feito" = índice menor que o atual (sem consultar progresso salvo).
- `alt _("Desafio [seq_index] de [seq_total]")` no frame.
- Só aparece quando `session.sequence_position` não é `None` (desafios avulsos dos arcos futuros não mostram nada). Em replay pelo Caderno continua aparecendo: diz em que ponto do trio o desafio fica.
- Largura: PT-BR "DESAFIO 2 DE 3" ≈ 150 px + traços 96 + paddings ≈ **270 px**. O título passa a ter `xmaximum 520` (ver orçamento na seção 7).

---

## 3. Tela `laptop_loop_challenge` (desafio 2, laço `for`)

Arquivo: `game/screens/laptop_loop_challenge.rpy`. Assinatura igual à tela 1:
`screen laptop_loop_challenge(challenge_id="ch00_loop_sum", is_replay=False)` com `default session = LoopSumSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)`.

### 3.1 Wireframe (estado após o 1º Testar, com o bug do acumulador dentro do laço)

```text
x=36                                                                                        x=1884
+--------------------------------------------------------------------------------------------------+ y=24
| [NOTEBOOK] [DESAFIO 2 DE 3 ▬▬▬] O Ouro da Mochila        [Caderno] [Dica 1/3] [Resetar]          |
| Some o ouro de tudo que vai ser vendido. Monte a função e teste.                                 |
+-----------------------------------------------+--------------------------------------------------+ y≈161
| MONTE O LAÇO                  Tentativas: 1   | TESTE EM TEMPO REAL • TABLE: items   ✗ 1/5 PASS  |
| +-------------------------------------------+ |   Item              rarity Entrou? Obtido Esperado Status|
| | sell_total.py                             | |  ---------------------------------------------- |
| |  1  def sell_total(items):                | |  Broken Wooden Stick  C   ✓      10    10   ✓ PASS |
| |  2                                   (S1) | |  Slime Jelly          C   ✓      25    35   ✗ FAIL |
| |  3      for item in items:                | |  Silver Knight Shield R   —       0    35   ✗ FAIL |
| |▌ 4          total = 0               (S1) ✗| |  Moonlight Bow        SR  —       0    35   ✗ FAIL |
| |  5          if item["action"] == ...(S2)  | |  Astral Dragon Blade  SSR —       0    35   ✗ FAIL |
| |  6              total += item[...]  (S3)  | |  +--------------------------------------------+ |
| |  7                                   (S4) | |  | TOTAL DEVOLVIDO          0    35   ✗ FAIL  | |
| |  8      return total                (S4)  | |  +--------------------------------------------+ |
| +-------------------------------------------+ +--------------------------------------------------+
| AJUSTES                                       | [retrato]  Yara                                   |
| [S1] Onde nasce o total ◄ [dentro do laço] ►  | [140x210]  "O total volta pra zero a cada     |
| [S2] Condição           ◄ [item[..]=="SELL"] ►|            item. Sobrou só o último."             |
| [S3] Operação           ◄ [total += item[..]] ►|                                                   |
| [S4] Saída do total     ◄ [depois do laço]  ► | Faltam testes passando          [ Entregar ✓ ]    |
| [            ▶ TESTAR LAÇO            ]       |                                  (desabilitado)   |
+-----------------------------------------------+--------------------------------------------------+ y=1056
```

(Os valores de código são ilustrativos; o texto final vem do `spec.md`.)

### 3.2 Coluna esquerda (miolo 806 x 827)

| Bloco | Medidas | Detalhe |
| :--- | :--- | :--- |
| Cabeçalho | 30 | `side "l r"`: `_("MONTE O LAÇO")` (name font 21, `DJ_SOFT_ON_DARK`) · `_("Tentativas: [session.attempts]")` (20, `DJ_MUTED_ON_DARK`) — igual à tela 1 |
| Painel de código | 384 | `frame` `dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, 1)` `padding (16, 14)`. Aba `session.file_label` (mono 20, `DJ_MUTED_ON_DARK`, 28 px) + 8 linhas fixas de **40 px** (só leitura, não clicáveis) |
| Painel de ajustes | 238 | 4 linhas de 52 px, `spacing 10`, uma por slot |
| CTA Testar | 62 | `_("▶ TESTAR LAÇO")`, mesmo botão da tela 1 (`Solid(DJ_CYAN)`, borda `DJ_GOLD` 3 px quando `has_untested_edits`) |
| Espaços | 3 x 12 | — |
| **Total** | **750** | sobra 77 px no pior caso |

**Linhas de código (sempre 8, nunca muda a contagem):**
- Cada linha é um `frame` `ysize 40` `padding (0, 6)` com `hbox`: número da linha (`xsize 44`, mono 20, `DJ_MUTED_ON_DARK`, `xalign 1.0`) + 12 px + código (mono 22, `DJ_LIGHT_TEXT`, `substitute False`) + tag de slot à direita.
- **Indentação real:** o motor devolve o código já com 4 espaços por nível (`"    for item in items:"`); a fonte mono preserva o alinhamento. A tela não calcula recuo.
- **Slots de posição (S1 `total = 0`, S4 `return total`)**: cada um tem **2 linhas reservadas** (antes/dentro e dentro/depois). A posição escolhida mostra o código com o recuo certo; a outra fica como **linha fantasma** vazia, só com a tag do slot em `DJ_MUTED_ON_DARK`. Assim o `return total` "entra" e "sai" do laço sem nenhuma linha se mexer na tela (layout estável) e o jogador vê o recuo mudar.
- **Tag do slot** (`S1`…`S4`): `frame` `dj_bordered_box(DJ_DARK_SURFACE, DJ_CYAN, 1)` `padding (8, 2)`, name font 16, `DJ_CYAN`, `xalign 1.0`. É o elo visual entre a linha do código e a linha de ajuste com o mesmo rótulo.
- **Destaque do slot ao passar o mouse** no painel de ajustes: a linha de código do slot ganha fundo `DJ_DARK_SELECTED` (`hovered`/`unhovered` com `SetScreenVariable("focus_slot", slot_id)`; estado de UI pura, `default focus_slot = None`).
- **Linha com erro diagnosticado** (só após Testar, sem edição pendente, ver `is_flagged_slot`): `dj_accent_box(DJ_ROW_FAIL_BG, DJ_DARK_BORDER, DJ_FAIL, 1, 5)` + `✗` (name font 20, `DJ_FAIL`) ao lado da tag. No máximo 1 slot marcado por vez (o do erro principal), mesmo padrão do `ELSE` fora do lugar na tela 1.
- **Dica 3 ativa:** a linha alvo (`hint_target_slot_id`) ganha `dj_accent_box(DJ_DARK_SELECTED, DJ_DARK_BORDER, DJ_CYAN, 1, 5)`.
- **Realce de sintaxe:** ver pergunta P4. Sem aprovação, o código fica todo em `DJ_LIGHT_TEXT`.

> Desenho da 1ª versão. Desde `add-notebook-os-frame` (NekoCode) a troca é pelo seletor na linha; os botões `◄ ►` e o estilo `dj_btn_step_compact` não existem mais.

**Linhas de ajuste (painel de ajustes):** `hbox spacing 10`, altura 52:

| Peça | Largura | Estilo |
| :--- | :--- | :--- |
| Tag `S1` | 56 | igual à tag do código |
| Rótulo do slot | 200 | `session.slot_label(slot_id, lang)`, M PLUS 20, `DJ_MUTED_ON_DARK` |
| `◄` | 48 | `dj_btn_step_compact`, `alt _("Opção anterior: [slot_label]")` |
| Valor | 414 (preenche) | `frame` `dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, 1)` `padding (14, 10)`; código em mono 22 ou texto localizado em M PLUS 21 (`is_code` decide a fonte) — `xalign 0.5` |
| `►` | 48 | `dj_btn_step_compact`, `alt _("Próxima opção: [slot_label]")` |

Alvos `◄ ►`: 48x50 (≥ 44). Ciclar dá a volta (como na tela 1); com 2 opções, `◀` e `▶` fazem o mesmo, e isso é aceitável.

### 3.3 Coluna direita: rastro por item (miolo 930)

Mesmo `frame` de 494 px da tela 1.

| Linha | Altura | Conteúdo |
| :--- | :--- | :--- |
| Título | 30 | `_("TESTE EM TEMPO REAL •")` + `TABLE: items` (mono) · à direita: chip de estado (ver 3.4) ou `"[session.passed_count]/[session.case_count] PASS"` |
| Cabeçalho | 26 | colunas abaixo, 20 px, `DJ_MUTED_ON_DARK` |
| Divisor | 2 | `Solid(DJ_DARK_BORDER)` |
| 5 linhas de item | 5 x 44 (+8 entre) | `frame at row_tf`, fundo por status (`resolve_row_background` adaptado) |
| Linha de total | 56 | `frame` `dj_accent_box(DJ_INK, DJ_DARK_BORDER, <cor do status>, 2, 6)` |

Colunas (`style "dj_cell"`, larguras em `DJ_LOOP_TABLE_COLUMNS` de `game/gui.rpy`; `hbox spacing 10`, `padding (18, 4, 12, 4)`):

| Coluna | `xsize` | Fonte | Conteúdo |
| :--- | :--- | :--- | :--- |
| `_("Item")` | 260 | mono 20 | `item_name` |
| `rarity` | 76 | mono 20 | `DJ_GOLD` se SSR, senão `DJ_CYAN` (igual tela 1) |
| `_("Entrou?")` | 114 | M PLUS 20 | `✓` em `DJ_CYAN` (entrou no `if`) · `—` em `DJ_MUTED_ON_DARK` (não entrou) · vazio se não rodou |
| `_("Obtido")` | 130 | mono 20 | total **depois** desta volta do laço; `—` se não rodou |
| `_("Esperado")` | 130 | mono 20 | total certo depois desta volta, `DJ_SOFT_ON_DARK` |
| `_("Status")` | 140 | M PLUS + mono 20 | `✓ PASS` / `✗ FAIL` / `✗ SKIPPED` / `• PENDING` |

- `✓` em "Entrou?" usa **ciano**, não verde: "entrou no if" não é "passou no teste".
- **Laço que parou cedo** (`return` dentro do `for`): as linhas que não rodaram ficam com fundo `dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, 1)`, nome em `DJ_MUTED_ON_DARK`, "Obtido" = `—` e status `✗ SKIPPED` (cor `DJ_FAIL`). O jogador vê o laço "morrer" na 1ª linha.
- **Linha de total** (o teste que decide): `_("TOTAL DEVOLVIDO")` ocupa as 3 primeiras colunas (`DJ_LOOP_TOTAL_LABEL_WIDTH`, somado da tupla: 470 hoje), e "obtido", "esperado" e status ficam **alinhados com as colunas** de cima. É a linha "Total obtido x Esperado" do pedido.
- **Animação:** reaproveita `dj_row_pass` / `dj_row_fail` com escalonamento maior, `DJ_TRACE_ANIM_STAGGER = 0.12` s por linha, para parecer o laço passando item por item. Com `persistent.reduce_motion`, `dj_row_static` (como a tela 1).

### 3.4 Estados da tela 2

| Estado | Como se reconhece | Coluna esquerda | Tabela | Card da mentora | Entregar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pendente** (antes do 1º Testar) | `last_result is None` | rascunho inicial (com o bug planejado) | linhas com `Entrou?` vazio, `Obtido` `—`, `• PENDING` em `DJ_MUTED_ON_DARK`; total `—` x esperado; título à direita `0/5 PASS` em `DJ_SOFT_ON_DARK` | `pretest_panel` (tom neutro) | desabilitado, motivo `_("Teste antes de entregar")` |
| **Editado / stale** | `has_untested_edits` | Testar com borda dourada | tudo em `DJ_MUTED_ON_DARK`, status `• PENDING`, chip `dj_bordered_box(DJ_WARN_BG, DJ_GOLD, 1)` `_("• CÓDIGO ALTERADO — RETESTE")` | faixa `DJ_GOLD`, rótulo `_("RETESTE PARA CONCLUIR")` | desabilitado, motivo `_("Você mudou o código: teste de novo")` |
| **Erro** | `last_result.passed` falso, sem edição | 1 slot marcado com `✗` | linhas PASS/FAIL/SKIPPED; chip `✗ [passed]/[total] PASS` | faixa `DJ_FAIL`, fala diagnóstica do erro; `should_shake_mentor` → `dj_mentor_shake` (exceto `reduce_motion`) | desabilitado, motivo `_("O total ainda não bate")` |
| **Sucesso** | `can_complete` | sem marcas | todas `✓ PASS`, total `✓ PASS` | faixa `DJ_PASS`, `Maestria atual: RANK X` | **habilitado** |
| **Dica** | `showing_hint` | dica 3: slot alvo com faixa ciano | não muda | faixa `DJ_CYAN`, `DICA n/3`, retrato da dica | não muda (segue o estado de baixo) |

---

## 4. Tela `laptop_debug_challenge` (desafio 3, consertar funções)

Arquivo: `game/screens/laptop_debug_challenge.rpy`.
`screen laptop_debug_challenge(challenge_id="ch00_fix_functions", is_replay=False)` com `default session = FixFunctionsSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)`.

### 4.1 Wireframe (seletor aberto na linha 4, uma linha já editada)

```text
+--------------------------------------------------------------------------------------------------+
| [NOTEBOOK] [DESAFIO 3 DE 3 ▬▬▬] O Relatório Quebrado     [Caderno] [Dica 1/3] [Restaurar]        |
| Duas funções do relatório estão erradas. Clique nas linhas e faça os testes passarem.            |
+-----------------------------------------------+--------------------------------------------------+
| CONSERTE AS FUNÇÕES  report.py  Tentativas: 2 | TESTES • assert                     ✗ 2/4 PASS    |
| Clique numa linha marcada para trocar o código|   Entrada                 Esperado  Obtido  Status|
| +-------------------------------------------+ |  ---------------------------------------------- |
| | 1  def count_ssr(items):                  | |  count_ssr(items)                       1/2 ✓    |
| |░2      total = 0                          | |   items (5 itens)            1        0  ✗ FAIL  |
| |░3      for item in items:                 | |   []                         0        0  ✓ PASS  |
| |▌4      ► if item["rarity"] == "SR":     ▼ | |  sell_total(items)                      1/2 ✓    |
| | +---------------------------------------+ | |   items (5 itens)           35       35  ✓ PASS  |
| | | Linha 4 • escolha a correção       [✕]| | |   [Slime Jelly]             25       10  ✗ FAIL  |
| | | ● if item["rarity"] == "SR":  original| | +--------------------------------------------------+
| | |   if item["rarity"] == "SSR":         | | | [retrato]  Lia                                  |
| | |   if item["rarity"] != "SSR":         | | | [140x210]  "count_ssr contou zero. Ela tá       |
| | +---------------------------------------+ | |            procurando a raridade certa?"         |
| |  9      return total                      | |                                                   |
| | ...                                       | | Faltam testes passando         [ Entregar ✓ ]    |
| +-------------------------------------------+ |                                                   |
| • 1 linha editada                             |                                                   |
| [          ▶ RODAR TESTES          ]          |                                                   |
+-----------------------------------------------+--------------------------------------------------+
```

`░` = linha clicável (affordance discreta), `▌` = linha aberta no seletor. Código ilustrativo.

### 4.2 Coluna esquerda (miolo 806 x 827)

| Bloco | Altura | Detalhe |
| :--- | :--- | :--- |
| Cabeçalho | 30 | `_("CONSERTE AS FUNÇÕES")` + `session.file_label` (mono 20, muted) · `Tentativas` à direita |
| Instrução | 28 | `_("Clique numa linha com ► para trocar o código.")`, M PLUS 19, `DJ_MUTED_ON_DARK` |
| Painel de código | 596 | `fixed` `xfill` `ysize 596` com `frame` `dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, 1)` `padding (0, 12)`; até **13 linhas de 44 px** (572) |
| Resumo de edição | 30 | `• [n] linha(s) editada(s)` em `DJ_GOLD` (só quando `edited_count > 0`, senão `null height 30`) |
| CTA Testar | 62 | `_("▶ RODAR TESTES")`, mesmo botão |
| Espaços | 4 x 12 | — |
| **Total** | **794** | sobra 33 px no pior caso |

**Linhas de código** (`DJ_CODE_LINE_HEIGHT = 44`, todas com a mesma altura para o seletor se posicionar por conta):
- `hbox`: número (`xsize 52`, mono 20, `DJ_MUTED_ON_DARK`, `xalign 1.0`) + 14 px + código (mono 21, `DJ_LIGHT_TEXT`, `substitute False`) + marca à direita.
- Linha em branco entre as 2 funções faz parte da lista (`is_blank`), com número, igual a um editor.
- **Só leitura:** linha comum = `frame` sem fundo.
- **Clicável** (`is_editable`): `button` `xfill` `ysize 44` com:
  - idle: faixa de 4 px `DJ_DARK_ELEVATED` atrás do número (o `░` do desenho). Discreta e **igual em todas as linhas clicáveis**, com bug ou sem bug;
  - hover: `dj_accent_box(DJ_DARK_HOVER, DJ_DARK_HOVER, DJ_CYAN, 0, 4)` ; `►` à direita em toda linha clicável (`▼` com o seletor aberto);
  - selecionada (seletor aberto nela): `dj_accent_box(DJ_DARK_SELECTED, DJ_CYAN, DJ_CYAN, 1, 4)`;
  - `alt _("Linha [line_no]: ver correções")`;
  - ação `DJInvoke(session.toggle_line_picker, line_id)`.
- **Editada** (`is_edited`): fundo `dj_accent_box(DJ_CODE_EDITED_BG, DJ_DARK_BORDER, DJ_GOLD, 1, 4)` + tag `_("editada")` (M PLUS 16, `DJ_GOLD`) à direita. Cor + texto, nunca só cor. Voltar à opção original tira a marca.
- **Dica 3 ativa:** `hint_target_line_id` ganha faixa `DJ_CYAN` (igual à tela 2). A dica 3 do `spec.md` diz qual linha e qual correção.
- **Nada marca as linhas com bug depois do Testar.** O teste que falha já aponta a função; achar a linha é o desafio (pergunta P3).

**Regra para o conteúdo (Level Designer):** pelo menos **2 linhas clicáveis por bug plantado**, misturando linhas certas e erradas nas 2 funções, para a affordance não entregar a resposta. Uma linha certa clicável oferece 1–2 alternativas erradas, e trocá-la faz um teste que passava cair (regra "trocar uma linha certa por errada" do `spec.md`).

### 4.3 Seletor inline (popover ancorado na linha, sem modal)

- Desenhado dentro do mesmo `fixed` do painel de código, **por cima** das linhas de baixo. Não usa `modal`, não é outra tela, não abre `Show(...)`.
- `frame` `xpos 66` (logo depois do número) `xsize DJ_PICKER_WIDTH = 680`, `dj_accent_box(DJ_DARK_ELEVATED, DJ_CYAN, DJ_CYAN, 2, 6)`, `padding (14, 10)`.
- Conteúdo:
  - cabeçalho 36 px: `_("Linha [line_no] • escolha a correção")` (name font 19, `DJ_SOFT_ON_DARK`) + `✕` (`dj_btn_step`, 44x44, `alt _("Fechar correções")`, `DJInvoke(session.close_line_picker)`);
  - 2–3 opções, cada uma `textbutton` `style "dj_btn_dark"` `xfill` `ysize DJ_PICKER_OPTION_HEIGHT = 48`, `spacing 6`, código em mono 20 (`text_font DJ_MONO_FONT`), `selected option["is_current"]`, ação `DJInvoke(session.choose_line_option, line_id, option_index)`;
  - opção atual: prefixo `●` (largura reservada em todas as opções) + `selected_background` do `dj_btn_dark` (borda ciano);
  - opção original: tag `_("original")` (M PLUS 16, `DJ_MUTED_ON_DARK`) à direita. Deixa o jogador desfazer só uma linha sem restaurar tudo.
- Altura com 3 opções: 20 + 36 + 3x48 + 2x6 = **212 px**.
- **Posição:** abre **abaixo** da linha (`ypos 12 + (index + 1) * 44 + 4`); se passar do fim do painel (596), abre **acima** (`ypos 12 + index * 44 − altura − 4`, mínimo 0). Função `resolve_picker_ypos(line_index, option_count)` no `init python` da tela, usando as constantes `DJ_CODE_LINE_HEIGHT`, `DJ_PICKER_OPTION_HEIGHT`.
- Fecha ao: escolher uma opção, clicar `✕`, clicar de novo na mesma linha, clicar em outra linha clicável visível (troca o seletor de linha), `Testar`, `Restaurar`, Esc.
- Com `reduce_motion` desligado: aparece com `dj_toast_fade` (0,22 s). Com `reduce_motion`: sem transição.

### 4.4 Teclado
- Cap. 0 é 100% mouse. Esc: se o seletor está aberto, fecha o seletor (`DJInvoke(session.close_line_picker)`); senão, fecha o replay, sai do treino ou, na história, abre o menu do jogo. `key "game_menu"` (Esc e clique direito): com o seletor aberto, `session.close_line_picker`; senão, `resolve_challenge_close_action`.

### 4.5 Coluna direita: testes por função (miolo 930)

Mesmo `frame` de 494 px.

| Linha | Altura | Conteúdo |
| :--- | :--- | :--- |
| Título | 30 | `_("TESTES •")` + `assert` (mono) · à direita chip de estado ou `"[passed_count]/[case_count] PASS"` |
| Cabeçalho | 26 | colunas abaixo |
| Divisor | 2 | — |
| Cabeçalho de função | 34 cada | `function_signature` (mono 20, `DJ_CYAN`) · à direita `"[passed]/[total] ✓"` (mono + M PLUS 20, `DJ_PASS` se tudo passou, senão `DJ_SOFT_ON_DARK`) |
| Caso | 44 cada (+8) | `frame at row_tf`, fundo por status |

Colunas (`style "dj_cell"`, larguras em `DJ_DEBUG_TABLE_COLUMNS` de `game/gui.rpy`; `padding (34, 6, 12, 6)`: recuo de 16 px extra sob o cabeçalho da função):

| Coluna | `xsize` | Conteúdo |
| :--- | :--- | :--- |
| `_("Entrada")` | 330 | `input_text` em mono 20 (ex.: `items (5)`, `[]`) |
| `_("Esperado")` | 150 | `expected_text`, mono 20, `DJ_SOFT_ON_DARK` |
| `_("Obtido")` | 190 | `actual_text`, mono 20; `DJ_FAIL` quando FAIL; erro de execução aparece como o nome da exceção (`TypeError`) com `actual_is_error` |
| `_("Status")` | 140 | `✓ PASS` / `✗ FAIL` / `• PENDING` |

**Orçamento:** 30+26+2 + 2 funções x (34+12) + casos x 52 + espaços ≈ 94 + 92 + 52·n. Cabe nos 494 px com **até 5 casos no total** (ex.: 2 + 3). Mais que isso exige `viewport` (não recomendado).

### 4.6 Estados da tela 3

| Estado | Como se reconhece | Coluna esquerda | Tabela | Card | Entregar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pendente** | `last_result is None` | código original; nenhuma linha editada | casos com `Obtido` `—`, `• PENDING`; contagem por função `0/n` muted | `pretest_panel` | desabilitado, `_("Teste antes de entregar")` |
| **Seletor aberto** | `open_line_id` | linha em destaque + popover | não muda | não muda | não muda (fechar o seletor não é edição) |
| **Editado / stale** | `has_untested_edits` | linhas `editada` em dourado; Testar com borda dourada | tudo muted + chip `_("• CÓDIGO ALTERADO — RETESTE")` | faixa `DJ_GOLD`, `RETESTE PARA CONCLUIR` | desabilitado, `_("Você mudou o código: teste de novo")` |
| **Erro** | resultado falhou, sem edição | sem marca de bug | casos FAIL em vermelho com obtido; função com `x/n` | faixa `DJ_FAIL`, fala do erro principal | desabilitado, `_("Faltam testes passando")` |
| **Sucesso** | `can_complete` | linhas editadas continuam em dourado (mostram o que ele consertou) | tudo `✓ PASS` | faixa `DJ_PASS`, Maestria | **habilitado** |
| **Dica** | `showing_hint` | dica 3: linha alvo com faixa ciano | não muda | faixa `DJ_CYAN`, `DICA n/3` | não muda |

### 4.7 Restaurar código original
Mesmo padrão do Resetar da tela 1, na **mesma posição** da barra superior:
- botão `_("Restaurar")` (`dj_btn_dark`, `alt _("Restaurar código original")`);
- confirmação inline: `_("Restaurar original?")` (`dj_btn_danger`) + `_("Cancelar")` (`dj_btn_dark`);
- confirmar → `DJInvoke(session.reset_draft)` (mantém `max_hint_tier`, fecha o seletor) + `SetScreenVariable("confirm_reset", False)`.
- Rótulo curto de propósito: "Restaurar código original" inteiro (≈ 300 px em PT-BR) + "Cancelar" não cabe na barra junto com Caderno, Dica 3/3 (Rank B) e Fechar ✕ (seção 7). O texto completo vai no `alt`.
- Tela 2 usa o mesmo componente com `_("Resetar")` / `_("Apagar ajustes?")`.

---

## 5. Card da mentora e entrega (as 3 telas)

Igual à tela 1, com 2 mudanças comuns ao trio:
1. **Motivo do bloqueio:** quando `can_complete` é falso, o lugar da "Maestria atual" mostra `session.completion_blocker(lang)` (M PLUS 20, `DJ_GOLD` se stale, senão `DJ_MUTED_ON_DARK`). Assim o botão desabilitado sempre se explica. Entra também na tela 1.
2. **Rótulo do botão:** pergunta P1 (`Concluir ✓` → `Entregar ✓`).

Dicas: o mesmo botão `format_hint_button_label(session)` (Dica 1/3, 2/3, 3/3 (Rank B) em `dj_btn_warning`, Rever 3/3). Sem mudança.

---

## 6. Contrato tela ↔ Session (nomes em inglês)

### 6.1 Herdado de `ChallengeSessionBase` (`game/engines/core/session_base.py`, já existe)
`engine` (`get_title`, `get_prompt`, `definition`, `challenge_id`), `is_replay`, `attempts`, `failed_attempts`, `max_hint_tier`, `showing_hint`, `last_result` (`mastery_rank`), `run_tests(language)`, `request_hint(language)`, `active_mentor_panel(language)`, `reset_draft()`, `has_untested_edits`, `should_animate_results`, `can_complete`, `mentor_panel_tone`, `build_completion_payload()`.

### 6.2 Novo na peça compartilhada (usado pelas 3 telas)

| Nome | Tipo | Contrato |
| :--- | :--- | :--- |
| `sequence_position` | property → `tuple[int, int] \| None` | `(index, total)` 1-based do trio, lido de `ChallengeDefinition.sequence_index` / `sequence_total` (novos campos, padrão `0` = fora de sequência → `None`) |
| `completion_blocker(language)` | método → `str \| None` | `None` quando `can_complete`; senão o motivo localizado: não testou → "Teste antes de entregar"; `has_untested_edits` → "Você mudou o código: teste de novo"; falhou → texto do motor (`failing_blocker_message`, hook com padrão "Faltam testes passando") |
| `should_shake_mentor` | property → `bool` | subir para a base com hook `_shake_error_codes()` (tupla de `ERR_*`; tela 1 = `(ERR_SSR_SOLD,)`); padrão: tupla vazia |
| `passed_count` / `case_count` | property → `int` | casos PASS do último resultado / total de casos (0 antes de testar no `passed_count`) |
| `row_feedback_anim(row)` | método → `ROW_ANIM_*` | `ROW_ANIM_NONE` se `not should_animate_results`; PASS → `ROW_ANIM_PASS`; FAIL/SKIPPED → `ROW_ANIM_FAIL` (a tela 1 mantém seu caso SSR) |

As constantes `STATUS_PASS`, `STATUS_FAIL`, `STATUS_PENDING`, `ROW_ANIM_*` saem de `backpack_filter_engine.py` para um lugar comum (`contracts.py`), mais `STATUS_SKIPPED = "SKIPPED"`.

### 6.3 `LoopSumSession(ChallengeSessionBase)` (tela 2, `game/engines/challenges/loop_sum/session.py`)

| Nome | Tipo | Contrato |
| :--- | :--- | :--- |
| `SLOT_TOTAL_INIT`, `SLOT_CONDITION`, `SLOT_OPERATION`, `SLOT_RETURN` | constantes do motor | ids estáveis dos 4 slots |
| `slot_ids` | property → `tuple[str, ...]` | ordem de exibição S1..S4 |
| `slot_tag(slot_id)` | → `str` | `"S1"`..`"S4"` |
| `slot_label(slot_id, language)` | → `str` | rótulo localizado (≤ 18 caracteres em PT-BR) |
| `slot_display(slot_id, language)` | → `dict` | `{"text": str, "is_code": bool}`; posições (antes/dentro/depois) são texto localizado, condição/operação são código |
| `cycle_slot(slot_id, step)` | ação (`DJInvoke`) | `step` ±1, dá a volta; ignora id inválido; chama `_mark_dirty()` |
| `file_label` | property → `str` | ex.: `"sell_total.py"` |
| `code_lines()` | → `list[dict]` | **sempre 8 itens**: `{"line_no": int, "code": str (já recuado com espaços; "" na fantasma), "slot_id": str \| None, "is_ghost": bool}` |
| `is_flagged_slot(slot_id)` | → `bool` | `True` só para o slot do erro principal do último teste, sem edição pendente |
| `hint_target_slot_id` | property → `str \| None` | slot apontado pela dica 3 quando `showing_hint and max_hint_tier == 3` |
| `trace_rows()` | → `list[dict]` | 5 itens, um por item de `items`: `{"item_name", "rarity", "matched": bool \| None, "actual_total": int \| None, "expected_total": int, "status": STATUS_*}`; `None`/`STATUS_PENDING` antes do 1º teste; `STATUS_SKIPPED` quando o laço parou antes |
| `total_summary()` | → `dict` | `{"actual": int \| None, "expected": int, "status": STATUS_*}` |
| `passed_count` / `case_count` | herdados (6.2) | `case_count = 5` (um por item do rastro). O chip mostra os itens PASS; o veredito do teste é a linha de total (`total_summary()["status"]`), que decide `last_result.passed` |

### 6.4 `FixFunctionsSession(ChallengeSessionBase)` (tela 3, `game/engines/challenges/fix_functions/session.py`)

> Implementado: `hint_line_ids` (dica 2 destaca as 2 linhas com bug) no lugar de `hint_target_line_id`; casos com 6 linhas (3 por função) em linhas de 40 px.

| Nome | Tipo | Contrato |
| :--- | :--- | :--- |
| `file_label` | property → `str` | ex.: `"report.py"` |
| `code_lines()` | → `list[dict]` | ≤ 13 itens: `{"line_id": str \| None, "line_no": int, "code": str, "is_editable": bool, "is_edited": bool, "is_blank": bool}`; `code` reflete a opção escolhida |
| `open_line_id` | atributo `str \| None` | linha com seletor aberto (estado de UI, mas na Session para ser testável) |
| `open_line_index` | property → `int \| None` | índice em `code_lines()` da linha aberta (para posicionar o seletor) |
| `toggle_line_picker(line_id)` | ação | abre; se já aberta, fecha; se é outra, troca; ignora linha não editável |
| `close_line_picker()` | ação | fecha; **não** marca edição |
| `line_options(line_id)` | → `list[dict]` | 2–3 itens: `{"option_index": int, "code": str, "is_current": bool, "is_original": bool}` |
| `choose_line_option(line_id, option_index)` | ação | troca o código da linha, fecha o seletor; `_mark_dirty()` só se mudou; índice inválido = nada |
| `edited_count` | property → `int` | linhas diferentes do original |
| `hint_target_line_id` | property → `str \| None` | linha apontada pela dica 3 |
| `test_groups(language)` | → `list[dict]` | 2 itens: `{"function_id", "function_signature", "passed": int, "total": int, "cases": [{"input_text", "expected_text", "actual_text", "actual_is_error": bool, "status": STATUS_*}]}`; antes do 1º teste `actual_text = "—"`, `STATUS_PENDING` |
| `run_tests` / `reset_draft` | herdados | ambos também fecham o seletor (`open_line_id = None`) |

### 6.5 Testes esperados para a parte de UI (em `tests/`)
- `code_lines()` da tela 2 sempre com 8 itens em todas as combinações de S1/S4; recuo certo.
- `trace_rows()`: pendente, acumulador dentro, `return` dentro (linhas 2–5 `SKIPPED`), sucesso.
- `toggle/close/choose` do seletor; escolher a opção atual não marca edição; voltar ao original zera `is_edited`.
- `completion_blocker` nos 4 estados; `sequence_position` com e sem sequência.

---

## 7. Constantes, estilos e limites de texto

### 7.1 Reaproveitado sem mudança
Estilos `dj_btn_dark`, `dj_btn_step`, `dj_btn_warning`, `dj_btn_danger`; molduras `dj_bordered_box`, `dj_accent_box`; ATL `dj_row_static`, `dj_row_pass`, `dj_row_fail`, `dj_mentor_shake`, `dj_mini_portrait`, `dj_toast_fade`; `DJInvoke`; `get_rank_badge_color`; `MENTOR_DISPLAY_NAMES`; `DJ_ZORDER_LAPTOP_CHALLENGE`; cores `DJ_DARK_BG`, `DJ_DARK_SURFACE`, `DJ_DARK_ELEVATED`, `DJ_DARK_HOVER`, `DJ_DARK_SELECTED`, `DJ_DARK_BORDER`, `DJ_INK`, `DJ_LIGHT_TEXT`, `DJ_SOFT_ON_DARK`, `DJ_MUTED_ON_DARK`, `DJ_CYAN`, `DJ_CYAN_HOVER`, `DJ_GOLD`, `DJ_PASS`, `DJ_PASS_HOVER`, `DJ_FAIL`, `DJ_ROW_PASS_BG`, `DJ_ROW_FAIL_BG`, `DJ_WARN_BG`, `DJ_DANGER_BG`, `DJ_DARK_DISABLED_BG`, `DJ_DISABLED_TEXT`; fontes `gui.name_text_font`, `DJ_MONO_FONT`.

### 7.2 Novo
| Constante | Onde | Valor | Uso |
| :--- | :--- | :--- | :--- |
| `DJ_CODE_EDITED_BG` | `game/gui.rpy` | `#2B2516` | fundo de linha editada (texto `#F1F5F9` sobre ele ≈ 14:1) |
| `DJ_CODE_LINE_HEIGHT` | `init python` da tela 3 | `44` | altura fixa de linha clicável; base do cálculo do seletor |
| `DJ_PICKER_WIDTH` | idem | `680` | largura do seletor |
| `DJ_PICKER_OPTION_HEIGHT` | idem | `48` | altura de cada opção |
| `DJ_TRACE_ANIM_STAGGER` | `init python` da tela 2 | `0.12` | escalonamento do rastro (a tela 1 segue com `DJ_ROW_ANIM_STAGGER = 0.05`) |

Nenhuma cor nova além de `DJ_CODE_EDITED_BG`. Contrastes usados: `DJ_MUTED_ON_DARK` sobre `DJ_DARK_BG`/`DJ_DARK_SURFACE` ≈ 6:1; `DJ_CYAN`, `DJ_GOLD`, `DJ_PASS`, `DJ_FAIL` sobre as superfícies escuras ≥ 4,5:1. `DJ_DISABLED_TEXT` (≈ 3,6:1) só em botão desabilitado, nunca em informação (a linha fantasma usa `DJ_MUTED_ON_DARK`).

### 7.3 Limites de texto (PT-BR, o mais longo; EN/JA têm de caber no mesmo espaço)
| Texto | Limite | Por quê |
| :--- | :--- | :--- |
| Título do desafio (`get_title`) | ≤ 28 caracteres | `xmaximum 520` a 28 px, ao lado do chip do trio |
| Enunciado (`get_prompt`) | ≤ 2 linhas a 22 px em 1800 px (≈ 220 caracteres) | orçamento vertical da seção 1 |
| Rótulo de slot (tela 2) | ≤ 18 caracteres | coluna de 200 px a 20 px |
| Valor de slot em código | ≤ 30 caracteres | 414 px em mono 22 |
| Linha de código (tela 3) | ≤ 44 caracteres, recuo incluído | 806 − 52 − 14 − marca ≈ 640 px em mono 21 |
| Opção do seletor | ≤ 44 caracteres | 680 − paddings em mono 20 |
| `input_text` de caso | ≤ 26 caracteres | 330 px em mono 20 |
| Motivo do bloqueio | ≤ 34 caracteres | dividido com o botão Entregar |
| Barra superior, direita (pior caso: replay + Dica 3/3 (Rank B) + confirmação) | ≈ 120 + 230 + 210 + 130 + 140 + espaços ≈ 870 px | sobra ≈ 930 px para chip `NOTEBOOK` (140) + trio (270) + título (520) |

---

## 8. Checklist de acessibilidade e segurança (as 2 telas)
- [ ] Todo texto de UI em `_()`; código, tokens (`PASS`, `FAIL`, `SKIPPED`, `PENDING`) e identificadores em inglês com `substitute False`.
- [ ] Mono só em código/tokens (a JetBrains Mono não tem kana/kanji); rótulos em M PLUS 1p.
- [ ] `✓ ✗ • ● ▼ ◄ ► ▶ ✕ —` sempre junto da cor; nada é só cor.
- [ ] Alvos clicáveis ≥ 44 px (passo 48x50, linha 44, opção 48, `✕` 44x44).
- [ ] `alt` em `◄ ►`, linhas clicáveis, `✕`, chip do trio e Fechar.
- [ ] `persistent.reduce_motion` desliga rastro animado, shake e fade do seletor.
- [ ] Caderno abre por `Show("notebook_glossary", ..., in_challenge=True)` e o rascunho fica intacto (Session é `default` da tela).
- [ ] Todas as ações por `DJInvoke`; só o botão de entrega usa `Return(...)`.
- [ ] `key "rollback"` / `"rollforward"` → `NullAction()`; `key "game_menu"` declarado (tela 3: antes fecha o seletor).
- [ ] Nada pesado no render: `code_lines()`, `trace_rows()`, `test_groups()` só leem o último resultado já calculado em `run_tests`.
