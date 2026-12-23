# Bíblia de Prompts & Pipeline Visual — Data Journey (Mangá Moderno Colorido)

> **Ferramenta Principal (M1 / Demo):** Geração controlada por referência (**Nano Banana**) com fluxo **Imagem-Base + Edição Facial por Referência** para 100% de consistência entre expressões.
> **Registro Legal:** Todo asset gerado é documentado em `CREDITS.md` (conforme política de transparência de lojas da Fase 1 em `openspec/specs/game-concept/spec.md`).

---

## 1. Prefixo Global de Direção de Arte (Obrigatório em Todos os Prompts)

```text
Modern colored Japanese anime/manga Visual Novel illustration style inspired by Wotakoi and New Game!, crisp clean dark-navy ink lineart (#1A233A), vibrant cel-shaded anime coloring with soft studio lighting, warm slice-of-life tech startup atmosphere, accent palette in warm cream (#FAF6EE), sky cyan (#38BDF8), neon pink (#F472B6), and SSR gold (#FACC15), flat 2D anime art, clean professional VN quality, no 3D render, no photorealism, no watermark, no text, no letters.
```

---

## 2. Âncoras de Personagens (Sprites — Fundo Chroma-Key `#00FF00` para Recorte Limpo)

### Yara — Engenheira de Dados Sênior / Tech Lead (`game/images/characters/yara_*.png`, altura alvo ~950px)
- **Âncora Base (`yara_neutral`):**
  > Half-body Japanese Visual Novel character sprite (waist-up / thighs-up), centered with comfortable margins and zero cropping of head or arms, facing slightly 3/4 toward the viewer. Young woman in her mid-20s, Senior Data Engineer Tech Lead: sleek dark-navy/black hair tied in a neat high ponytail with soft side bangs, sharp intelligent dark eyes, stylish modern dark-navy startup zip jacket with subtle cyan trim over a crisp light cream casual top, sleek matte-black over-ear headphones resting casually around her neck, relaxed composed posture with one hand lightly resting at her side. Calm, slightly cool neutral expression. Placed on a completely flat, solid, uniform pure bright chroma-key green background (#00FF00) with zero shadows on the background and zero props touching edges.
### Estratégia de Poses Dinâmicas (Evitar "Boneca Travada")
- **Regra *Hub-and-Spoke*:** nunca gerar em cadeia (`neutral -> smug -> shock`); toda variação parte do Master congelado em `tools/masters/`.
- **2 a 3 Poses Base por personagem (Fase 4 / polimento M1):**
  - **Yara:** Pose A (relaxada: `neutral`, `happy`), Pose B (braços cruzados / mão ajustando o fone: `smug`, `blush`, `explaining`), Pose C (susto / recuo com mãos erguidas: `shock`).
  - **Lia:** Pose A (relaxada: `neutral`), Pose B (enérgica / gesticulando: `excited`, `grin`, `explaining`), Pose C (pânico com mãos na cabeça / segurando notebook: `panic`).
- **Processamento Multiplataforma (Windows / Linux / macOS — `tools/process_assets.py`, Python padrão):**
  - `python tools/process_assets.py --mode sprite --input <raw> --output <dest.png> --target-height 950` (remove chroma-key `#00FF00` com flood-fill + bolsas internas + despill anti-halo em 2 passadas e redimensiona para RGBA PNG).
  - `--mode background` (`1920x1080`) e `--mode manga_panel` (`1280x720`).
- **QA Automático Multiplataforma (Windows / Linux / macOS — `tools/verify_sprite_consistency.py`, 100% Python padrão):**
  - `--mode expression` (mesma pose base): valida Dimensão, Alpha, Silhueta `IoU >= 96%`, `BodyMAE <= 12.0`, `FaceMAE >= 2.5` e `0px` de chroma-key verde.
  - `--mode pose` (pose corporal diferente da mesma personagem): valida Dimensão, Alpha, proporção de opacidade e `0px` de chroma-key verde sem travar os braços na mesma posição.

- **Regra de Consistência das Demais 5 Expressões da Yara:**
  > Using the exact reference image of Yara, keep her hair, high ponytail, headphones around her neck, dark-navy startup jacket, cream top, pose, body proportions, framing, lineart weight, lighting, and flat solid #00FF00 chroma-key green background 100% IDENTICAL. Change ONLY her facial expression (eyes, eyebrows, mouth, and subtle anime expression cues):
  - **`yara_smug`:** confident playful smirk, one eyebrow slightly raised, sharp amused eyes.
  - **`yara_blush`:** flustered tsundere blush across cheeks, eyes glancing slightly sideways avoiding direct eye contact, small tight embarrassed mouth.
  - **`yara_shock`:** wide shocked eyes with tiny pupils, raised eyebrows, open mouth in comedic horror, subtle manga shock lines near temples.
  - **`yara_explaining`:** focused serious-but-approachable mentor expression, clear gaze forward, mouth slightly open as if explaining clearly.
  - **`yara_happy`:** rare genuine warm gentle smile, softened eyes, quiet pride.

### Lia — Dev Python / Backend (`game/images/characters/lia_*.png`, altura alvo ~920px)
- **Âncora Base (`lia_neutral`):**
  > Half-body Japanese Visual Novel character sprite (waist-up / thighs-up), centered with comfortable margins and zero cropping of head or arms, facing slightly 3/4 toward the viewer. Energetic young woman in her early 20s, Python Backend Developer: lively messy shoulder-length dark brown hair with a bright cyan-and-pink colored side streak, bright expressive warm amber eyes, open cozy plaid flannel overshirt (dark blue/pink plaid) worn over a cute light graphic t-shirt with a tiny pixel-cat emblem, cheerful approachable posture. Friendly relaxed neutral smile. Placed on a completely flat, solid, uniform pure bright chroma-key green background (#00FF00) with zero shadows on the background.
- **Demais 4 Expressões (Edição por Referência da `lia_neutral`):**
  - **`lia_excited`:** huge sparkling starry eyes, beaming open-mouth excited smile, bursting with caffeine energy.
  - **`lia_grin`:** mischievous playful cat-like grin, winking or half-lidded amused eyes, proud of her Python hacks.
  - **`lia_panic`:** wide panicked anime eyes with sweat drop on cheek, wavy frantic open mouth, comedic alarm.
  - **`lia_explaining`:** enthusiastic bright mentor smile, attentive eyes, mouth open mid-explanation.

---

## 3. Cenários (`game/images/backgrounds/*.png`, 16:9 — `1920x1080` — Direção Anti-AI-Slop)

> **Regras Anti-AI-Slop obrigatórias para cenários:**
> - **PROIBIDO** parede frontal chapada e simétrica com objetos alinhados em fila + iluminação bege genérica de consultório.
> - **OBRIGATÓRIO** perspectiva oblíqua diagonal de **2 pontos de fuga**, 3 planos de profundidade (primeiro plano / plano médio / fundo), divisórias de vidro revelando o estúdio vivo atrás, contraste entre sombras frias azuladas e luz solar quente no estilo *Kyoto Animation* (*New Game!* / *Wotakoi*), teto moderno de startup e zero sticker 2D colado na parede.

### `pixelneko_lobby.png` — Recepção da PixelNeko Studios (Open House)
> Authentic Japanese anime studio background painting (*Kyoto Animation* / *New Game!* / *Wotakoi* craft, 16:9 widescreen, 1920x1080). Dynamic two-point oblique diagonal perspective looking across a lively Tokyo indie game studio reception into full-height dark-framed glass office partitions revealing dev workstations, dual monitors, pendant track lights on an exposed modern ceiling, and bright city-sky windows beyond. Cool sky-blue ambient shadows contrasting with warm diagonal morning sunlight on polished studio flooring. Angled reception counter with artbooks, monstera plant, visitor badge tray, sleek dark espresso bar tucked naturally to one side, glass shelf with fantasy figurines, hand-painted framed Astral Dragon artwork, and one angled dark analytics monitor showing abstract cyan/red chart lines. Open foreground space for sprites and dialogue box. Zero people, zero text, zero watermarks.

### `pixelneko_data_room.png` — Sala do Time de Dados da PixelNeko Studios
> Authentic Japanese anime studio background painting (*Kyoto Animation* / *New Game!* craft, 16:9 widescreen, 1920x1080). Dynamic two-point diagonal perspective inside a lived-in game data engineering workspace: angled banks of dual curved monitors glowing with dark-mode cyan charts, glass whiteboard covered in hand-drawn colorful flowcharts and neon sticky notes, ergonomic chairs, coffee mugs, subtle cyan (#38BDF8) and pink (#F472B6) accent lighting, large sunlit windows showing afternoon sky, and exposed modern startup ceiling. Clean open foreground space for character sprites and dialogue box. Zero people, zero readable text, zero watermarks.

---

## 4. Painéis Estilo *Guia Mangá* (`game/images/manga_panels/ch00_p*.png`, 16:9 — `1280x720`)

> **Regra Multi-Idioma (PT-BR / EN / JA):** ZERO frases em português queimadas na imagem! As ilustrações devem ser **diagramas visuais limpos estilo Guia Mangá** em papel creme (`#FAF6EE`) com traço marinho (`#1A233A`) e acentos ciano/rosa/dourado — usando no máximo ícones de RPG, setas e (quando fizer sentido) os tokens universais em inglês (`rarity`, `C`, `R`, `SR`, `SSR`, `LOCK_SSR`, `KEEP`, `SELL`), enquanto cabeçalhos e legendas são renderizados pelo Ren'Py no idioma ativo!

1. **`ch00_p1_input.png`:** Fluxo visual horizontal em 3 quadros estilo *Guia Mangá* (`[Mochila com Espada/Poção]` → `[Engrenagem/Funil de Regras]` → `[Cofre Trancado / Mochila / Moedas de Ouro]`), papel creme `#FAF6EE`, zero frases.
2. **`ch00_p2_if_else.png`:** Diagrama estilo quadrinho mangá de um pequeno guarda-costas chibi/gato pixelado numa encruzilhada com placas de raridade (`C`, `R`, `SR`, `SSR`) inspecionando uma etiqueta brilhante e apontando caminhos de bifurcação.
3. **`ch00_p3_order.png`:** Quadrinho cômico estilo mangá em 2 painéis mostrando a ordem de cima para baixo: no topo, uma seta gigante de "lixo/venda" engolindo acidentalmente uma espada dourada lendária brilhante (alerta vermelho cômico `X`) vs. no painel correto a espada dourada sendo protegida primeiro no topo (selo verde `✓`).
4. **`ch00_p4_spec.png`:** Infográfico limpo estilo página de Guia Mangá em 3 faixas organizadas de cima para baixo: (1) Espada Dourada Brilhante (`SSR`) → Cadeado Dourado (`LOCK_SSR`), (2) Escudo Azul + Arco Roxo (`R` / `SR`) → Mochila Segura (`KEEP`), (3) Graveto + Geleia Slime (`C` / `ELSE`) → Moedas de Ouro (`SELL`).
