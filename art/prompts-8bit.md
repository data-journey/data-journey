# Prompts 8-bit: bonecos e locais do mapa

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-30.

O mapa da cidade vai virar um mundo 8-bit visto de cima. O protagonista anda pela rua e também dentro dos locais, como num RPG de monstrinhos clássico. A referência vale só para o jeito de andar: a arte é original, sem copiar personagem, cenário, paleta ou logo de nenhum jogo.

## O que gerar, em ordem

| # | Imagem | Referência para anexar | Salvar o original em | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Protagonista | `game/images/characters/visitor_back.png` | `art/raw/map/player_sheet.png` | **Gerado** (2026-12-30) |
| 2 | Dalva | `tools/masters/dalva_master.jpg` | `art/raw/map/dalva_sheet.png` | **Gerado** (2026-12-31) |
| 3 | Rua | nenhuma | `art/raw/map/street.png` | **Gerado** (2026-12-30) |
| 4 | Padaria por dentro | nenhuma | `art/raw/map/bakery_interior.png` | **Gerado** (2026-12-31) |
| 5 | Yara | `tools/masters/yara_master.jpg` | `art/raw/map/yara_sheet.png` | **Feito** no Pixgen (2026-12-31) |
| 6 | Lia | `tools/masters/lia_master.jpg` | `art/raw/map/lia_sheet.png` | **Feito** no Pixgen (2026-12-31) |
| 7 | Íris | `tools/masters/iris_master.jpg` | `art/raw/map/iris_sheet.png` | **Feito** no Pixgen (2026-12-31) |
| 8 | Maya | `tools/masters/maya_master.jpg` | `art/raw/map/maya_sheet.png` | **Feito** no Pixgen (2026-12-31) |
| 9 | Casa por dentro | `game/images/backgrounds/player_bedroom.png` | `art/raw/map/home_interior.png` | **Feito** por código (2026-12-31) |
| 10 | Estúdio por dentro | `game/images/backgrounds/pixelneko_lobby.png` | `art/raw/map/studio_interior.png` | **Feito** por código (2026-12-31) |

**Nada a gerar.** As 10 imagens existem e já estão no jogo, em `game/images/map/`.

## Como montar cada prompt

- **Boneco:** estilo de boneco + bloco do personagem + negativo de boneco.
- **Local:** o prompt do local já está completo + negativo de local.
- Se a ferramenta não tiver campo negativo, escreva `Avoid:` e cole o negativo no fim.

## Bonecos

### Estilo (em todos os bonecos)

```text
Original 8-bit pixel art character sprite sheet for a top-down RPG, chibi proportions with a big head and small body, two heads tall, adult character. Strict grid of 3 columns by 4 rows, 12 equal frames. Row 1 walking down facing the viewer, row 2 walking left, row 3 walking right, row 4 walking up seen from behind. Column 1 left foot forward, column 2 standing still, column 3 right foot forward. Each frame drawn on a true 32x32 pixel grid, hard square pixels, no anti-aliasing, no gradients. Maximum 12 flat colours, 1-pixel dark navy outline (#1A233A). Same character, same size and same baseline in every frame, full body visible, wide empty space between frames. Flat solid pure green background (#00FF00), no ground, no shadow, no green in the character.
```

### Protagonista

O rosto dele nunca aparece no jogo. De frente, a franja cobre os olhos.

```text
Young adult man in his early 20s, short messy dark-brown hair with a long fringe that hides his eyes, no visible facial features. Plain slate-blue hoodie (#3F5478) with the hood down, dark grey trousers, white sneakers, a bright cyan (#38BDF8) badge lanyard around his neck. Slightly nervous walk.
```

### Dalva

```text
Woman around 60 years old, short dark-brown hair with silver-grey streaks, red lipstick, yellow pencil behind one ear. Cream short-sleeve blouse, burgundy apron (#9F2D3A), white dish towel over one shoulder, navy trousers. Firm, confident walk.
```

### Yara

```text
Adult woman in her mid-20s, straight dark-navy hair in a high ponytail swinging behind her, black headphones around her neck. Dark-navy zip jacket with bright cyan piping (#38BDF8), cream top, dark trousers. Upright, precise walk.
```

### Lia

```text
Adult woman in her early 20s, messy shoulder-length dark-brown hair with one cyan-and-pink streak, big amber eyes, open smile. Open navy-and-pink plaid shirt over a cream T-shirt, blue jeans. Bouncy, energetic walk.
```

### Íris

```text
Adult woman in her late 20s, short in height, blunt chin-length copper-red bob with straight bangs, round thin brass glasses. Buttoned mustard cardigan (#D99A1F), white collar, long straight navy skirt. Stiff, very neat walk with small steps.
```

### Maya

```text
Tall adult woman in her late 20s, light brown skin, very long ash-lilac hair (#B4A7C7) in one loose braid over her shoulder, sleepy eyes, small pink shell hair clip. Long open pale sky-blue coat (#BFE3F5), cream turtleneck, navy trousers, slim laptop under her arm. Slow, floating walk.
```

### Negativo de boneco

```text
smooth shading, anti-aliasing, gradient, blur, 3d render, photorealistic, high detail illustration, text, letters, numbers, logo, watermark, extra frames, different sizes, cropped feet, drop shadow, child, school uniform, revealing clothes, green clothes, existing game character, red cap, monster
```

## Locais

Formato 16:9. Sem gente: os bonecos entram pelo jogo.

### Rua

```text
Original 8-bit pixel art town street for a top-down RPG, 16:9 widescreen, seen from above with building fronts visible, true 16x16 pixel tile grid, hard square pixels, no anti-aliasing, maximum 24 flat colours. One wide horizontal street in warm sand paving. Left: a small two-storey house. Centre: a cosy corner bakery with a striped awning and a bread-shaped sign. Right: a modern glass game studio with cyan and pink details and a cat-ear roof shape. Each building has one clear front door at street level with a free path to it. A few trees, a bench, a lamp post, flower pots along the edges. Bright morning light. No people, no text, no letters, no logos.
```

### Padaria por dentro

```text
Original 8-bit pixel art bakery interior for a top-down RPG, 16:9 widescreen, one single room seen from above with the back wall visible, true 16x16 pixel tile grid, hard square pixels, no anti-aliasing, maximum 24 flat colours. Long wooden counter near the back wall with an espresso machine and a glass display of bread, shelves behind it, five round stools in front of the counter, one of them with a red cushion, two small tables, cream and burgundy checkered floor, exit door at the bottom centre. Wide clear walking paths. No people, no text, no letters, no logos.
```

### Negativo de local

```text
smooth shading, anti-aliasing, gradient, blur, 3d render, photorealistic, isometric view, side view, people, animals, text, letters, numbers, logo, watermark, national flag, existing game map, monster, blocked doors
```

## Conferir antes de aceitar

Gere 3 ou 4 opções, escolha uma e confira:

**Boneco**
- [ ] 12 quadros: 3 colunas por 4 linhas, na ordem baixo, esquerda, direita, cima.
- [ ] Mesmo tamanho e pés na mesma linha em todos os quadros da fileira.
- [ ] Corpo inteiro, sem encostar no quadro vizinho.
- [ ] Fundo verde liso, sem sombra e sem verde no personagem.
- [ ] Parece adulto e é reconhecível pela cor e pelo cabelo.
- [ ] No protagonista, os olhos não aparecem.

**Local**
- [ ] Cada porta tem caminho livre até ela.
- [ ] Nenhuma pessoa, letra ou número.
- [ ] Na rua: casa à esquerda, padaria no centro, estúdio à direita.

Se a grade sair torta, gere de novo ou conserte só o quadro ruim. Não estique a imagem.

## Entrega

1. Salve só o original, no caminho da tabela, sem recortar nem reduzir.
2. Registre cada arquivo, a ferramenta e a data no `CREDITS.md`, no mesmo commit.
3. Não mexa em `game/`: recorte, fundo transparente, redução para a grade e ligação com o jogo ficam para o agente de código.
4. Nunca em `main` ou `develop`. Push e PR só com OK do criador.
