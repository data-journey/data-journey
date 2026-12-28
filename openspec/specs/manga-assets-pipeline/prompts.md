# Bíblia de Prompts & Pipeline Visual — Data Journey (Mangá Moderno Colorido)

> **Ferramenta Principal (M1 / Demo):** Geração controlada por referência (**Nano Banana**) com fluxo **Imagem-Base + Edição Facial por Referência** para 100% de consistência entre expressões.
> **Registro Legal:** Todo asset gerado é documentado em `CREDITS.md` (conforme política de transparência de lojas da Fase 1 em `openspec/specs/game-concept/spec.md`).

---

## 1. Prefixo Global de Direção de Arte (registro do Cap. 0)

> **Arte nova usa o núcleo de estilo de `story-script/assets.md`, seção 2,** que não cita obra nem estúdio e deixa a cidade sem nome. Os prompts deste arquivo ficam como registro do que gerou a arte do Cap. 0.

```text
Modern colored Japanese anime/manga Visual Novel illustration style inspired by Wotakoi and New Game!, crisp clean dark-navy ink lineart (#1A233A), vibrant cel-shaded anime coloring with soft studio lighting, warm slice-of-life tech startup atmosphere, accent palette in warm cream (#FAF6EE), sky cyan (#38BDF8), neon pink (#F472B6), and SSR gold (#F5B82E), flat 2D anime art, clean professional VN quality, no 3D render, no photorealism, no watermark, no text, no letters.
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
5. **`ch00_p5_loop.png`:** Dois painéis horizontais: gato calico apertando botão circular ciano de loop/auto-battle (esq.) + esteira levando fileira de mochilas RPG por um arco mecânico que carimba moedas de ouro automaticamente (dir.), zero texto.
6. **`ch00_p6_accumulator.png`:** Tira horizontal em 3 quadros com setas ciano e placar mecânico (`0` → `10` → `35`): pote vazio → graveto virando moedas (`10`) → geleia slime somando em cima (`35`) com o gato comemorando.
7. **`ch00_p7_loop_trap.png`:** Dois painéis de alerta com selo vermelho `X`: roda de loop virando o pote de moedas a cada volta (`0`) vs. gato saindo pela porta com só 1 pilha enquanto os outros 4 itens ficam atrás da grade com `?`.
8. **`ch00_p8_filter_sum.png`:** Gato calico de óculos escuros como porteiro da esteira levantando cancela `✓` deixando graveto e slime irem para o ouro, com cordão dourado de proteção para escudo, arco e espada SSR.
9. **`ch00_p9_test_case.png`:** Fluxo em 3 quadros: mochila entrando na máquina de testes → balança comparando estrela obtida com molde esperado → selo verde `✓` com o gato dando joinha.
10. **`ch00_p10_edge_cases.png`:** 3 mochilas lado a lado: mochila completa (`✓`), mochila sem SSR disparando inseto mecânico/alarme vermelho com o gato assustado (`✗`), e mochila vazia virada de ponta-cabeça (`✓`).
11. **`ch00_p11_read_failure.png`:** Gato detetive com lupa seguindo rastro do `✗` até engrenagem quebrada (esq.) e apontando as duas pistas visuais — arco riscado (condição errada) e porta dentro da engrenagem de loop (`return` cedo) (dir.).
12. **`ch00_p12_minimal_fix.png`:** Gato trocando com chave inglesa apenas 1 engrenagem vermelha rachada na máquina intacta (esq.) + painel comemorativo 2×3 com 6 luzes verdes `✓` e confete (dir.).

---

## 5. Adaptação Pronta para NovelAI (V3 / V4 Anime — Formato de Tags)

> **Só alternativa:** os 12 painéis do Cap. 0 que estão no jogo vieram do Nano Banana, com as descrições da seção 4 (ver `CREDITS.md`). As tags abaixo ficam prontas caso a ferramenta mude.

> **Consistência de Personagens no NovelAI:** anexar `tools/masters/yara_master.jpg` ou `tools/masters/lia_master.jpg` em **Character Reference** (NAI V4.5) ou **Vibe Transfer** (`Strength 0.55–0.65`, `Info Extracted 0.85`).
> **Resoluções sugeridas:** Sprites `832x1216` (Portrait) · Cenários & Guia Mangá `1344x768` ou `1216x832` (Landscape 16:9).
> **Pós-processamento único:** `python tools/process_assets.py --mode <sprite|background|manga_panel> --input <raw> --output <dest>`.

### Negative Prompt Padrão (Undesired Content)
- **Sprites:** `lowres, bad anatomy, bad hands, text, watermark, signature, 3d, photorealistic, cropped head, cut off arms, multiple girls, complex background, gradient background, drop shadow, blurry, extra fingers`
- **Cenários:** `1girl, 1boy, people, crowd, silhouette, text, letters, readable words, watermark, signature, flat front wall, symmetrical frontal view, sterile corporate office, 3d render, photorealistic, blurry, lowres`
- **Painéis Guia Mangá:** `text, letters, words, speech bubble, watermark, signature, 3d render, photorealistic, messy sketch, dark muddy colors, lowres`

### Lia — Sprites no NovelAI (`--target-height 920`)
- **Base (`lia_neutral`):** `1girl, solo, visual novel sprite, upper body, cowboy shot, looking at viewer, early 20s, messy shoulder-length dark brown hair, cyan and pink colored hair streak, warm amber eyes, open blue and pink plaid flannel shirt, white graphic t-shirt with small pixel cat print, relaxed friendly posture, warm neutral smile, modern anime style, cel shading, clean dark navy lineart, studio lighting, simple background, green background, flat solid #00FF00 chroma key background, no shadow on background, best quality, very aesthetic`
- **Variações de pose/expressão (substituir `relaxed friendly posture, warm neutral smile`):**
  - `lia_excited`: `both fists raised, energetic pose, starry eyes, beaming open-mouth smile`
  - `lia_grin`: `peace sign, winking, mischievous cat-like grin, playful posture`
  - `lia_panic`: `hands on head, leaning forward, panicked expression, sweatdrop, wavy open mouth`
  - `lia_explaining`: `one hand raised gesturing, bright enthusiastic mentor smile, open mouth`

### Cenários no NovelAI (`--mode background`)
- **`pixelneko_lobby.png`:** `no humans, scenery, indoors, anime background art, visual novel background, modern tokyo indie game studio reception, dynamic two-point diagonal perspective, depth of field, glass office partitions, dev workstations and dual monitors visible behind glass, exposed modern ceiling with track lights, large sunlit windows, warm morning sunlight beams, cool blue ambient shadows, angled wooden reception desk, monstera plant, espresso machine bar on side, glass shelf with fantasy figurines, framed fantasy dragon painting on wall, dark analytics screen with abstract cyan and red chart lines, open foreground floor space, kyoto animation style, crisp painterly anime bg, best quality, very aesthetic`
- **`pixelneko_data_room.png`:** `no humans, scenery, indoors, anime background art, visual novel background, lively game startup data engineering office, dynamic two-point diagonal perspective, banks of dual curved monitors with glowing dark-mode cyan charts, glass whiteboard with colorful hand-drawn flowcharts and sticky notes, ergonomic chairs, coffee mugs on desk, subtle cyan and pink accent lighting, large windows with afternoon sunlight, exposed modern studio ceiling, open foreground space, kyoto animation style, crisp painterly anime bg, best quality, very aesthetic`

### Painéis do Guia Mangá no NovelAI (`--mode manga_panel`)
- **`ch00_p1_input.png`:** `no humans, educational manga illustration, clean 2d flat anime diagram, warm cream paper background, crisp dark navy ink lineart, three-step horizontal visual flowchart with cyan arrows, left rpg backpack with glowing sword and potion, center stylized mechanical filter gears, right golden padlock vault and coin pouch, sky cyan pink and gold accents, no text, best quality, very aesthetic`
- **`ch00_p2_if_else.png`:** `chibi cute pixel cat mascot wearing tiny bodyguard sunglasses, standing at a stylized manga crossroads with branching glowing cyan and gold arrows, holding a glowing rarity badge tag, educational manga infographic style, warm cream paper background, crisp dark navy ink lineart, cel shading, sky cyan pink and gold accents, no text, best quality, very aesthetic`
- **`ch00_p3_order.png`:** `no humans, educational manga two-panel comparison diagram, warm cream paper background, crisp dark navy ink lineart, top panel comical red warning showing a glowing golden legendary dragon sword falling into a trash bin by mistake, bottom panel clean green approval showing the golden dragon sword safely protected inside a glowing golden padlock shield, anime cel shading, no text, best quality, very aesthetic`
- **`ch00_p4_spec.png`:** `no humans, clean manga guide visual chart divided into three horizontal rows, warm cream paper background, crisp dark navy ink lineart, top row glowing golden dragon sword arrow pointing to golden padlock, middle row blue shield and purple bow arrow pointing to neat rpg backpack, bottom row wooden stick and slime gel arrow pointing to gold coins, sky cyan pink and gold accents, no text, best quality, very aesthetic`
