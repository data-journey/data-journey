# Especificação: Direção de Arte Mangá e Pipeline de Assets

## Propósito

Catalogar o padrão visual estilo mangá/anime do projeto, as ferramentas recomendadas para criação de assets sem exigir experiência prévia em desenho, a organização dos arquivos no projeto Ren'Py e a estratégia de placeholders para prototipagem rápida.

---

## Requisitos

### Requirement: Identidade Visual Estilo Guia Mangá

A apresentação visual do jogo DEVE combinar estética de Visual Novel anime/mangá com elementos gráficos editoriais inspirados na série *Guia Mangá*, incluindo:
- Sprites de personagens com variações claras de expressão (neutro, feliz, explicando, chocada, brava, corada);
- Painéis didáticos estilo página de mangá com diagramas e analogias;
- Elementos expressivos de quadrinhos (balões de fala estilizados, linhas de velocidade/*speedlines* e onomatopeias visuais).

#### Scenario: Transição entre diálogo normal e explicação Guia Mangá
- **GIVEN** que uma mentora inicia a explicação de um conceito técnico
- **WHEN** a cena entra no modo explicativo
- **THEN** o jogo DEVE exibir painéis/diagramas estilizados no formato mangá que reforçam visualmente a analogia narrada

---

### Requirement: Catálogo de Ferramentas Acessíveis por Tipo de Asset

O pipeline de produção de assets DEVE priorizar ferramentas acessíveis para desenvolvedores solo sem experiência prévia em ilustração:

| Categoria | Ferramentas Recomendadas | Observação de Uso |
| :--- | :--- | :--- |
| **Sprites de Personagens** | **VRoid Studio** (grátis, 3D com visual 2D e 100% de consistência), **Mannequin Character Generator** (pago, barato, focado em VN), **IA com consistência** (NovelAI, Niji/Midjourney `--cref`, Stable Diffusion/ComfyUI + inpainting facial), packs no **itch.io** (Sutemo, Noraneko Games) | Definir 1 estilo único antes da versão final para manter coesão entre personagens |
| **Cenários (Backgrounds)** | **Foto + Filtro Mangá** no **Krita** (grátis), **GIMP** (grátis) ou **Clip Studio Paint**; packs gratuitos (**Uncle Mugen**, **Kimagure After**, **itch.io**); geração por IA | Escritório, sala de reunião com lousa branca, copa do café, quarto do protagonista |
| **UI e Efeitos Mangá** | **Figma** (grátis), **Krita** (grátis), **Photopea** (grátis) | Caixas de diálogo, tela do "notebook do estagiário", speedlines e onomatopeias |
| **Tipografia (PT-BR + EN + JA)** | **Noto Sans JP** ou **M PLUS 1p** (Google Fonts, licença OFL gratuita) | Suporte completo a acentos em português + Hiragana, Katakana e Kanji sem caracteres quebrados |
| **Áudio (BGM e SFX)** | **DOVA-SYNDROME**, **Pixabay Audio**, **Freesound.org** | Trilhas estilo anime/slice-of-life/comédia e efeitos de teclado, notificação e impacto cômico |
| **Vozes em Japonês (Dublagem / Clipes)** | **VOICEVOX** (grátis/open-source japonês com vozes estilo anime — respeitar créditos por personagem), **AivisSpeech / Style-Bert-VITS2**, ou voice actors indie (**Casting Call Club / Fiverr / Skeb**) na versão final | Usar clipes de reação curtos ou protótipo VOICEVOX no Vertical Slice; dublagem integral só após congelar roteiro |

#### Scenario: Verificação de licença antes de incluir asset de terceiros
- **GIVEN** que um asset pronto (sprite, cenário, música ou fonte) é selecionado de uma fonte externa
- **WHEN** o asset é adicionado ao projeto
- **THEN** sua origem e licença DEVEM ser registradas em um arquivo de créditos/licenças do projeto

---

### Requirement: Mini-Guia de Estilo Visual Oficial (Mangá Moderno Colorido)

Para evitar o efeito "Frankenstein Visual", todas as telas, cenários, painéis e sprites de **Data Journey** DEVEM seguir uma identidade unificada de **Mangá Moderno Colorido**:

- **Atmosfera & Paleta Principal (Modo Editorial Claro — Diálogos, HUD, Menu, Painéis *Guia Mangá*, Caderno e Tela Final):**
  - Papel mangá claro/creme: `#FAF6EE` (fundo de painéis, caderno, HUD e caixas editoriais) + sombreado quente `#EFE7D8` e borda suave `#D4C7B2`
  - Tinta azul-marinho escuro: `#1A233A` (contornos de quadrinho 3px, texto principal em papel claro, cabeçalhos) + texto secundário `#525B70`
  - Acento Ciano PixelNeko: `#38BDF8` sobre fundo escuro / **`#0369A1`** sobre papel claro (WCAG AA+)
  - Acento Rosa Neon PixelNeko: `#F472B6` sobre fundo escuro / **`#C51D66`** sobre papel claro (WCAG AA+, afinidade e marca PixelNeko)
  - Dourado SSR (*Starlight Chronicles*): **`#F5B82E`** (âmbar quente harmônico com a arte real) sobre fundo escuro / **`#A16207`** sobre papel claro (WCAG AA+, tags `SSR`, `LOCK_SSR`, Rank `S` e estrelas de vínculo)
- **Contraste do "Notebook do Estagiário" (Modo IDE Escuro — Tela de Desafio & Menus de Sistema):**
  - Superfície IDE/Terminal escura (`#161B26` / `#1E2636` / botões elevados `#273247` com contorno `#3B4A66`, seleção `#203754` — proibido azul royal `#1D4ED8`) com texto claro (`#F1F5F9`), verde `PASS` (`#4ADE80`) e vermelho `FAIL` (`#F87171`), criando separação imediata entre "momento história/mangá" e "momento mão na massa".
- **Tipografia Oficial:**
  - **Fonte principal (UI, diálogos, PT-BR + EN + JA):** **`M PLUS 1p`** (Google Fonts, licença OFL gratuita — traço levemente arredondado com estética *slice-of-life* e cobertura completa Latin + Hiragana/Katakana/Kanji).
  - **Fonte monoespaçada (código, identificadores e tabelas técnicas em inglês):** `DejaVu Sans Mono` (nativa no Ren'Py) ou `JetBrains Mono` (OFL).
- **Pipeline Alvo de Sprites Definitivos (Fase 4):**
  - **IA com consistência de personagem** (ex.: NovelAI / ComfyUI / geração com imagem de referência + *inpainting* apenas no rosto para manter cabelo, jaqueta/camisa e traço 100% idênticos entre todas as expressões).

---

### Requirement: Inventário Fechado de Assets do Capítulo 0 (Vertical Slice)

Todo asset necessário para o Capítulo 0 DEVE obedecer aos caminhos definitivos abaixo (iniciando como `Placeholder` padronizado nas Fases 2B–3 e sendo substituído sem mexer no roteiro na Fase 4):

| Categoria | Arquivo Final (`game/...`) | Especificação | Prioridade Cap. 0 | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **Cenários (2)** | `images/backgrounds/pixelneko_lobby.png`<br>`images/backgrounds/pixelneko_data_room.png` | `1920x1080` PNG | Must Have | Placeholder (arte MVP no jogo) |
| **Sprites Yara (6)** | `images/characters/yara_neutral.png`<br>`images/characters/yara_smug.png`<br>`images/characters/yara_blush.png`<br>`images/characters/yara_shock.png`<br>`images/characters/yara_explaining.png`<br>`images/characters/yara_happy.png` | Fundo transparente, altura ~950px; rabo de cavalo alto + fone + jaqueta | Must Have | Placeholder (arte MVP no jogo) |
| **Sprites Lia (5)** | `images/characters/lia_neutral.png`<br>`images/characters/lia_excited.png`<br>`images/characters/lia_grin.png`<br>`images/characters/lia_panic.png`<br>`images/characters/lia_explaining.png` | Fundo transparente, altura ~920px; mecha colorida + camisa xadrez | Must Have | Placeholder (arte MVP no jogo); `lia_blush`, `lia_sad` e `yara_sad` entraram no Cap. 2 |
| **Painéis Guia Mangá (4)** | `images/manga_panels/ch00_p1_input.png`<br>`images/manga_panels/ch00_p2_if_else.png`<br>`images/manga_panels/ch00_p3_order.png`<br>`images/manga_panels/ch00_p4_spec.png` | `1280x720` estilo página de mangá | Must Have | Placeholder (arte MVP no jogo) |
| **Painéis Guia Mangá · Laço `for` (4)** | `images/manga_panels/ch00_p5_loop.png`<br>`images/manga_panels/ch00_p6_accumulator.png`<br>`images/manga_panels/ch00_p7_loop_trap.png`<br>`images/manga_panels/ch00_p8_filter_sum.png` | `1280x720` estilo página de mangá | Must Have | Placeholder (arte MVP no jogo) |
| **Painéis Guia Mangá · Testes (4)** | `images/manga_panels/ch00_p9_test_case.png`<br>`images/manga_panels/ch00_p10_edge_cases.png`<br>`images/manga_panels/ch00_p11_read_failure.png`<br>`images/manga_panels/ch00_p12_minimal_fix.png` | `1280x720` estilo página de mangá | Must Have | Placeholder (arte MVP no jogo) |
| **Tipografia (1)** | `fonts/MPLUS1p-Regular.ttf` (+ `Bold.ttf`) | Google Fonts (OFL) | Must Have | Final |
| **BGM / SFX** | `audio/bgm/office_slice_of_life.ogg`, `challenge_focus.ogg`, `quiet_night.ogg`, `friday_incident.ogg`<br>`audio/sfx/alert.ogg`, `click.ogg`, `pass.ogg`, `fail.ogg`, `affinity.ogg`, `chat_message.ogg`, `elevator_ding.ogg`, `soft_rain.ogg` | OGG Vorbis. SFX: prontos, sintetizados por `tools/make_sfx.py`. BGM: 4 faixas provisórias, compostas por `tools/make_bgm.py`; o criador pode trocar (DOVA-SYNDROME / Freesound / Pixabay) | Should Have | Placeholder (músicas por síntese); SFX prontos |
| **Vozes JP (Clipes)** | `audio/voice/yara_<tag>.ogg` (10 tags)<br>`audio/voice/lia_<tag>.ogg` (10 tags) | OGG Vorbis (VOICEVOX no protótipo, com créditos em `CREDITS.md`) | Should Have | Falta |

**Uso do som (`game/sound.rpy`):**
- `dj_play_bgm(DJ_BGM_OFFICE)` no início do capítulo e no menu principal; `dj_run_challenge` e o treino trocam para `DJ_BGM_CHALLENGE` com fade e voltam depois para a música da cena (`dj_scene_bgm`), que também é a que toca ao carregar um save.
- Cena de madrugada usa `DJ_BGM_NIGHT`. Som de lugar, como a chuva, toca em loop no canal `ambience` com `dj_play_ambience` e para com `dj_stop_ambience`.
- O replay não troca a música.
- Sem o `.ogg` da música, a faixa anterior para e o jogo DEVE seguir em silêncio, sem erro; Preferências só mostra os volumes de Música e Vozes quando há arquivo: basta colocar o arquivo no caminho da tabela para ele tocar.
- `click` toca em todo botão pelos estilos (`activate_sound`); Testar toca `pass` ou `fail` no lugar do clique; `affinity` toca junto com o aviso `+N ♪`; `alert` toca no incidente da sala de dados.
- Os efeitos ficam com volume próximo entre si: pico de 0,25 em `fail` e 0,40 em `affinity` (`tools/make_sfx.py`).
- Todo arquivo em `game/audio/` DEVE ter o caminho citado no `CREDITS.md` (checado por `tools/repo_rules.py`).

**Orçamento dos painéis (`G3A-A2`):** cada painel `1280x720` DEVE ter ≤ 700 KB (checado por `tools/repo_rules.py`). Depois do `process_assets.py`, quantizar para PNG de 256 cores com o `ffmpeg`:

`ffmpeg -i <painel>.png -filter_complex "[0:v]format=rgb24,split[a][b];[a]palettegen=max_colors=256:reserve_transparent=0[p];[b][p]paletteuse=dither=sierra2_4a" -compression_level 100 -pred mixed <saida>.png`

Os PNGs sem compressão ficam só na máquina do criador, em `art/raw/manga_panels/` (ignorado pelo git).

**Originais brutos e processamento (23/12/2026):** os PNGs gerados (NovelAI, `832x1216`) ficam em `art/raw/characters/` (versionados como fonte, fora do bundle) e só entram em `game/images/characters/` pelo `python tools/process_assets.py --mode sprite --target-height 950|920`, seguido do QA `tools/verify_sprite_consistency.py --mode pose`.

| Expressão no jogo | Original (pose dinâmica) |
| :--- | :--- |
| `yara neutral` / `smug` / `blush` / `shock` / `explaining` | `yara_looking` / `yara_vibe` / `yara_shy` / `yara_panic` / `yara_explain` |
| `lia excited` / `explaining` / `grin` / `panic` | `lia_happy` / `lia_explain` / `lia_peace` / `lia_panic` |
| `yara happy`, `lia neutral` | lote anterior (sem pose nova ainda) |
| sem uso no roteiro | `lia_vibe` (paz no queixo + piscadinha), `lia_game` (setas de fundo embutidas: precisa limpar antes de usar) |

---

### Requirement: Coesão Visual e Estratégia de Placeholders para Desenvolvimento Ágil

O desenvolvimento do código, roteiro e mini-games NÃO DEVE ficar bloqueado aguardando arte final. O projeto DEVE suportar placeholders padronizados (silhuetas, cores sólidas rotuladas ou artes conceituais temporárias) com nomes de arquivo já definitivos para substituição direta posterior.
- **Regra de Coesão Visual (Anti-Frankenstein):** Antes de iniciar a arte definitiva na Fase 4 (Produção), a equipe DEVE travar **1 única pipeline principal de sprites** e um guia curto de paleta/estilo (evitando misturar estilos incompatíveis entre personagens, cenários e UI).

#### Scenario: Troca de placeholder por asset final sem alterar roteiro
- **GIVEN** que o Capítulo 0 utiliza `images/characters/yara_happy.png` como placeholder
- **WHEN** o sprite definitivo da Yara feliz é produzido
- **THEN** substituir o arquivo mantendo o mesmo caminho e resolução padrão (1920x1080 para cenários) DEVE atualizar todas as cenas automaticamente sem editar o código `.rpy`
