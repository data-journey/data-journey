# Proposta: Notebook com cara de computador ("PixelNeko OS")

## Por quê
O criador quer que as telas de desafio pareçam de verdade a tela do computador do protagonista (2026-12-23). A proposta é do `ui-ux-designer`, com as skills `ui-ux-design`, `level-design` e `renpy-dev`.

## Status (2026-12-25)
- **Retomada e implementada antes do playtest**, a pedido do criador ("não estou vendo como uma tela de notebook e uma IDE"). Mock: `mock/d1.png`. Substitui o estacionamento de 2026-12-24.
- **Ajustes sobre o plano:** o desafio 1 virou código Python editável por ◄ ► (`filter_item`, aba `bag_filter.py`, não `.rules`); o título fica na barra da janela; a aba não tem `●` (o glifo já significa "opção atual"); sem badge do NekoSlack; sem transição de entrada.

- **2ª rodada (2026-12-25), aprovada pelo criador** ("aplique as correções"), depois de um autoexame por captura de tela:
  1. **Um jeito só de editar:** clicar numa linha ► abre as versões dela na própria linha, nos 3 desafios e no treino. O desafio 1 mantém ▲ ▼, porque a ordem das regras é o conceito.
  2. **Terminal:** `> python test_<arquivo>.py` e resultados em texto, sem caixas, com `✓ PASS` / `✗ FAIL` na 1ª coluna. Só a SSR vendida tem fundo vermelho.
  3. **Botão de testar** compacto, no topo do editor, ainda o único ciano cheio.
  4. **Acabamento:** faixa dos números, linha do cursor destacada, barra de status (linha, edições, tentativas). O botão de voltar ao início chama-se "Restaurar" em todos.
  - Peças: `CodeEditorSession`, `dj_ide_window`, `dj_code_editor`, `dj_code_line_text`, `dj_line_picker`, `dj_terminal_row/cell/header`, `dj_ide_statusbar`. O `dj_code_stepper` da 1ª rodada saiu.

- **3ª rodada (2026-12-25), pedido do criador:** "quero que seja uma IDE que nem a do Zed". Vale sobre as rodadas anteriores:
  1. **Três colunas** separadas por linhas de 1 px, sem caixas: painel do projeto (270 px), editor com o terminal encaixado embaixo, painel do chat (540 px).
  2. **Painel do projeto** lista os arquivos reais do capítulo (`✓` feito, `●` aberto, apagado o próximo) e substitui os traços do trio. É só leitura e não tem hover: continua valendo a regra de não haver enfeite clicável.
  3. **Enunciado** no topo do painel do chat, sempre à vista, no lugar da faixa README.
  4. **Tema One Dark** nos tokens `DJ_IDE_*` e `DJ_IDE_KEYWORD/STRING/FUNCTION/NUMBER`, só nas telas de desafio; erro e palavra-chave foram clareados para passar em 4,5:1. O resto do jogo mantém a paleta oficial.
  - Ajuste de 2026-12-26: treino e replay mostram só o arquivo aberto, e a pasta não tem seta (nada ali é clicável).
  5. O nome continua **NekoCode**: nada de marca, logotipo ou ícones do Zed.

## Decisões do criador (2026-12-23)
1. **Moldura "PixelNeko OS" em tela cheia:** o monitor é a tela do jogo. Uma janela maximizada da IDE **NekoCode** tem barra de título, aba do arquivo real (`bag_filter.py`, `sell_total.py`, `report.py`, `sr_stock.py`), barra de ferramentas (Missão, Caderno, Dica, Resetar), editor, painel "Terminal • Testes", chat da mentora e barra de tarefas de 40 px com relógio fixo por cena. Ficam descartados o laptop físico (custa ~300 px de largura) e a IDE completa (adiada para os Arcos 1+).
2. **Cartão de Missão = DM do NekoSlack**, só com a conversa: a mentora envia a missão e a mochila vai como anexo `mochila.csv`. Pendência narrativa: conferir com o `narrative-designer` se o visitante do Open House tem uma "conta de convidado".
3. **Enunciado = faixa README fixa**, sempre visível acima do código (não é uma aba que esconde o resultado).
4. **Ordem:** esta mudança vem **depois** de `add-challenge-mission-briefing`. O cartão já nasce com o visual de DM.

## Regras de level design
- Tudo que parece clicável faz alguma coisa. Não há abas falsas, explorador de arquivos nem menus do SO.
- A barra de tarefas é estática: o relógio marca a hora da cena (`ChallengeDefinition.clock`) e não anda. Nada de animação ambiente nem sensação de tempo-limite.
- O ciano fica reservado para foco e ação. A moldura usa `DJ_INK`/`DJ_DARK_BG`, sem borda ciano.
- Nenhum texto essencial abaixo de 19 px. Status nunca só por cor. `alt` no `●` da aba e no badge do NekoSlack. A transição de entrada respeita `reduce_motion`.

## O que muda (plano incremental)
1. Doc-Sync: corrigir o orçamento vertical de `add-ch00-challenge-trio/.../ui-wireframes.md` (que proibia enunciado de 3 linhas).
2. `screen dj_os_window` (`transclude`) absorve o `dj_challenge_header`, mais `dj_readme_strip`. Começa pelo D2, o pior caso de altura.
3. Depois D1, D3 (com o picker aberto) e o treino.
4. O `dj_mentor_card` ganha cabeçalho de chat.
5. Transição de entrada e QA nos 3 idiomas.

## Fora de escopo
- NekoSlack navegável (Arco 1+), terminal digitável, várias abas reais, carcaça de laptop em PNG, Caderno e Guia Mangá no tema SO.
