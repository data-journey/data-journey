# Ren'Py 8.x Official Knowledge Base (Anti-Hallucination Source of Truth)

> **Fonte primária:** Documentação oficial do Ren'Py 8.x (`https://www.renpy.org/doc/html/`), verificada na prática em **Ren'Py 8.6.2** neste repositório.
> **Regra de uso:** Consulte este arquivo antes de escrever ou revisar qualquer `.rpy`, tela, estilo, áudio, `layeredimage` ou regra de build — **nunca invente propriedades, assinaturas ou comportamentos do Ren'Py sem confirmar aqui ou na documentação oficial.**

---

## 1. Estado, Preferências, Histórico e Rollback (`save_load_rollback.html`, `persistent.html`, `history.html`)

| Recurso | Sintaxe Oficial Correta | Pegadinha / O que NUNCA Fazer |
| :--- | :--- | :--- |
| **Constantes imutáveis** | `define X = ...` | Nunca mutar em runtime; não é salvo em Save files. |
| **Estado mutável do jogo** | `default x = ...` | Sempre usar tipos primitivos (`dict`, `list`, `str`, `int`) para Save/Load e Rollback 100% compatíveis entre versões. |
| **Dados globais entre runs** | `default persistent.x = ...` | Proteger coleções em `init python:` contra `None` em saves antigos. |
| **Defaults de preferências** | `define config.default_text_cps = 45`<br>`define config.default_afm_time = 15` | **NUNCA** usar `default preferences.text_cps = ...` (conflita com o objeto `preferences` gerenciado pelo engine). |
| **Histórico de diálogos** | `define config.history_length = 250` | **Obrigatório!** No Ren'Py puro o padrão é `None`, deixando `_history_list` sempre vazio mesmo com `gui.history_length` definido. Na `screen history`, usar `substitute False` em `h.who` e `h.what`. |
| **Fronteira de Rollback** | `$ renpy.checkpoint()` | Chamar logo após `call screen` / mini-games / telas modais para estabilizar Rollback e evitar duplicação de recompensas. |
| **Validação estrita de layout** | `define config.check_conflicting_properties = True` | Recomendação oficial do Ren'Py 8.6+ para detectar `xpos`+`xalign` ou `xsize`+`xfill` no Lint. |

---

## 2. Screen Language, `zorder`, `modal` e Actions (`screens.html`, `screen_actions.html`, `screen_optimization.html`)

### Regras Inegociáveis Verificadas em Ren'Py 8.6.2
1. **`zorder` SEMPRE constante estática:** `zorder` é avaliado **antes** de os parâmetros da screen entrarem em `self.scope`. Escrever `zorder (130 if is_overlay else 110)` gera `NameError: name 'is_overlay' is not defined`! Use sempre uma constante fixa por tela.
2. **NUNCA vaze retorno não-`None` com `Function(...)` dentro de `call screen`:**
   - No Ren'Py, `Function(fn, *args)` devolve o valor de retorno de `fn` diretamente para `renpy.ui.interact()`. Se `fn` retornar `True`, `False`, `str` ou um objeto, **`call screen` fecha imediatamente devolvendo esse valor!**
   - **Padrão obrigatório:** use uma subclasse de `Action` (ex.: `DJInvoke` em `game/screens/dj_screen_bridge.rpy`) que executa o callback, chama `renpy.restart_interaction()` e **sempre retorna `None`**.
3. **Sobreposições (`Show`/`Hide`) vs. `call screen` (`Return`):**
   - Telas abertas por `Show(...)` (como `notebook_glossary` ou overlays) **NUNCA** devem executar `Return(...)`, sob risco de encerrar um `call screen` abaixo delas. Devem fechar exclusivamente com `Hide("nome_da_screen")`.
   - Nunca abrir um glossário por cima de um desafio usando `ShowMenu(...)`, pois troca de contexto e apaga `default` locais da screen do desafio.
4. **`modal True`:** captura foco de mouse/teclado e impede cliques em telas de `zorder` menor — por isso garanta que overlays consultáveis (ex.: Caderno `120`) tenham `zorder` **estritamente maior** que qualquer workspace abaixo (ex.: Notebook `115`).
5. **`add` não aceita `xfill True`:** `add Solid(color) ysize N` já preenche horizontalmente um `vbox`; passar `xfill True` no `add` dá erro de sintaxe (`'xfill' is not a keyword argument`).
6. **Otimização oficial de telas (`screen_optimization.html`):**
   - Sempre declarar listas explícitas de parâmetros (`screen minha_tela(arg1, arg2=False):`) — telas sem `()` forçam o otimizador a ser conservador.
   - Evitar computação pesada (SQL, AST, I/O) durante o render; rodar apenas em `Action` callbacks.

---

## 3. Estilos, 9-Slice `Frame`, Barras e ATL (`style_properties.html`, `displayables.html`, `atl.html`)

- **Herança de estilos:** `style filho is pai:` evita duplicação de propriedades.
- **Prefixos de estado:** `idle_`, `hover_`, `selected_`, `selected_hover_`, `insensitive_` (ex.: `hover_background`, `insensitive_color`).
- **9-Slice Scaling (`Frame`):** `background Frame("gui/painel.png", 16, 16, 16, 16)` preserva os 4 cantos sem distorção enquanto estica bordas e centro em qualquer tamanho.
- **Barras (`bar`) e Scrollbars (`vscrollbar`):** ao criar tema customizado sem PNGs gerados pelo wizard, **sempre** estilizar explicitamente `style bar` (`left_bar`, `right_bar`, `ysize`) e `style vscrollbar` (`base_bar`, `thumb`, `xsize`, `unscrollable "hide"`).
- **ATL (`transform`):** suporta `on show:` / `on hide:`, `easein` / `easeout` / `linear`, `xoffset` / `yoffset`, `alpha`, `zoom`, `rotate`. Sempre condicionar impactos/shakes a `not persistent.reduce_motion`.

---

## 4. Texto, Interpolação, Tags e Fontes (`text.html`, `translation.html`)

- **Interpolação `[...]`:** aceita apenas nomes de variáveis, atributos e índices simples (`[player_name]`, `[session.attempts]`, `[detail_arc]`). **Não usar chamadas de função (`[fn()]`) nem aritmética (`[idx + 1]`) dentro de `[...]`** — pré-calcule em `$ var = ...` antes.
- **Escapar colchetes literais:** use `[[` para exibir `[` literal, ou passe `substitute=False` em `Text(...)` / `substitute False` em `text` dentro de screens (essencial ao exibir código, sintaxe ou strings dinâmicas!).
- **Text Tags (`{...}`):** `{w=0.4}` (pausa), `{cps=24}...{/cps}` (velocidade), `{nw}` (interrupção imediata), `{i}...{/i}`, `{b}...{/b}`, `{color=#...}...{/color}`.
- **Quebra de linha em `Composite`:** sempre informe `xsize=...` nos `Text(...)` dentro de `Composite(...)` para o texto quebrar limpo dentro das margens.
- **Fontes embutidas no Ren'Py 8.6.2:**
  - `DejaVuSans.ttf` **está** embutida e serve como fallback universal garantido (porém **não** tem glifos CJK/Japonês).
  - `DejaVuSansMono.ttf` **NÃO** está embutida no Ren'Py 8.6.2 (`FileNotFoundError` ao carregar!). Sempre verificar com `renpy.loadable(...)` e usar `"DejaVuSans.ttf"` como fallback final garantido; para Japonês/CJK + PT-BR/EN, usar `MPLUS1p-Regular.ttf` / `Bold.ttf` (OFL) em `game/fonts/`.

---

## 5. Sprites Modulares (`layeredimage.html`)

Para a Fase 4 (arte definitiva), `layeredimage` evita multiplicar PNGs de corpo inteiro por expressão/roupa:
```renpy
layeredimage yara:
    always "images/characters/yara_body.png"
    group outfit:
        attribute jacket default "images/characters/yara_jacket.png"
    group face auto:
        attribute neutral default
        attribute smug
        attribute blush
        attribute shock
        attribute explaining
        attribute happy
    group blush_overlay when (blush):
        attribute cheeks default "images/characters/yara_blush_fx.png"
```
- `always`: camada fixa; `group`: escolhas mutuamente exclusivas; `default`: atributo padrão; `auto`: mapeia arquivos por convenção; `when (...)`: camada condicional com lógica booleana (`and`/`or`/`not`).

---

## 6. Vozes, Callbacks e Acessibilidade Nativa (`voice.html`, `character_callbacks.html`, `self_voicing.html`)

- **Auto Voice (`config.auto_voice`):** configurar `define config.auto_voice = "audio/voice/{id}.ogg"` desde o Dia 1. Após *script freeze*, usar Launcher → **Extrair Diálogos** (`dialogue.tab`) para obter os `{id}` exatos de cada fala.
- **`voice sustain`:** mantém o áudio de voz/efeito tocando entre falas consecutivas quando desejado.
- **Character Callbacks (`Character(..., callback=fn)`):** recebe `(event, interact=True, **kwargs)` com eventos `"show"`, `"show_done"`, `"slow_done"`, `"end"` — ideal para *text blips* estilo anime verificando `if not interact: return`.
- **Acessibilidade nativa (`Shift+A` / Self-Voicing tecla `v`):** fornecer propriedade `alt _("...")` em botões só com ícone (`▲`, `▼`, `◀`, `▶`, `✕`), `imagebutton` e retratos para leitores de tela nativos do Ren'Py.

---

## 6.1 Creator-Defined Displayables — CDD (`cdd.html`, verificado na doc 8.6.x)

- **Quando usar:** só para minigames visuais/tempo real (animação de algoritmo, DAG arrastável, partículas). Formulários, editores de regras e texto ficam em Screen Language (foco por teclado, Self-Voicing e `tl/` de graça). Para animação simples, preferir ATL.
- **Classe:** subclasse de `renpy.Displayable` definida em `init python:`; repassar kwargs com `super(MinhaClasse, self).__init__(**properties)`.
- **`render(self, width, height, st, at)`** (obrigatório): devolve um `renpy.Render`. `st` = tempo desde que foi mostrado; `at` = tempo de animação da tag. É chamado de novo após `renpy.redraw(self, when)`.
- **`event(self, ev, x, y, st)`**: recebe eventos pygame com `x, y` relativos ao canto do displayable (preferir esses aos do evento). Retornar valor não-`None` encerra a interação com esse valor (vira o retorno de `call screen`); retornar `None` repassa o evento; `raise renpy.IgnoreEvent()` engole o evento. Para teclas, usar `renpy.map_event(ev, "nome_do_keymap")`.
- **`visit(self)`**: devolve a lista dos filhos (necessário para `per_interact` e predição de imagens).
- **`per_interact(self)`**: chamado a cada interação; chamar `renpy.redraw(self, 0)` aqui para o displayable acompanhar o rollback.
- **`renpy.Render(width, height)`**: `blit(render, (x, y))`, `place(d, x, y, ...)`, `canvas()` (métodos do `pygame.draw` sem o argumento surface; **sem** `arc`/`ellipse`), `get_size()`, `subsurface(rect)`, `zoom(xz, yz)` (só nos filhos).
- **Utilitários:** `renpy.render(d, w, h, st, at)` (render pode vir do cache: **nunca modificar**), `renpy.redraw(d, when)`, `renpy.timeout(seconds)` (gera evento futuro), `renpy.end_interaction(value)`, `renpy.displayable(d)`, `renpy.load_image(im)`.
- **Save/rollback:** o objeto precisa ser *pickleable*; **nunca** guardar `Render`, surfaces ou referências não-picklable nos atributos.
- **Uso em tela:** `add MinhaClasse(...)` dentro de uma `screen` (com propriedades de posição), normalmente via `call screen`.
- **Regra do Data Journey:** a CDD é **visão fina**. Regra e estado vivem numa `*Session` em `game/engines/` (Python puro, `unittest`); a CDD só lê a sessão, desenha e traduz cliques em chamadas da sessão. Todo minigame CDD tem alternativa acessível por teclado/lista em Screen Language e respeita `persistent.reduce_motion`.

## 7. Empacotamento Limpo (`build.html`)

- Excluir explicitamente arquivos de desenvolvimento em `build.classify(..., None)`: `openspec/**`, `.agents/**`, `tests/**`, `AGENTS.md`, `README.md`, `game/fonts/README.md`, `**/.gitkeep`, `**/__pycache__/**`, `**.pyc`, `**.pyo`.
- Incluir documentos legais ao jogador com `build.documentation("CREDITS.md")` e `build.documentation("LICENSE")`.
- **CLI verificada (8.6.2):** `renpy.exe|renpy.sh launcher distribute <projeto> --destination <pasta> --package <pc|win|linux|mac|market> --no-update [--format zip]`; `renpy.exe|renpy.sh <projeto> lint`. No Data Journey use `tools/build_bundle.py` e `tools/qa_gate.py`.
