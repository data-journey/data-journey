# Prompts do Capítulo 4: Guia Mangá, cenário, ilustrações e objeto

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 4 a Maya entra na equipe, a Yara conta o segredo dela e o time precisa dizer aos investidores que o número era falso.

**Total:** 9 folhas do Guia Mangá (36 quadros) · 1 arquivo de cenário · 2 arquivos de ilustração · 1 arquivo de objeto.

**O que pode ser feito já e o que é provisório.** As folhas do Guia Mangá podem ser geradas agora: dependem do conceito, não das falas. Cenários, ilustrações, sprites e objetos foram escritos a partir das cenas planejadas, mas **as falas finais ainda não existem**. Antes de gerar cada um, confira se a cena final não citou um objeto novo.

**Os nomes de arquivo daqui valem.** Se outro documento usar um nome diferente, siga este.

## Ordem

1. As folhas do Guia Mangá, na ordem dos episódios.
2. Cenários, de cima para baixo na tabela.
3. Ilustrações, de cima para baixo na tabela.
4. Objetos, de cima para baixo na tabela.

As listas seguem a ordem em que as imagens aparecem na história.

## Como montar cada prompt

Junte, nesta ordem: **núcleo** + **estilo do tipo** + **prompt da imagem** + **negativo do tipo**. Anexe as referências da tabela. Se a ferramenta não tiver campo negativo, escreva `Avoid:` e cole o negativo no fim.

### Núcleo (em todos)

```text
Modern colourful manga visual novel illustration, flat 2D anime look, crisp clean dark-navy ink outlines (#1A233A) with slightly varied line weight, cel shading with two tones and soft studio light, warm slice-of-life office comedy mood. Palette: warm paper cream (#FAF6EE), dark navy ink (#1A233A), sky cyan (#38BDF8), neon pink (#F472B6), amber gold (#F5B82E) used sparingly as a highlight. Friendly, all-ages, professional finish. No text, no letters, no numbers, no logos, no watermark.
```

## Atenção neste capítulo

- A Maya já tem as 6 expressões no jogo, e `yara_sad` também. **Não** refazer.
- Na sexta do 4.5 ele está de camisa branca e gravata, não de moletom.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Arquivo como tabela | 4.1 | `ch04_p1_file_table.png` a `ch04_p4_file_table.png` | **No jogo** (2027-01-02) |
| 2 | Coluna x linha | 4.1 | `ch04_p5_columnar.png` a `ch04_p8_columnar.png` | **No jogo** (2027-01-02) |
| 3 | CTE | 4.2 | `ch04_p9_cte.png` a `ch04_p12_cte.png` | **No jogo** (2027-01-02) |
| 4 | ROW_NUMBER | 4.2 | `ch04_p13_row_number.png` a `ch04_p16_row_number.png` | **No jogo** (2027-01-02) |
| 5 | LAG | 4.3 | `ch04_p17_lag.png` a `ch04_p20_lag.png` | **No jogo** (2027-01-02) |
| 6 | Soma acumulada | 4.3 | `ch04_p21_running_sum.png` a `ch04_p24_running_sum.png` | **No jogo** (2027-01-02) |
| 7 | QUALIFY | 4.4 | `ch04_p25_qualify.png` a `ch04_p28_qualify.png` | **No jogo** (2027-01-02) |
| 8 | Retenção por período | 4.4 | `ch04_p29_retention.png` a `ch04_p32_retention.png` | **No jogo** (2027-01-02) |
| 9 | Ler o plano | 4.5 | `ch04_p33_read_plan.png` a `ch04_p36_read_plan.png` | **No jogo** (2027-01-02) |

**Folha pronta** quer dizer: gerada, conferida e guardada em `art/raw/manga_panels/`. O corte em 4 quadros entra no jogo junto com o episódio que usa a folha, para o pacote não crescer antes da hora.

**Texto nunca vai na imagem.** Etiqueta, tela, placa e papel ficam **em branco**: o jogo escreve por fora, em 3 idiomas. As personagens das folhas são sempre gatos, nunca pessoas.

### Estilo do Guia

```text
Wordless educational manga page, one sheet divided into a strict 2 by 2 grid of four equal 16:9 frames, read left to right and top to bottom, thin navy frame borders (#1A233A), equal gutters. Warm cream paper background (#FAF6EE), light radial speed lines only where there is surprise. Recurring mascot: a small round white calico kitten with orange patches on its ears and tail, two legs, very expressive face, no clothes unless described. Simple props, one idea per frame, large readable shapes. Allowed symbols: arrows, check mark, cross, question mark. No letters, no words, no numbers, no speech balloons with text. Every character in every frame is a cat with the same body as the mascot, never a human being. Any second character (visitor, clerk, guest, player, customer, owner, neighbour, partner) is a different cat, grey tabby. Clock faces show only two hands, calendar pages only empty squares, dials only small ticks.
```

### Negativo do Guia

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, speech bubble, caption, messy sketch, realistic cat, more than four frames, uneven grid, humans
```

### Arquivo como tabela (4.1)

Arquivos, na ordem: `ch04_p1_file_table.png`, `ch04_p2_file_table.png`, `ch04_p3_file_table.png`, `ch04_p4_file_table.png`

**Tem de ficar claro sem legenda:** dá para ler os arquivos onde eles estão, sem carregar tudo para outro lugar.

```text
Four-frame wordless sheet, 2x2. Frame 1: loose folders from many departments pile up, and a long line of trucks waits to carry them to a warehouse. Frame 2: the kitten lays a glass tabletop straight over the folders on the floor. Frame 3: through the glass the scattered pages look like one tidy table. Frame 4: a librarian cat in a mustard cardigan gently puts a tiny raincoat on the pile of folders.
```

### Coluna x linha (4.1)

Arquivos, na ordem: `ch04_p5_columnar.png`, `ch04_p6_columnar.png`, `ch04_p7_columnar.png`, `ch04_p8_columnar.png`

**Tem de ficar claro sem legenda:** guardar por coluna deixa pegar só a gaveta que interessa.

```text
Four-frame wordless sheet, 2x2. Frame 1: a kitten pulls whole heavy files off a shelf only to read the calendar corner of each. Frame 2: a cabinet turns ninety degrees, so every drawer now holds a single kind of field. Frame 3: it pulls out just the calendar drawer. Frame 4: a snail with whole files is still at the start while a rocket with one drawer has already landed.
```

### CTE (4.2)

Arquivos, na ordem: `ch04_p9_cte.png`, `ch04_p10_cte.png`, `ch04_p11_cte.png`, `ch04_p12_cte.png`

**Tem de ficar claro sem legenda:** uma pergunta enorme vira três passos com nome.

```text
Four-frame wordless sheet, 2x2. Frame 1: one enormous knot of rope stands for a question asked all at once. Frame 2: the kitten unties it into three trays marked with pictograms: a door, footprints, a return arrow. Frame 3: each tray feeds the next one. Frame 4: four different cats look at the three trays and nod together.
```

### ROW_NUMBER (4.2)

Arquivos, na ordem: `ch04_p13_row_number.png`, `ch04_p14_row_number.png`, `ch04_p15_row_number.png`, `ch04_p16_row_number.png`

**Tem de ficar claro sem legenda:** cada dono tem a própria fila, da caneca mais antiga à mais nova, e a numeração recomeça do um em cada fila, sem tirar nenhuma caneca.

```text
Four-frame wordless sheet, 2x2. Frame 1: coffee mugs in three colours stand mixed on a counter, some old with cobwebs, some fresh and steaming. Frame 2: the kitten makes one row for each colour, and in every row the oldest cobwebbed mug comes first and the steaming one last. Frame 3: walking along a row, the kitten paints one dot on the first mug, two on the second, three on the third, and then starts again with one dot on the next row. Frame 4: all the mugs are still there, in three rows of different lengths, and every row starts with a one-dot mug.
```

### LAG (4.3)

Arquivos, na ordem: `ch04_p17_lag.png`, `ch04_p18_lag.png`, `ch04_p19_lag.png`, `ch04_p20_lag.png`

**Tem de ficar claro sem legenda:** cada barra olha a anterior e mede a diferença.

```text
Four-frame wordless sheet, 2x2. Frame 1: a row of weekly bars stands like kittens in a line. Frame 2: each bar looks over its shoulder, and a pale copy of the previous bar appears beside it. Frame 3: the kitten measures the gap between the bar and the pale copy. Frame 4: the first bar of the line looks back and finds nobody there, only an empty dotted outline.
```

### Soma acumulada (4.3)

Arquivos, na ordem: `ch04_p21_running_sum.png`, `ch04_p22_running_sum.png`, `ch04_p23_running_sum.png`, `ch04_p24_running_sum.png`

**Tem de ficar claro sem legenda:** o copo de cada semana guarda tudo o que o anterior tinha mais a semana nova, então nem semana fraca faz o total cair.

```text
Four-frame wordless sheet, 2x2. Frame 1: a line of small jars, each with sand of a different colour and a different amount, and one empty tall glass behind each jar. Frame 2: the kitten fills the second glass with a layer of the first jar's colour and then a layer of its own jar's colour on top. Frame 3: every glass now holds all the layers of the glass before it plus one new layer, and the row of glasses climbs like a staircase. Frame 4: the last jar has only a pinch of sand, the kitten braces for a drop, and yet its glass is still one thin layer taller than the glass before.
```

### QUALIFY (4.4)

Arquivos, na ordem: `ch04_p25_qualify.png`, `ch04_p26_qualify.png`, `ch04_p27_qualify.png`, `ch04_p28_qualify.png`

**Tem de ficar claro sem legenda:** primeiro numera, depois só passa quem é o número um.

```text
Four-frame wordless sheet, 2x2. Frame 1: every kitten carries a messy stack of old and new cards of itself. Frame 2: each stack is sorted with the newest valid card on top, marked with one dot. Frame 3: a gate placed after the marking lets only one-dot cards through. Frame 4: each kitten leaves with exactly one card.
```

### Retenção por período (4.4)

Arquivos, na ordem: `ch04_p29_retention.png`, `ch04_p30_retention.png`, `ch04_p31_retention.png`, `ch04_p32_retention.png`

**Tem de ficar claro sem legenda:** em cada prazo, conta-se quantos do grupo inteiro voltaram, e quem chegou ontem ainda não entra na conta do prazo longo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a small group of kittens with matching blue towels arrives at a beach at sunrise, and the calico kitten greets them. Frame 2: the calico kitten plants three posts along the shore: a near one with one sun, a middle one with a short row of suns and a far one with a moon. Frame 3: at every post the whole blue group is drawn again, solid for those who came back and in dotted outline for those who did not. Frame 4: a new group with red towels has just arrived beside the near post, and at the far post the calico kitten keeps their place empty, with no outlines, only an hourglass still running.
```

### Ler o plano (4.5)

Arquivos, na ordem: `ch04_p33_read_plan.png`, `ch04_p34_read_plan.png`, `ch04_p35_read_plan.png`, `ch04_p36_read_plan.png`

**Tem de ficar claro sem legenda:** ler o caminho antes evita visitar a cidade inteira.

```text
Four-frame wordless sheet, 2x2. Frame 1: a courier kitten visits every house in a whole city to deliver one hot pastry. Frame 2: it unrolls the route map on the ground and reads it step by step from the bottom. Frame 3: it crosses out all neighbourhoods except one street. Frame 4: the pastry arrives still steaming.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pastel_stall.png` | Barraca de pastel | Bond da Maya, Rank 1 | `game/images/backgrounds/corner_bakery.png` | Bom ter | **Gerado** (2027-01-02) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Barraca de pastel · `pastel_stall.png`

Cena de fila: a Maya deixa onze pessoas passarem antes de escolher o próprio pastel. O balcão tem de estar livre para as duas personagens na frente.

```text
Street food stall selling fried pastries on a street corner at night, seen from the queue at eye level, oblique two-point perspective. A striped cloth awning in cream and pink, a wide pan with rising steam, golden half-moon pastries draining on a rack, squeeze bottles of sauce, a stack of paper napkins, four plastic stools, a string of warm bulbs, blurred city lights behind. Free paved space in front of the counter for two standing characters. Cosy, smells good, noisy even when empty. No people, blank menu board.
```

**Conferir:** ausência de pessoas, placas em branco e chão livre dos dois lados, para as personagens.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch04_cg1.png` | Dez centímetros | 4.4, cena 3 | `tools/masters/yara_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_server_room.png` | Essencial | **Gerado** (2027-01-02) |
| `ch04_cg2.png` | Duas capas | 4.5, cena 3 | `tools/masters/yara_master.jpg`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/maya_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_meeting_room.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### Dez centímetros · `ch04_cg1.png`

É o segredo da Yara. Ela só consegue contar sem olhar para ele, e chega dez centímetros para o lado para ele caber.

```text
Narrow aisle of a dark server room, morning but no daylight, low camera at floor level. Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones worn over her ears) sits on the floor against a rack, knees up, looking at one small green light as she speaks. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) sits beside her, listening. She has just moved a little to the side to leave him a place away from the cold vent, and the small gap between them is the centre of the picture. Two paper coffee cups wait on the floor at the end of the aisle. Cyan and green points of light, one soft warm edge light on her face. The aisle is the one of the attached server room: tall navy racks, white floor tiles, metal floor vents. A small closed box of screws sits on the floor beside her hand. They do not touch. Exactly two people.
```

**Conferir:** fone **nos ouvidos** (só aqui); os dois não se encostam; olhar dela na luz verde.

### Duas capas · `ch04_cg2.png`

Alguém pergunta "vocês sabiam?". Em cima da mesa, todos parados. Embaixo, a Lia segura a mão dele.

```text
Meeting room at 5 p.m., split composition above and under the table. Above: a wall screen with two blank presentation covers side by side, one tall gold and one shorter cyan, and Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) frozen in front of them, a remote in her hand. Seated in profile, Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) with one hand on her headphones, and Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) very upright with a pen. In the middle third of the frame, just below the table edge and well above the dialogue box area, unseen by the others: the hand of Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) holding the hand of the intern (adult man, early 20s, short dark-brown hair, white shirt with a badly knotted navy tie instead of his usual hoodie, seen from behind, face not visible). Cold screen light above, warm low sunlight below. The longest silence of a meeting. The room is the attached meeting room with its mismatched chairs and the small round loudspeaker in the centre of the table. One empty chair stands beside Maya. Investors are never shown. Exactly five people.
```

**Conferir:** cinco pessoas; mãos dadas legíveis e fora da área da caixa de diálogo; capas sem letras. É a imagem mais difícil do capítulo: se falhar, gere em duas partes (sala e detalhe das mãos) e junte.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ranking_print.png` | Print do ranking com dois furos de grampo | 4.2 e final A | nenhuma | Essencial | **Gerado** (2027-01-02) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Print do ranking com dois furos de grampo · `ranking_print.png`

Ele encontra este papel guardado na gaveta da Yara. No final dela, vai para um porta-retrato.

```text
A printed game ranking sheet inside a clear plastic sleeve, portrait format, straight front view, carefully flattened with faint old fold marks, two tiny staple holes in the upper left corner. At the top a small faint golden dragon emblem, below it ten rows made of plain grey bars instead of names, one row softly highlighted in gold. Looked after for a long time.
```

**Conferir:** **dois** furos no canto; barras no lugar das letras; uma linha dourada.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch04.md`, seção "Assets e prompts".
