# Prompts do Capítulo 1: cenários, ilustrações e Guia Mangá

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-30.

Os sprites da Yara, da Lia e da Dalva já estão no jogo. O que ainda aparece como quadro liso com texto são 9 cenários, 2 ilustrações, 56 painéis do Guia Mangá (14 folhas de 4 quadros) e os ícones do chat (1 folha).

**Andamento (2026-12-31):** `9/9` cenários gerados · `2/2` ilustrações · `1/1` folha de ícones do chat (`8/8` avatares) · `14/14` folhas do Guia Mangá (`56/56` quadros) gerados.

**Os nomes de arquivo daqui são os que o jogo carrega.** Se outro documento usar um nome diferente (`pixelneko_terrace`, `ch01_cg1`, `ch01_p1_variable`), vale o daqui. Com o arquivo no lugar certo, a arte aparece sozinha.

## Ordem

1. Cenários, de cima para baixo na tabela: **comece pela sala de reunião e pela copa**, que o criador já viu vazias; as outras seguem a ordem em que o jogador as encontra.
2. As 2 ilustrações.
3. A folha de ícones do chat.
4. As folhas do Guia Mangá, na ordem dos episódios.

O fundo do mapa (`city_map`) não está aqui: ele vai virar o mapa 8-bit de `art/prompts-8bit.md`.

## Como montar cada prompt

- **Cenário:** núcleo + estilo de cenário + prompt da imagem + negativo de cenário.
- **Ilustração:** núcleo + estilo de ilustração + prompt da imagem + negativo de ilustração, com as referências anexadas.
- **Ícones do chat:** núcleo + prompt da folha + negativo de ícone.
- **Guia Mangá:** núcleo + estilo do Guia + prompt da folha + negativo do Guia.
- Se a ferramenta não tiver campo negativo, escreva `Avoid:` e cole o negativo no fim.

### Núcleo (em todos)

```text
Modern colourful manga visual novel illustration, flat 2D anime look, crisp clean dark-navy ink outlines (#1A233A) with slightly varied line weight, cel shading with two tones and soft studio light, warm slice-of-life office comedy mood. Palette: warm paper cream (#FAF6EE), dark navy ink (#1A233A), sky cyan (#38BDF8), neon pink (#F472B6), amber gold (#F5B82E) used sparingly as a highlight. Friendly, all-ages, professional finish. No text, no letters, no numbers, no logos, no watermark.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | Lugar | Onde aparece | Referência para anexar | Situação |
| :-- | :-- | :-- | :-- | :-- |
| `pixelneko_meeting_room.png` | Sala de reunião | 1.3 e 1.9 | `game/images/backgrounds/pixelneko_data_room.png` | **Gerado** (2026-12-31) |
| `pixelneko_break_room.png` | Copa | 1.4, 1.8 e Bond da Lia | `game/images/backgrounds/pixelneko_data_room.png` | **Gerado** (2026-12-31; geladeira, pia e torneira filtrada incluídas) |
| `pixelneko_corridor.png` | Corredor de vidro | 1.1, 1.3, 1.5 e 1.8 | `game/images/backgrounds/pixelneko_data_room.png` | **Gerado** (2026-12-31) |
| `corner_bakery.png` | Padaria da esquina | as manhãs do café e 1.7 | nenhuma | **Gerado** (2026-12-31) |
| `player_bedroom.png` | Quarto do protagonista, de dia | manhãs, antes do mapa | nenhuma | **Gerado** (2026-12-31) |
| `pixelneko_server_room.png` | Sala de servidores | 1.4, 1.8 e Bond da Yara | nenhuma | **Gerado** (2026-12-31) |
| `pixelneko_lobby_blank_night.png` | Lobby à noite | 1.6 e 1.9 | `game/images/backgrounds/pixelneko_lobby.png` | **Gerado** (2026-12-31) |
| `pixelneko_stairwell.png` | Escada de emergência | 1.6 e 1.7 | nenhuma | **Gerado** (2026-12-31) |
| `pixelneko_rooftop.png` | Terraço | 1.7 e 1.9 | nenhuma | **Gerado** (2026-12-31) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Lobby à noite · `pixelneko_lobby_blank_night.png`

```text
Edit the reference image of the studio lobby to a quiet evening after hours: city dusk outside the glass doors, ceiling lights off except one warm spot over the dragon painting, the wall monitor turned into an empty dark navy screen with nothing drawn on it, casting a faint cyan glow on the wooden floor, long shadows, a lonely but safe feeling. Same camera and same objects. No people.
```

### Terraço · `pixelneko_rooftop.png`

```text
Rooftop terrace of a small office building on a windy morning, wide shot, oblique perspective. Low parapet, a clothesline tied between two poles, a few folding chairs, one plastic plant in a vase, water tank and pipes, big blue sky with fast clouds, low city around with trees. Fresh light, playful mood, lots of open floor. No people.
```

### Copa · `pixelneko_break_room.png`

```text
Narrow office kitchen of a small game startup at the end of the afternoon, eye level, oblique two-point perspective, same building and same art style as the attached data room. A long counter with free space, low and strong enough to sit on, holding a silver espresso machine treated like the star of the room and a microwave. A sink with a separate filtered-water tap and a few unwashed mugs. A tall fridge at the side. Shelves with colourful mugs, low cupboards. A snack vending machine with a blank glowing panel. A small round table with two stools. An open doorway towards the office. Warm late light from one side window, homely and slightly messy. Free space on the left and right for standing characters. No food on the table. No people.
```

### Corredor de vidro · `pixelneko_corridor.png`

```text
Office corridor in the morning beside the glass wall of a data team room, eye level, strong diagonal perspective. Glass partitions with wooden frames and half-lowered roller blinds on the left, behind them the soft blurred glow of monitors, a plain wall with one bench and a potted plant on the right, a tall window at the far end with trees outside. Warm sunlight in stripes across a wooden floor, cool soft shadows, a place for short private talks. Empty floor in the foreground. No people.
```

### Sala de reunião · `pixelneko_meeting_room.png`

```text
Small startup meeting room, wide shot from one corner, oblique two-point perspective, same building and same art style as the attached data room. A long wooden table with exactly six mismatched chairs, no two alike. Alone in the very centre of the table sits a small round conference loudspeaker with one single button and one tiny green light, clearly visible: it is the "person" everyone in this scene talks to. A wall screen switched off, a white board with faint wiped marks, a glass wall and a door towards the corridor, soft carpet with free floor beside the table. The area under the table is visible, big enough to hide two people. Bright neutral daylight that works for both morning and afternoon, slightly tense mood, as if somebody is about to speak. Free space on the left and right for standing characters. No party decorations. No people.
```

### Padaria da esquina · `corner_bakery.png`

```text
Small old-fashioned neighbourhood bakery early in the morning, seen from the customer side at eye level, oblique two-point perspective. A long wooden counter with a glass display of bread rolls and cream buns, four round stools, one of them with a worn cushion, a hot griddle with a little steam, an oven glowing amber in the back, a small notebook hanging from a nail on the wall, shelves with jars, a street window with golden light. Free space behind the counter for one character. Modest and cared for. No people.
```

### Sala de servidores · `pixelneko_server_room.png`

```text
Small cold server room, eye level, looking down one narrow aisle in perspective. Two rows of dark racks with tiny green and cyan lights, neatly tied cables, a metal cabinet with one door ajar, a wall clock trio showing different hours without numbers, floor vents, a little free floor to sit on beside a rack. Cool cyan light with a small warm lamp at the end, humming, private, like a hiding place. No people.
```

### Escada de emergência · `pixelneko_stairwell.png`

```text
Emergency stairwell of an office building, seen from a landing, looking up one flight and down another in strong diagonal perspective. Concrete steps, navy handrail, a red fire extinguisher, a frosted window letting in soft afternoon light, a forgotten coffee cup on a step. Echoing, private, a good place for a secret talk. No people.
```

### Quarto do protagonista, de dia · `player_bedroom.png`

```text
Small bedroom of a young adult who has just started a new job, early morning, eye level, oblique perspective. An unmade single bed, a desk with a plain closed laptop and a paper cup, a slate-blue hoodie on the chair, a shelf with figures of invented creatures and a small golden dragon, sneakers by the door, one window with a low city and trees outside. Fresh pale sunlight across the floor, hopeful and a little messy. Empty floor in the foreground. No people.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG. Referências: `tools/masters/lia_master.jpg` na primeira, `tools/masters/yara_master.jpg` na segunda e `game/images/characters/visitor_back.png` nas duas.

| Arquivo final | Cena | Situação |
| :-- | :-- | :-- |
| `ch01_clothesline.png` | O varal das fichas | **Gerado** (2026-12-31) |
| `ch01_elevator_door.png` | A porta do elevador | **Gerado** (2026-12-31) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### O varal das fichas · `ch01_clothesline.png`

```text
Rooftop terrace, windy morning, wide shot from low on the floor. Dozens of blank white index cards hang from a clothesline with wooden pegs and flutter like the laundry of a very large family. Below them, sitting on the floor with their backs half turned, Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) laughing mid-sentence with one hand still holding pegs, and the intern (adult man, early 20s, short dark-brown hair, plain grey-blue hoodie, seen from behind, face not visible) holding up two identical blank cards against the light, comparing them. Bright sky, fast clouds, long shadows of the cards crossing the floor. It looks funny at first and slightly uncanny on a second look.
```

### A porta do elevador · `ch01_elevator_door.png`

```text
Office lobby at dusk, medium shot from inside an elevator looking out. Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) holds the sliding door open with one foot, cool and tired, not smiling, eyes slightly to the side. In one hand she offers a sheet of paper with a signature squiggle at the bottom, in the other a plain visitor badge on a cord. In the foreground, the shoulder and half-raised hand of the intern (adult man, early 20s, short dark-brown hair, plain grey-blue hoodie, seen from behind, face not visible). Behind her, a warm spot lights a golden dragon painting and a deflating gold balloon rolls on the wooden floor. Cold elevator light against warm lobby light, a held breath, relief about to arrive.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

## Ícones do chat

Hoje cada pessoa do chat aparece como uma letra num quadrado. Pasta final: `game/images/avatars/`. Tamanho final: 256x256, PNG, um arquivo por ícone.

Uma folha 4x2, para cortar em 8. O Capítulo 1 usa 4 (Yara, Lia, Bento e Dora); os outros entram nos próximos capítulos. Bento, Dora e Zeca não têm rosto no jogo, por isso todo ícone é um objeto.

Arquivos, na ordem: `avatar_visitor.png`, `avatar_yara.png`, `avatar_lia.png`, `avatar_iris.png`, `avatar_maya.png`, `avatar_bento.png`, `avatar_dora.png`, `avatar_zeca.png` · **Situação:** **Gerado** (2026-12-31, folha original em `art/raw/avatars/avatars_sheet.png` e 8 ícones `256x256` em `game/images/avatars/`)

```text
A sheet of eight round chat icons in two rows of four, equal size, evenly spaced, one object each, no people and no faces: 1 a blank visitor badge on a cord, 2 matte-black over-ear headphones, 3 a cat sticker peeling off a laptop lid, 4 a closed cardboard box with a blank label, 5 a folded umbrella, 6 a coffee mug with a small toy rocket in it, 7 a stopwatch wrapped in a ribbon, 8 a caramel pudding wearing tiny sunglasses. Each icon has its own flat background: grey, navy, pink, gold, pale cyan, cream, soft pink, dark navy. Thick clean outline, readable at 48 pixels.
```

### Negativo de ícone

```text
text, letters, numbers, logo, brand, watermark, signature, people, faces, hands, photorealistic, 3d render, blurry, lowres, tiny details, uneven grid, more than eight icons
```

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB.

| # | Folha (conceito) | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- |
| 1 | Variável e texto | `ch01_p1_jars.png` a `ch01_p4_swap.png` | **Gerado** (2026-12-31) |
| 2 | f-string | `ch01_p5_same_card.png` a `ch01_p8_own_name.png` | **Gerado** (2026-12-31) |
| 3 | Métodos de texto | `ch01_p9_text_methods.png` a `ch01_p12_text_methods.png` | **Gerado** (2026-12-31) |
| 4 | Ler o erro | `ch01_p13_read_error.png` a `ch01_p16_read_error.png` | **Gerado** (2026-12-31) |
| 5 | Tipos e `int()` | `ch01_p17_int.png` a `ch01_p20_int.png` | **Gerado** (2026-12-31) |
| 6 | Comparação: `True` ou `False` | `ch01_p21_boolean.png` a `ch01_p24_boolean.png` | **Gerado** (2026-12-31) |
| 7 | `and`, `or` e `not` | `ch01_p25_and_or_not.png` a `ch01_p28_and_or_not.png` | **Gerado** (2026-12-31) |
| 8 | Lista e índice | `ch01_p29_list_index.png` a `ch01_p32_list_index.png` | **Gerado** (2026-12-31) |
| 9 | Fatia de lista | `ch01_p33_slice.png` a `ch01_p36_slice.png` | **Gerado** (2026-12-31) |
| 10 | `append` com filtro | `ch01_p37_append.png` a `ch01_p40_append.png` | **Gerado** (2026-12-31) |
| 11 | Dicionário | `ch01_p41_dict.png` a `ch01_p44_dict.png` | **Gerado** (2026-12-31) |
| 12 | Lista de dicionários | `ch01_p45_list_of_dicts.png` a `ch01_p48_list_of_dicts.png` | **Gerado** (2026-12-31) |
| 13 | Função e `return` | `ch01_p49_function.png` a `ch01_p52_function.png` | **Gerado** (2026-12-31) |
| 14 | Escopo | `ch01_p53_scope.png` a `ch01_p56_scope.png` | **Gerado** (2026-12-31) |

**Texto nunca vai na imagem.** Se um quadro citar número, nome ou mensagem de erro, desenhe a etiqueta, a tela ou o papel **em branco**: o jogo escreve por fora, em 3 idiomas.

### Estilo do Guia

```text
Wordless educational manga page, one sheet divided into a strict 2 by 2 grid of four equal 16:9 frames, read left to right and top to bottom, thin navy frame borders (#1A233A), equal gutters. Warm cream paper background (#FAF6EE), light radial speed lines only where there is surprise. Recurring mascot: a small round white calico kitten with orange patches on its ears and tail, two legs, very expressive face, no clothes unless described. Simple props, one idea per frame, large readable shapes. Allowed symbols: arrows, check mark, cross, question mark. No letters, no words, no numbers, no speech balloons with text.
```

### Variável e texto

Arquivos, na ordem: `ch01_p1_jars.png`, `ch01_p2_label.png`, `ch01_p3_print.png`, `ch01_p4_swap.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A kitten scratches its head in front of a shelf full of identical jars with no labels. Frame 2: The kitten ties a blue tag to one of the jars and drops a golden star inside it. Frame 3: A robot arm holds up the shape of the tag, and only the tagged jar slides forward. Frame 4: The star inside the jar is replaced by a pink gem. The tag stays the same.
```

### f-string: um valor dentro da frase

Arquivos, na ordem: `ch01_p5_same_card.png`, `ch01_p6_window.png`, `ch01_p7_behind.png`, `ch01_p8_own_name.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A printing press spits out a row of identical invitations, all with the same grey silhouette. Frame 2: The kitten cuts a glowing blue window in the middle of one invitation. Frame 3: Tagged jars slide behind the window in the invitation, and their contents show through it. Frame 4: Three players, with sword, moon and slime icons, happily hold an invitation with their own icon.
```

### Métodos de texto

Arquivos, na ordem: `ch01_p9_text_methods.png`, `ch01_p10_text_methods.png`, `ch01_p11_text_methods.png`, `ch01_p12_text_methods.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A moon-shaped pin arrives in far too much bubble wrap, its edge made of tall and short blocks. Frame 2: The kitten trims the extra wrap from both ends with scissors, never touching the pin. Frame 3: A small iron presses all the blocks on the pin's edge down to the same height. Frame 4: The clean pin sits in a welcome card. The original messy package still waits on the table, unchanged.
```

### Ler o erro

Arquivos, na ordem: `ch01_p13_read_error.png`, `ch01_p14_read_error.png`, `ch01_p15_read_error.png`, `ch01_p16_read_error.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A laptop glows red and the kitten slams the lid shut, like a pot about to boil over. Frame 2: The kitten lifts the lid by two fingers and peeks at a long paper scroll full of grey bars. Frame 3: The kitten reads the scroll from the bottom up. The last bar glows gold. Frame 4: A dotted arrow runs from the golden bar to a shelf, where the wrong tag is swapped for the right one.
```

### Tipos e int()

Arquivos, na ordem: `ch01_p17_int.png`, `ch01_p18_int.png`, `ch01_p19_int.png`, `ch01_p20_int.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: Two paper slips, one with three coins drawn on it and one with a single coin, are glued end to end like train cars. Frame 2: The paper train grows longer and longer. Tiny kittens throw confetti while the main kitten sweats. Frame 3: The kitten feeds the slips into a hand-cranked mint that turns paper into real metal coins. Frame 4: The real coins make one small, honest pile on a scale.
```

### Comparação: True ou False

Arquivos, na ordem: `ch01_p21_boolean.png`, `ch01_p22_boolean.png`, `ch01_p23_boolean.png`, `ch01_p24_boolean.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A round loudspeaker asks one big question mark. Beside it, piled coins and a goal flag. Frame 2: The kitten measures the coin pile against a height line marked by the flag. Frame 3: A wall switch with only two positions, joined to one green lamp and one red lamp. Frame 4: The red lamp lights up and the kitten shows it honestly to the loudspeaker.
```

### and, or e not

Arquivos, na ordem: `ch01_p25_and_or_not.png`, `ch01_p26_and_or_not.png`, `ch01_p27_and_or_not.png`, `ch01_p28_and_or_not.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A kitten walks into a gym, takes a photo of itself and walks straight out. Frame 2: A gate with two locks in a row opens only for the visitor carrying both keys. Frame 3: A wall with two side-by-side doors lets a visitor through with either key. Frame 4: A turnstile flips a red badge over and lets in only the visitor who does not have one.
```

### Lista e índice

Arquivos, na ordem: `ch01_p29_list_index.png`, `ch01_p30_list_index.png`, `ch01_p31_list_index.png`, `ch01_p32_list_index.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: Three kittens queue on a path that starts at a front door. Frame 2: The first kitten is still at the door in pajamas, with zero footprints behind it. Frame 3: A helper counts one footprint and puts the gold crown on the second kitten by mistake, confetti falling. Frame 4: The helper counts no footprints at all and the crown lands on the kitten in pajamas.
```

### Fatia de lista

Arquivos, na ordem: `ch01_p33_slice.png`, `ch01_p34_slice.png`, `ch01_p35_slice.png`, `ch01_p36_slice.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A loaf of bread is cut into slices, each slice with a different player icon baked in. Frame 2: One gate marks where to start and a second marks where to stop, closing before the third slice. Frame 3: A slice with a pudding icon is left outside beside an empty bronze picture frame. Frame 4: The second gate moves one place, three slices sit in three frames, and the whole loaf is still there behind them.
```

### append com filtro

Arquivos, na ordem: `ch01_p37_append.png`, `ch01_p38_append.png`, `ch01_p39_append.png`, `ch01_p40_append.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: A long line of kittens waits outside a party, next to an empty row of chairs. Frame 2: A doorman kitten in sunglasses checks if each guest is holding a game controller. Frame 3: Guests with a controller enter one at a time and take the next free chair, while the others chat with a guard. Frame 4: The doorman counts the filled chairs, and the line outside has not changed.
```

### Dicionário

Arquivos, na ordem: `ch01_p41_dict.png`, `ch01_p42_dict.png`, `ch01_p43_dict.png`, `ch01_p44_dict.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: The kitten sticks colorful labels on the three drawers of a dresser. Frame 2: The kitten points at the two dots between a blank label and an open drawer with three small stars inside. Frame 3: The kitten calls a name at the dresser, and a single drawer pops open. Frame 4: The kitten counts drawers with one paw and pulls the empty space beside the dresser, and a blank red slip of paper flies out.
```

### Lista de dicionários

Arquivos, na ordem: `ch01_p45_list_of_dicts.png`, `ch01_p46_list_of_dicts.png`, `ch01_p47_list_of_dicts.png`, `ch01_p48_list_of_dicts.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: The kitten balances a tall stack of identical cards, each with the same three labels. Frame 2: The kitten takes the top card off the stack and holds it up in front of its face. Frame 3: The kitten opens the same drawer on every card that goes by and drops a coin into a piggy bank. Frame 4: Cards hung side by side on a clothesline, and the kitten notices they're all nearly the same.
```

### Função e return

Arquivos, na ordem: `ch01_p49_function.png`, `ch01_p50_function.png`, `ch01_p51_function.png`, `ch01_p52_function.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: Nine identical machines stand in a row; one hides a wrong red gear, and the kitten is startled. Frame 2: The kitten builds a single machine with one hopper on top, one button and one exit chute at the bottom. Frame 3: Baskets go one by one through the same machine while the kitten presses the button. Frame 4: The result slides out of the machine's chute into the kitten's paws; beside it, a megaphone is left unplugged.
```

### Escopo

Arquivos, na ordem: `ch01_p53_scope.png`, `ch01_p54_scope.png`, `ch01_p55_scope.png`, `ch01_p56_scope.png`

```text
Four-frame wordless sheet, 2x2. Frame 1: Inside a tiny kitchen with the door closed, the kitten washes a mountain of dishes. Frame 2: Outside, another kitten looks for a dish and finds only the closed door, with a question mark. Frame 3: A serving hatch opens in the kitchen door and a paw passes out one clean dish. Frame 4: The kitten outside puts the dish in a jar with a blank tag and walks away happy.
```

### Negativo do Guia

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, speech bubble, caption, messy sketch, realistic cat, more than four frames, uneven grid
```

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local.
- Salvar o original em `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/avatars/` ou `art/raw/manga_panels/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: `--mode background` para cenário e ilustração. Para a folha, cortar em 4 e usar `--mode manga_panel`.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.
