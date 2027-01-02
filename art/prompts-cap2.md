# Prompts do Capítulo 2: Guia Mangá, cenários, ilustrações e objetos

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 2 ele descobre que parte dos jogadores nasceu às 3h07 da manhã. O tom vai de comédia de escritório a madrugada quieta.

**Total:** 17 folhas do Guia Mangá (68 quadros) · 2 arquivos de cenário · 2 arquivos de ilustração · 2 arquivos de objeto.

**O que pode ser feito já e o que é provisório.** As folhas do Guia Mangá podem ser geradas agora: dependem do conceito, não das falas. Cenários, ilustrações, sprites e objetos foram escritos a partir das cenas planejadas, mas **as falas finais ainda não existem**. Antes de gerar cada um, confira se a cena final não citou um objeto novo.

**Os nomes de arquivo daqui valem.** Se outro documento usar um nome diferente, siga este.

## Ordem

1. As folhas do Guia Mangá, na ordem dos episódios.
2. Cenários, de cima para baixo na tabela.
3. Ilustrações, de cima para baixo na tabela.
4. Objetos, de cima para baixo na tabela.

Itens "Bom ter" ficam para o fim da lista deles.

## Como montar cada prompt

Junte, nesta ordem: **núcleo** + **estilo do tipo** + **prompt da imagem** + **negativo do tipo**. Anexe as referências da tabela. Se a ferramenta não tiver campo negativo, escreva `Avoid:` e cole o negativo no fim.

### Núcleo (em todos)

```text
Modern colourful manga visual novel illustration, flat 2D anime look, crisp clean dark-navy ink outlines (#1A233A) with slightly varied line weight, cel shading with two tones and soft studio light, warm slice-of-life office comedy mood. Palette: warm paper cream (#FAF6EE), dark navy ink (#1A233A), sky cyan (#38BDF8), neon pink (#F472B6), amber gold (#F5B82E) used sparingly as a highlight. Friendly, all-ages, professional finish. No text, no letters, no numbers, no logos, no watermark.
```

## Atenção neste capítulo

- Já estão no jogo e **não** devem ser refeitos: corredor, padaria de dia, sala de reunião, copa, sala de servidores, sala de dados de dia, `lia_blush`, `lia_sad` e os ícones do chat.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | try / except | 2.1 | `ch02_p1_try_except.png` a `ch02_p4_try_except.png` | **No jogo** (2027-01-01) |
| 2 | .get | 2.1 | `ch02_p5_none_get.png` a `ch02_p8_none_get.png` | **No jogo** (2027-01-01) |
| 3 | Ordenar | 2.2 | `ch02_p9_sort.png` a `ch02_p12_sort.png` | **No jogo** (2027-01-01) |
| 4 | lambda | 2.2 | `ch02_p13_lambda.png` a `ch02_p16_lambda.png` | **No jogo** (2027-01-01) |
| 5 | Comprehension | 2.3 | `ch02_p17_comprehension.png` a `ch02_p20_comprehension.png` | **No jogo** (2027-01-01) |
| 6 | set | 2.3 | `ch02_p21_set.png` a `ch02_p24_set.png` | **No jogo** (2027-01-01) |
| 7 | Contar por grupo | 2.4 | `ch02_p25_count_group.png` a `ch02_p28_count_group.png` | **No jogo** (2027-01-01) |
| 8 | Cruzar por id | 2.4 | `ch02_p29_match_by_id.png` a `ch02_p32_match_by_id.png` | **No jogo** (2027-01-01) |
| 9 | Módulo e import | 2.5 | `ch02_p33_import.png` a `ch02_p36_import.png` | **No jogo** (2027-01-01) |
| 10 | Datas | 2.5 | `ch02_p37_dates.png` a `ch02_p40_dates.png` | **No jogo** (2027-01-01) |
| 11 | CSV | 2.6 | `ch02_p41_csv.png` a `ch02_p44_csv.png` | **No jogo** (2027-01-01) |
| 12 | JSON | 2.6 | `ch02_p45_json.png` a `ch02_p48_json.png` | **No jogo** (2027-01-01) |
| 13 | Classe | 2.7 | `ch02_p49_class.png` a `ch02_p52_class.png` | **No jogo** (2027-01-01) |
| 14 | Método | 2.7 | `ch02_p53_method.png` a `ch02_p56_method.png` | **No jogo** (2027-01-01) |
| 15 | Herança | 2.8 | `ch02_p57_inheritance.png` a `ch02_p60_inheritance.png` | **No jogo** (2027-01-01) |
| 16 | super() | 2.8 | `ch02_p61_super.png` a `ch02_p64_super.png` | **No jogo** (2027-01-01) |
| 17 | raise | 2.9 | `ch02_p65_raise.png` a `ch02_p68_raise.png` | **No jogo** (2027-01-01) |

**No jogo** (2027-01-01) quer dizer: gerada, conferida e guardada em `art/raw/manga_panels/`. O corte em 4 quadros entra no jogo junto com o episódio que usa a folha, para o pacote não crescer antes da hora.

**Texto nunca vai na imagem.** Etiqueta, tela, placa e papel ficam **em branco**: o jogo escreve por fora, em 3 idiomas. As personagens das folhas são sempre gatos, nunca pessoas.

### Estilo do Guia

```text
Wordless educational manga page, one sheet divided into a strict 2 by 2 grid of four equal 16:9 frames, read left to right and top to bottom, thin navy frame borders (#1A233A), equal gutters. Warm cream paper background (#FAF6EE), light radial speed lines only where there is surprise. Recurring mascot: a small round white calico kitten with orange patches on its ears and tail, two legs, very expressive face, no clothes unless described. Simple props, one idea per frame, large readable shapes. Allowed symbols: arrows, check mark, cross, question mark. No letters, no words, no numbers, no speech balloons with text. Every character in every frame is a cat with the same body as the mascot, never a human being. Any second character (visitor, clerk, guest, player, customer, owner, neighbour, partner) is a different cat, grey tabby. Clock faces show only two hands, calendar pages only empty squares, dials only small ticks.
```

### Negativo do Guia

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, speech bubble, caption, messy sketch, realistic cat, more than four frames, uneven grid, humans
```

### try / except (2.1)

Arquivos, na ordem: `ch02_p1_try_except.png`, `ch02_p2_try_except.png`, `ch02_p3_try_except.png`, `ch02_p4_try_except.png`

**Tem de ficar claro sem legenda:** um item com defeito não derruba o resto, e ele é contado, não escondido.

```text
Four-frame wordless sheet, 2x2. Frame 1: cards ride a conveyor belt until one blank card jams it and every lamp turns red. Frame 2: the kitten hangs a safety net under the belt. Frame 3: the blank card drops into the net and the belt keeps moving. Frame 4: the kitten counts the cards in the net with beads on a counting frame, hiding none.
```

### .get (2.1)

Arquivos, na ordem: `ch02_p5_none_get.png`, `ch02_p6_none_get.png`, `ch02_p7_none_get.png`, `ch02_p8_none_get.png`

**Tem de ficar claro sem legenda:** quem pede já leva um valor reserva; se a gaveta existe, volta o que está nela; se não existe, volta a reserva, e nada quebra.

```text
Four-frame wordless sheet, 2x2. Frame 1: a filing cabinet has a star drawer but only a hole where the moon drawer should be, and the kitten falls halfway into the hole. Frame 2: at a small service counter, the kitten hands a clerk cat a star card together with its own grey spare box. Frame 3: the star drawer is there, so the clerk cat hands over the golden star from inside it, and the grey box stays unused on the counter. Frame 4: the kitten shows a moon card, the clerk cat finds only the hole and calmly hands over the grey spare box, and nobody falls.
```

### Ordenar (2.2)

Arquivos, na ordem: `ch02_p9_sort.png`, `ch02_p10_sort.png`, `ch02_p11_sort.png`, `ch02_p12_sort.png`

**Tem de ficar claro sem legenda:** a ordem normal vai do menor para o maior, uma alavanca inverte, e só os números não dizem de quem é cada um.

```text
Four-frame wordless sheet, 2x2. Frame 1: coloured columns of different heights stand in a messy row. Frame 2: the kitten claps and the columns step into a clean staircase, shortest first, so the kitten is left holding a winner's crown over the tiniest column, with a question mark. Frame 3: the kitten pulls a big lever and the same staircase turns around, tallest first. Frame 4: the crown sits on the tallest column, but a group of player kittens looks on with question marks, nobody knowing which column is whose.
```

### lambda (2.2)

Arquivos, na ordem: `ch02_p13_lambda.png`, `ch02_p14_lambda.png`, `ch02_p15_lambda.png`, `ch02_p16_lambda.png`

**Tem de ficar claro sem legenda:** a janelinha escolhe o campo que ordena, a ficha anda inteira, e quem empata mantém a ordem em que já estava.

```text
Four-frame wordless sheet, 2x2. Frame 1: player cards on little legs wait in a line, each with a cat portrait and several pictogram fields, a red card somewhere ahead of a blue one. Frame 2: the kitten holds a small cardboard frame over a card, and its window reveals only the star field. Frame 3: the whole cards change places by the stars in the window, most stars first, and each keeps its own portrait. Frame 4: the red and the blue card show the same stars, and dotted arrows from their old places show the red one still ahead of the blue one.
```

### Comprehension (2.3)

Arquivos, na ordem: `ch02_p17_comprehension.png`, `ch02_p18_comprehension.png`, `ch02_p19_comprehension.png`, `ch02_p20_comprehension.png`

**Tem de ficar claro sem legenda:** de cada ficha sai uma cópia da etiqueta, na mesma ordem, e as fichas originais continuam inteiras.

```text
Four-frame wordless sheet, 2x2. Frame 1: the kitten drags a huge sack of full player cards up a staircase. Frame 2: the kitten feeds one card into a compact machine, which drops a copy of the card's coloured tag on a tray while the card rolls out whole on the other side. Frame 3: a line of cards goes through the same machine, and the tray fills with one tag for each card, in the same order of colours. Frame 4: the kitten hands the light tray of tags to a strict librarian cat in a mustard cardigan, who nods once, and the sack of whole cards rests behind them.
```

### set (2.3)

Arquivos, na ordem: `ch02_p21_set.png`, `ch02_p22_set.png`, `ch02_p23_set.png`, `ch02_p24_set.png`

**Tem de ficar claro sem legenda:** repetidos não entram, e a ordem se perde.

```text
Four-frame wordless sheet, 2x2. Frame 1: a tray holds many tags and several have exactly the same shape. Frame 2: a shape-sorter box has only one hole for each shape. Frame 3: repeated tags bounce off, and inside the box one of each floats in no particular order. Frame 4: a librarian cat in a mustard cardigan opens the gate for the kitten carrying the box.
```

### Contar por grupo (2.4)

Arquivos, na ordem: `ch02_p25_count_group.png`, `ch02_p26_count_group.png`, `ch02_p27_count_group.png`, `ch02_p28_count_group.png`

**Tem de ficar claro sem legenda:** na primeira vez que uma ilha aparece, cria-se o contador dela; nas seguintes, só se soma mais um.

```text
Four-frame wordless sheet, 2x2. Frame 1: a paper map with invented island shapes lies on a corridor floor beside a bag of coffee beans. Frame 2: the first bean lands on an island with nothing beside it, and the kitten hurries to set up a new counting frame there with a single bead. Frame 3: another bean lands on the same island, and the kitten just slides one more bead onto the frame that is already there. Frame 4: the kitten lines up the counting frames side by side, one for each island, and compares them at a glance.
```

### Cruzar por id (2.4)

Arquivos, na ordem: `ch02_p29_match_by_id.png`, `ch02_p30_match_by_id.png`, `ch02_p31_match_by_id.png`, `ch02_p32_match_by_id.png`

**Tem de ficar claro sem legenda:** o fio liga só quem tem a mesma etiqueta dos dois lados; quem ficou sem par também aparece.

```text
Four-frame wordless sheet, 2x2. Frame 1: two boards face each other: one with island cards, one with event tickets. Frame 2: the kitten ties a thread between cards and tickets that share the same tag shape. Frame 3: a few cards have no partner on the other board, and their loose thread hangs in the air with a question mark. Frame 4: the tied pairs are gathered in one neat stack, and the ones without a partner stay in a separate, visible stack.
```

### Módulo e import (2.5)

Arquivos, na ordem: `ch02_p33_import.png`, `ch02_p34_import.png`, `ch02_p35_import.png`, `ch02_p36_import.png`

**Tem de ficar claro sem legenda:** consertar um lugar só conserta todo mundo que usa.

```text
Four-frame wordless sheet, 2x2. Frame 1: a photocopier duplicates a machine that has a small crack, and every copy is cracked too. Frame 2: the kitten repairs one, and the copies in the background stay broken and dusty. Frame 3: a single machine stands in the middle with two desks connected to it by cables. Frame 4: one repair makes both desks light up green, and a mug sits on top of the copier's button.
```

### Datas (2.5)

Arquivos, na ordem: `ch02_p37_dates.png`, `ch02_p38_dates.png`, `ch02_p39_dates.png`, `ch02_p40_dates.png`

**Tem de ficar claro sem legenda:** a data congelada se abre em partes, e dá para pegar só a hora de cada ficha.

```text
Four-frame wordless sheet, 2x2. Frame 1: a player card carries a calendar and a clock frozen together in one block of ice, and the kitten knocks on it. Frame 2: the ice opens into three separate parts: a calendar page, a dial with a short hour hand and a dial with a long minute hand, all without numerals. Frame 3: the kitten lifts out only the short-hand dial, and the other parts stay in place. Frame 4: a row of player cards each wears its own short-hand dial, the hands pointing in different directions, and the kitten tilts its head to follow one of them.
```

### CSV (2.6)

Arquivos, na ordem: `ch02_p41_csv.png`, `ch02_p42_csv.png`, `ch02_p43_csv.png`, `ch02_p44_csv.png`

**Tem de ficar claro sem legenda:** a proteção já vem em volta do nome; a tesoura comum não a enxerga, e a ferramenta certa não corta ali.

```text
Four-frame wordless sheet, 2x2. Frame 1: a proud king cat stands on a long paper ribbon divided by little hook marks, one of them inside his own name plate, which is already wrapped in a clear bubble. Frame 2: the kitten cuts at every hook with plain scissors, straight through the bubble too. Frame 3: half of the king ends up in the wrong column, sitting confused on an island. Frame 4: on a fresh copy of the same ribbon, the kitten rolls a cutter with a small round eye that sees the bubble and hops over it, and the king stays whole in his own column.
```

### JSON (2.6)

Arquivos, na ordem: `ch02_p45_json.png`, `ch02_p46_json.png`, `ch02_p47_json.png`, `ch02_p48_json.png`

**Tem de ficar claro sem legenda:** o pacote abre em gavetas com nome, e dá para pegar uma só.

```text
Four-frame wordless sheet, 2x2. Frame 1: a flat folded sheet arrives by elevator, sealed with a gear stamp. Frame 2: it unfolds into a pop-up cabinet with labelled pictogram drawers and small lists inside. Frame 3: the kitten takes just one drawer out. Frame 4: the opened drawer shows a small list, and the kitten reads its items one by one while the rest of the cabinet stays closed.
```

### Classe (2.7)

Arquivos, na ordem: `ch02_p49_class.png`, `ch02_p50_class.png`, `ch02_p51_class.png`, `ch02_p52_class.png`

**Tem de ficar claro sem legenda:** um molde junta num objeto só o que estava em tiras separadas.

```text
Four-frame wordless sheet, 2x2. Frame 1: four long ribbons (faces, stars, islands, calendars) are pinned side by side, and one slips so everyone gets the wrong island. Frame 2: the kitten unrolls a mould shaped like a player card. Frame 3: the mould stamps out complete cards, each with its own face, star, island and calendar. Frame 4: the finished cards walk away on little legs, each carrying its own things in a backpack.
```

### Método (2.7)

Arquivos, na ordem: `ch02_p53_method.png`, `ch02_p54_method.png`, `ch02_p55_method.png`, `ch02_p56_method.png`

**Tem de ficar claro sem legenda:** o botão é feito uma vez no molde, e cada ficha responde com os próprios dados.

```text
Four-frame wordless sheet, 2x2. Frame 1: three clerk cats measure the same player card with three different rulers and argue. Frame 2: the kitten carves one round button and one small lamp into the card mould itself. Frame 3: two cards come out of the mould with the same button, the kitten presses both, and the lamp lights up on the card with footprints but stays dark on the card without them. Frame 4: all three clerk cats look at the lamps, agree and put their rulers away.
```

### Herança (2.8)

Arquivos, na ordem: `ch02_p57_inheritance.png`, `ch02_p58_inheritance.png`, `ch02_p59_inheritance.png`, `ch02_p60_inheritance.png`

**Tem de ficar claro sem legenda:** o molde novo aproveita o antigo e acrescenta só um bolso.

```text
Four-frame wordless sheet, 2x2. Frame 1: two almost equal cards lie on the desk at night, and one also has a magnifier sticker. Frame 2: the kitten takes the original card mould instead of carving a new one. Frame 3: a second mould snaps on top of the first and adds only a small notes pocket. Frame 4: both cards walk through the same gate, and the second wears a question mark ribbon, not handcuffs.
```

### super() (2.8)

Arquivos, na ordem: `ch02_p61_super.png`, `ch02_p62_super.png`, `ch02_p63_super.png`, `ch02_p64_super.png`

**Tem de ficar claro sem legenda:** primeiro o molde original preenche a parte dele, depois vem o que é novo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a new card has a full notes pocket but its face and calendar are blank. Frame 2: the kitten pulls a bell rope that runs down to the original mould. Frame 3: the original mould fills in face and calendar first, and only then the pocket is attached. Frame 4: the complete card stands proudly under a desk lamp beside a slice of pizza.
```

### raise (2.9)

Arquivos, na ordem: `ch02_p65_raise.png`, `ch02_p66_raise.png`, `ch02_p67_raise.png`, `ch02_p68_raise.png`

**Tem de ficar claro sem legenda:** parar de propósito e avisar é melhor que publicar errado.

```text
Four-frame wordless sheet, 2x2. Frame 1: a printer is about to publish a shiny golden chart while a pipe leaks behind it. Frame 2: the kitten weighs two baskets that should match, and the scale tilts. Frame 3: it pulls a big red brake lever and the printer stops at once. Frame 4: the kitten raises a flag showing the tilted scale, and a small team gathers to look.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pixelneko_data_room_night.png` | Sala de dados, de madrugada | 2.8; volta em 6.5, 7.6, 7.7 e no fim | `game/images/backgrounds/pixelneko_data_room.png` | Essencial | **No jogo** (2027-01-01) |
| `corner_bakery_rain.png` | Padaria da esquina, chuva às 6h10 | Bond da Lia, Rank 2 | `game/images/backgrounds/corner_bakery.png` | Bom ter | **No jogo** (2027-01-01) |
| `pixelneko_corridor_night.png` | Corredor às 23h, mesma arte de dia com a luz trocada | 2.8, cena 1 | `game/images/backgrounds/pixelneko_corridor.png` | Essencial | **No jogo** (2027-01-01) |
| `pixelneko_break_room_dim.png` | Copa apagada, mesma arte de dia com a luz trocada | 2.8, tempo livre | `game/images/backgrounds/pixelneko_break_room.png` | Essencial | **No jogo** (2027-01-01) |
| `pixelneko_meeting_room_night.png` | Sala de reunião à noite, mesma arte de dia com a luz trocada | Bond da Yara, Rank 2 | `game/images/backgrounds/pixelneko_meeting_room.png` | Essencial | **No jogo** (2027-01-01) |
| `player_bedroom_night.png` | Quarto dele à noite, mesma arte de dia com a luz trocada | 2.4, 2.6 e 2.9 | `game/images/backgrounds/player_bedroom.png` | Essencial | **No jogo** (2027-01-01) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Sala de dados, de madrugada · `pixelneko_data_room_night.png`

É uma **edição** da sala que já existe, não um cenário novo. A piada da cena é a luz automática que apaga a cada dez minutos, por isso o teto fica escuro.

```text
Edit the attached data team office to late night and keep the camera, furniture, monitors, whiteboard, plants and every object identical. Change only the light: the tall windows show a dark city with a few lit windows, all ceiling lights and the track lights are off, the monitors cast a soft cyan glow on the desks and chairs, one small desk lamp on the nearest desk gives a warm pool of light, long blue shadows across the wooden floor. Whiteboard notes stay as plain coloured shapes. Cosy after-hours silence, not scary. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. O chão do primeiro plano não pode virar preto puro.

### Padaria da esquina, chuva às 6h10 · `corner_bakery_rain.png`

A padaria pronta é de sol. A cena pede chuva fina. Sem esta imagem, o jogo usa a de sol. O nome é proposta nova: ainda não está no código.

```text
Edit the attached bakery to a drizzly early morning and keep the camera, counter, stools, oven, shelves and every object identical. Change only light and weather: fine rain on the window panes, a grey wet street outside, the inside lit by warm yellow lamps, the glass slightly steamy at the edges, two buttered bread rolls toasting on the griddle with a little steam. Sleepy and comforting. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch02_cg1.png` | A luz apaga a cada dez minutos | 2.8, cena 3 | `tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Bom ter | **No jogo** (2027-01-01) |
| `ch02_cg2.png` | A tampa da pizza | 2.9, cena 3 | `tools/masters/yara_master.jpg`<br>`tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Essencial | **No jogo** (2027-01-01) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### A luz apaga a cada dez minutos · `ch02_cg1.png`

Ela dormiu sentada, e ele acena para o sensor da luz sem acordá-la. É o primeiro cuidado dele com a Lia.

```text
Data team office after 3 a.m., wide shot from behind the desks. Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) sleeps sitting up in an office chair, cheek against her fist, mouth slightly open. Beside her, the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) waves one arm very slowly at the dark ceiling to keep the motion-sensor light alive without waking her. An open pizza box with two slices, its blank lid leaning on the monitor. Cyan screen light on one side, a single warm ceiling lamp above, the rest in deep blue. Tender and funny. The room is the same office as the attached background, at night. Her shoulder is slightly hunched from the cold. Only two people in the picture.
```

**Conferir:** tampa da pizza em branco (o jogo escreve os números), rosto dele invisível, só duas pessoas.

### A tampa da pizza · `ch02_cg2.png`

A Yara diz "Boa, Lia." São duas palavras, e a imagem segura o silêncio que elas causam.

```text
Data team office on a Friday at 5 p.m., golden low sunlight through the windows, medium shot. Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) holds a greasy cardboard pizza lid against her chest like a shield, frozen, eyes huge, a blush starting. Across the desk Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) has just turned away from her red-lit monitor to look straight at her, face still serious but eyes softened. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) sits between them at the edge of the frame. Dust floats in the light, everything stops for one second. The room is the same office as the attached background. The lid is seen from its inside: grease stains and a sauce thumbprint, no writing. Exactly three people.
```

**Conferir:** fone no **pescoço** da Yara, mecha ciano e rosa da Lia, tampa sem letras, três pessoas.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pizza_lid.png` | Tampa da pizza | 2.8 e 2.9 | nenhuma | Essencial | **No jogo** (2027-01-01) |
| `tape_arc.png` | Arco de fita isolante no chão | 2.3, na copa | `game/images/backgrounds/pixelneko_break_room.png` | Bom ter | **No jogo** (2027-01-01) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Tampa da pizza · `pizza_lid.png`

É a pista do capítulo. O jogo escreve `118 → 458` por cima, então o meio precisa ficar limpo.

```text
The inside of a square cardboard pizza box lid, straight front view, slightly bent along one fold, a few translucent grease stains near the edges and one tomato sauce thumbprint at the lower right corner, a large clean empty area in the middle that takes at least half of the lid. Plain brown cardboard, no print.
```

**Conferir:** centro vazio, sem marca de pizzaria.

### Arco de fita isolante no chão · `tape_arc.png`

A Lia colou e a Yara mediu: é o limite dele até a cafeteira. O objeto vai por cima do chão da copa.

```text
A wide semicircle of black electrical tape stuck on a floor, seen in the same low perspective as the wooden floor of the attached kitchen, made of uneven overlapping pieces, one corner peeling up, a tiny blank paper label beside it. Only the tape and the label, no floor.
```

**Conferir:** perspectiva deitada, combinando com o chão da copa.

## Edições da revisão (2027-01-01, Codex CLI)

Cada edição partiu do arquivo do jogo como referência e pediu para manter traço, luz e enquadramento.

| Arquivo | Pedido |
| :-- | :-- |
| `ch02_cg1.png` e `ch02_cg1_wave.png` | Caixa parda igual a `pizza_lid.png`, tampa limpa de pé entre os dois monitores. Uma versão com os braços no teclado e outra com um braço erguido |
| `player_bedroom_night.png` | Relógio marcando meia-noite |
| `corner_bakery_rain.png` | Chuva fina nas janelas, manhã cinza |
| `pixelneko_break_room_day.png` | A mesma copa, com luz da manhã |
| `projector.png` | Projetor de mesa antigo, lente acesa, sem marca |
| `world_map_floor.png` | Mapa-múndi de papel dobrado, visto de cima, com grãos de café em 5 lugares |
| `ch02_p59`, `p62`, `p63` | A ficha mãe sem o bolso de anotações |
| `ch02_p61` | Calendário vazio |
| `ch02_p4`, `p5`, `p8`, `p51`, `p52`, `p57` | Detalhes que contradiziam a explicação do quadro |

O `118 → 458` não está nas imagens: o jogo escreve por cima (`DJ_LID_NOTE`, em `game/images/placeholders.rpy`).

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch02.md`, seção "Assets e prompts".
