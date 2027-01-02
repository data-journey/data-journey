# Prompts do Capítulo 3: Guia Mangá, cenários, ilustrações e objetos

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 3 a Íris entra na equipe. Ele aprende SQL, segue os presentes falsos e barra um amigo por engano. O tom começa em comédia de detetive e fica sério no 3.6.

**Total:** 15 folhas do Guia Mangá (60 quadros) · 6 arquivos de cenário · 2 arquivos de ilustração · 4 arquivos de objeto.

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

- A Íris já tem as 6 expressões no jogo. **Não** refazer.
- O arquivo e a calçada são usados até o fim do jogo: vale gastar mais tentativas neles.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | SELECT | 3.1 | `ch03_p1_select_limit.png` a `ch03_p4_select_limit.png` | **No jogo** (2027-01-02) |
| 2 | WHERE | 3.1 | `ch03_p5_where.png` a `ch03_p8_where.png` | **No jogo** (2027-01-02) |
| 3 | LIKE | 3.2 | `ch03_p9_in_like.png` a `ch03_p12_in_like.png` | **No jogo** (2027-01-02) |
| 4 | ORDER BY | 3.2 | `ch03_p13_order_by.png` a `ch03_p16_order_by.png` | **No jogo** (2027-01-02) |
| 5 | NULL | 3.3 | `ch03_p17_null.png` a `ch03_p20_null.png` | **No jogo** (2027-01-02) |
| 6 | COUNT e o vazio | 3.3 | `ch03_p21_aggregate.png` a `ch03_p24_aggregate.png` | **No jogo** (2027-01-02) |
| 7 | GROUP BY | 3.4 | `ch03_p25_group_by.png` a `ch03_p28_group_by.png` | **No jogo** (2027-01-02) |
| 8 | HAVING | 3.4 | `ch03_p29_having.png` a `ch03_p32_having.png` | **No jogo** (2027-01-02) |
| 9 | INNER JOIN | 3.5 | `ch03_p33_inner_join.png` a `ch03_p36_inner_join.png` | **No jogo** (2027-01-02) |
| 10 | LEFT JOIN | 3.5 | `ch03_p37_left_join.png` a `ch03_p40_left_join.png` | **No jogo** (2027-01-02) |
| 11 | JOIN que multiplica linhas | 3.6 | `ch03_p41_join_fanout.png` a `ch03_p44_join_fanout.png` | **No jogo** (2027-01-02) |
| 12 | CASE | 3.6 | `ch03_p45_case.png` a `ch03_p48_case.png` | **No jogo** (2027-01-02) |
| 13 | Datas em SQL | 3.7 | `ch03_p49_sql_dates.png` a `ch03_p52_sql_dates.png` | **No jogo** (2027-01-02) |
| 14 | Subconsulta | 3.7 | `ch03_p53_subquery.png` a `ch03_p56_subquery.png` | **No jogo** (2027-01-02) |
| 15 | Chave única | 3.8 | `ch03_p57_create_key.png` a `ch03_p60_create_key.png` | **No jogo** (2027-01-02) |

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

### SELECT (3.1)

Arquivos, na ordem: `ch03_p1_select_limit.png`, `ch03_p2_select_limit.png`, `ch03_p3_select_limit.png`, `ch03_p4_select_limit.png`

**Tem de ficar claro sem legenda:** escolher colunas deixa as fichas mais estreitas, não em menor número.

```text
Four-frame wordless sheet, 2x2. Frame 1: the kitten asks for everything, and a crane strains to lift a stack of absurdly wide cards, each with a long row of pictograms, while a computer fan spins like a plane taking off. Frame 2: a librarian cat in a mustard cardigan calmly unplugs the monitor and hands the kitten a small frame with three windows. Frame 3: the kitten lays the frame over the wide cards, and only three columns glow through it. Frame 4: the stack arrives on a tea tray, just as tall as before but slim, every card with only three pictograms, and the fan is asleep.
```

### WHERE (3.1)

Arquivos, na ordem: `ch03_p5_where.png`, `ch03_p6_where.png`, `ch03_p7_where.png`, `ch03_p8_where.png`

**Tem de ficar claro sem legenda:** a peneira deixa passar só um tipo de coisa.

```text
Four-frame wordless sheet, 2x2. Frame 1: a wide river carries every kind of token: swords, tickets, gifts, stars. Frame 2: the kitten lowers a sieve whose only opening is shaped like a gift box. Frame 3: only gift boxes collect in the basket and the rest flows on, untouched. Frame 4: the kitten holds up the basket with only gift boxes, and behind it the river is still complete.
```

### LIKE (3.2)

Arquivos, na ordem: `ch03_p9_in_like.png`, `ch03_p10_in_like.png`, `ch03_p11_in_like.png`, `ch03_p12_in_like.png`

**Tem de ficar claro sem legenda:** basta dizer como o nome começa; o resto pode ser qualquer coisa.

```text
Four-frame wordless sheet, 2x2. Frame 1: at a counter made of two moving boxes the kitten shows a vague scribble, and a librarian cat stamps it with a red cloud. Frame 2: the kitten comes back with a badge-shaped stencil: a moon at its left end and a long empty opening after it. Frame 3: three name badges that start with a moon and end in different shapes click into the stencil, while a badge with the moon at its right end does not fit and gets a cross. Frame 4: the librarian cat stamps a green check mark and hands over the three badges that start with a moon.
```

### ORDER BY (3.2)

Arquivos, na ordem: `ch03_p13_order_by.png`, `ch03_p14_order_by.png`, `ch03_p15_order_by.png`, `ch03_p16_order_by.png`

**Tem de ficar claro sem legenda:** em ordem, aparece um padrão que a bagunça escondia.

```text
Four-frame wordless sheet, 2x2. Frame 1: gift boxes with small clocks lie scattered on the floor. Frame 2: the kitten lines them up by their clocks. Frame 3: they form a tidy row from the earliest to the latest. Frame 4: the kitten steps back and notices, with a question mark, a pattern that the mess was hiding.
```

### NULL (3.3)

Arquivos, na ordem: `ch03_p17_null.png`, `ch03_p18_null.png`, `ch03_p19_null.png`, `ch03_p20_null.png`

**Tem de ficar claro sem legenda:** vazio desconhecido não se compara com nada; é preciso procurar o lacre.

```text
Four-frame wordless sheet, 2x2. Frame 1: three identical cardboard boxes sit on a storage shelf. Frame 2: the first is open with a few dragon keychains, the second is open and completely empty. Frame 3: the third is sealed with no label, and the kitten puts it on a balance scale against the empty box, but the scale freezes and shows only a question mark. Frame 4: the kitten stops weighing, finds the unbroken seal with a magnifier and puts the sealed box on a shelf of its own, while a librarian cat nods.
```

### COUNT e o vazio (3.3)

Arquivos, na ordem: `ch03_p21_aggregate.png`, `ch03_p22_aggregate.png`, `ch03_p23_aggregate.png`, `ch03_p24_aggregate.png`

**Tem de ficar claro sem legenda:** contar todas as pastas e contar só as preenchidas dá números diferentes, e a diferença são as pastas em branco.

```text
Four-frame wordless sheet, 2x2. Frame 1: a row of folders, some with a star on the cover and some with a blank cover. Frame 2: the kitten walks along the row and sets one blue bead under every folder, starred or blank. Frame 3: it walks along the same row again and sets a gold bead only under the folders with a star, skipping the blank ones. Frame 4: the kitten pushes the two bead rows together, one above the other, the gold row is shorter, and the kitten holds up the blank folders beside the gap, one for each missing bead.
```

### GROUP BY (3.4)

Arquivos, na ordem: `ch03_p25_group_by.png`, `ch03_p26_group_by.png`, `ch03_p27_group_by.png`, `ch03_p28_group_by.png`

**Tem de ficar claro sem legenda:** cada montinho vira uma única ficha-resumo, uma por conta.

```text
Four-frame wordless sheet, 2x2. Frame 1: the kitten is hopelessly tangled in string that links hundreds of gift cards. Frame 2: it unties itself and makes little piles, one for each cat portrait on the gift cards. Frame 3: the kitten sits on a pile and squashes it into one single summary card with that portrait and a string of beads. Frame 4: the carpet is clean, with one short row of summary cards, a different portrait on each and various amounts of beads, and the loose string is rolled into a ball.
```

### HAVING (3.4)

Arquivos, na ordem: `ch03_p29_having.png`, `ch03_p30_having.png`, `ch03_p31_having.png`, `ch03_p32_having.png`

**Tem de ficar claro sem legenda:** a barra de altura vem depois dos montinhos prontos.

```text
Four-frame wordless sheet, 2x2. Frame 1: summary piles of different heights wait in line on a carpet. Frame 2: the kitten sets up a height bar, placed after the piles are already made. Frame 3: only piles taller than the bar go through. Frame 4: the piles that passed stand alone, and the small ones wait outside, whole and unharmed.
```

### INNER JOIN (3.5)

Arquivos, na ordem: `ch03_p33_inner_join.png`, `ch03_p34_inner_join.png`, `ch03_p35_inner_join.png`, `ch03_p36_inner_join.png`

**Tem de ficar claro sem legenda:** só fica quem tem par dos dois lados.

```text
Four-frame wordless sheet, 2x2. Frame 1: one stack has cards with key shapes, another has cards with portrait icons. Frame 2: the kitten finds two cards whose jigsaw notches match. Frame 3: matching pairs zip together, and cards without a partner stay outside on both sides. Frame 4: each joined card now shows both the key shape and the portrait icon, side by side.
```

### LEFT JOIN (3.5)

Arquivos, na ordem: `ch03_p37_left_join.png`, `ch03_p38_left_join.png`, `ch03_p39_left_join.png`, `ch03_p40_left_join.png`

**Tem de ficar claro sem legenda:** todo convidado fica, mesmo com o prato vazio.

```text
Four-frame wordless sheet, 2x2. Frame 1: guests sit along the left side of a long table, every one of them invited. Frame 2: a waiter kitten brings each guest the dish that matches their tag. Frame 3: guests without a dish get an empty plate drawn in dotted lines and keep their seat. Frame 4: the kitten gathers only the guests with dotted plates at a small table of their own, and nobody was lost on the way.
```

### JOIN que multiplica linhas (3.6)

Arquivos, na ordem: `ch03_p41_join_fanout.png`, `ch03_p42_join_fanout.png`, `ch03_p43_join_fanout.png`, `ch03_p44_join_fanout.png`

**Tem de ficar claro sem legenda:** cada presente se copia para cada bilhete; com os bilhetes resumidos em uma ficha por jogador, entra e sai a mesma quantidade.

```text
Four-frame wordless sheet, 2x2. Frame 1: a few gift cards and a long roll of game tickets belong to the same friendly player cat with a pudding badge. Frame 2: the kitten zips the two sides together, every gift card copies itself once for every ticket, and cards burst everywhere. Frame 3: a gate before the zip holds a few beads, a gate after it overflows with beads and rings an alarm, and the pudding cat is buried under the cards. Frame 4: the kitten first presses the whole roll of tickets into one single card, then zips, and both gates hold the same few beads while the pudding cat walks free.
```

### CASE (3.6)

Arquivos, na ordem: `ch03_p45_case.png`, `ch03_p46_case.png`, `ch03_p47_case.png`, `ch03_p48_case.png`

**Tem de ficar claro sem legenda:** três caminhos, e um deles é "olhar com calma".

```text
Four-frame wordless sheet, 2x2. Frame 1: a railway lever has only two positions, a green light and a red lock, and the kitten hesitates. Frame 2: it replaces the lever with a three-way switch. Frame 3: cards roll into three lanes: open gate, desk with a magnifier, padlock. Frame 4: at the desk, a card with a question mark is looked at calmly under a lamp.
```

### Datas em SQL (3.7)

Arquivos, na ordem: `ch03_p49_sql_dates.png`, `ch03_p50_sql_dates.png`, `ch03_p51_sql_dates.png`, `ch03_p52_sql_dates.png`

**Tem de ficar claro sem legenda:** mede-se o tempo entre fechar e abrir, e vê-se se o sino caiu dentro dessa medida.

```text
Four-frame wordless sheet, 2x2. Frame 1: a door closes on the kitten's nose under one clock and opens again under a second clock farther along the wall, both clocks with hands only. Frame 2: the kitten stretches a pink measuring tape from the first clock to the second. Frame 3: an event bell hangs on the wall between the two clocks, inside the stretch of the tape, and glows pink. Frame 4: three doors, one above the other, each have their own pink stretch, long, medium and short, and the bell glows only on the rows where it falls inside the stretch.
```

### Subconsulta (3.7)

Arquivos, na ordem: `ch03_p53_subquery.png`, `ch03_p54_subquery.png`, `ch03_p55_subquery.png`, `ch03_p56_subquery.png`

**Tem de ficar claro sem legenda:** uma conta menor é feita primeiro, e o resultado dela vira a régua da conta maior.

```text
Four-frame wordless sheet, 2x2. Frame 1: player cats stand in a line, each holding a glass jar with a different amount of sand, and the kitten scratches its head. Frame 2: inside the kitten's thought bubble, a smaller kitten moves sand from the fuller jars to the emptier ones until all are level. Frame 3: the smaller kitten reaches out of the bubble and hands the big kitten a ruler cut at exactly that level. Frame 4: the kitten holds the ruler against the original jars, and every cat with sand above it takes one step forward, while the others stay.
```

### Chave única (3.8)

Arquivos, na ordem: `ch03_p57_create_key.png`, `ch03_p58_create_key.png`, `ch03_p59_create_key.png`, `ch03_p60_create_key.png`

**Tem de ficar claro sem legenda:** uma repetida faz o armário recusar **a bandeja inteira**, não só a ficha repetida.

```text
Four-frame wordless sheet, 2x2. Frame 1: an open basket swallows the same card again and again. Frame 2: the kitten builds a cabinet where each key shape has exactly one slot. Frame 3: a tray with several cards arrives, one of them a copy of a card already stored, and the cabinet closes its shutter and pushes back the whole tray. Frame 4: without the copy, the same tray is accepted at once, and every card has its own slot.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pixelneko_archive.png` | Arquivo da Íris | 3.2, depois 4.4, 5.2 e 6.4 | `game/images/backgrounds/pixelneko_data_room.png` | Essencial | **Gerado** |
| `pixelneko_archive_night.png` | Arquivo da Íris, à noite | 7.4 e final C | a versão de dia, depois de aprovada | Essencial | **Gerado** |
| `pixelneko_gift_storage.png` | Depósito de brindes | 3.3 | `game/images/backgrounds/pixelneko_data_room.png` | Bom ter | **Gerado** |
| `street_bus_stop.png` | Calçada e ponto de ônibus, fim de tarde | 3.6, 6.2 e semana final | `game/images/backgrounds/corner_bakery.png`<br>`game/images/backgrounds/pixelneko_lobby.png` | Essencial | **Gerado** |
| `street_bus_stop_rain.png` | Calçada, chuva à noite | Bond da Maya, Rank 3, e final D | a versão de fim de tarde, depois de aprovada | Essencial | **Gerado** |
| `pixelneko_lobby_blank.png` | Lobby de dia, telão apagado | 3.8, 4.1, 6.3, 7.5 e último quadro | `game/images/backgrounds/pixelneko_lobby.png`<br>`game/images/backgrounds/pixelneko_lobby_blank_night.png` | Essencial | **Gerado** |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Arquivo da Íris · `pixelneko_archive.png`

É a sala da Íris no 3º andar: ela atende por senha num guichê de papelão. Depois, a parede lisa recebe uma projeção (6.4) e a mesa recebe as cenas dela.

```text
Windowless archive room on the third floor of a small game studio, eye level, oblique two-point perspective, same building and same art style as the attached room (cream walls, wooden trim). Tall shelves with perfectly aligned cardboard boxes and blank labels. In the middle, a service counter improvised from two large cardboard boxes, with a small desk bell, a rubber stamp and a roll of blank waiting tickets, all lined up. Six moving boxes stacked neatly apart from the rest, each with a blank label. A plain wooden table with one chair, a small bin with a lid, a filing cabinet with tidy closed drawers, a quiet printer in the corner, a freight elevator door at the back. One stretch of wall is empty and smooth. Warm lamp light, clean, strict and secretly affectionate. Free floor on the left and right for standing characters. No people.
```

**Conferir:** **seis** caixas de mudança; nenhuma sétima caixa à vista (é segredo do Cap. 5); etiquetas em branco.

### Arquivo da Íris, à noite · `pixelneko_archive_night.png`

```text
Edit the attached archive room to late night and keep the camera and every object identical. Change only the light: the ceiling lamps are off, one green-shaded desk lamp on the wooden table is the only light, the shelves fade into navy shadow, one low drawer of the filing cabinet is slightly open, the printer rests with one tiny cyan light. Intimate and still. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. Só a gaveta entreaberta e a luminária mudam.

### Depósito de brindes · `pixelneko_gift_storage.png`

A aula de `NULL` usa as três caixas: uma com chaveiros, uma aberta e vazia, uma lacrada.

```text
Cramped storage room full of game merchandise, eye level, oblique two-point perspective, same building and art style as the attached room. Metal shelves with golden dragon plush toys, loose keychains, rolled posters, a cardboard cat standee turned to the wall. On the centre shelf at chest height, clearly visible and side by side, three identical plain cardboard boxes: the first open with a few golden keychains, the second open and completely empty, the third sealed with tape. A small paper bin on the floor and a fire extinguisher by the door. Cold tube light mixed with one warm lamp near the door. Funny, crowded, dusty. A free strip of floor for standing characters. No people, blank packaging.
```

**Conferir:** três caixas iguais, nos três estados certos, nenhuma etiqueta.

### Calçada e ponto de ônibus, fim de tarde · `street_bus_stop.png`

É a porta do prédio. A mesma imagem vira chuva à noite, então a marquise e o abrigo precisam ser bem visíveis.

```text
Sidewalk in front of a small office building at sunset, wide shot at eye level, oblique two-point perspective. On the left the glass entrance of the building with a wide awning, big enough for two people to stand under. In the middle a simple bus shelter with a long bench for five. On the right the window and small cloth awning of the old corner bakery. Street trees, a clean kerb, a few office windows above, low sun making long orange shadows on warm paving. Ordinary and quiet, the relief of leaving work on time. Wide free pavement in front. No people, no moving cars, blank signs.
```

**Conferir:** marquise à esquerda, abrigo no meio, padaria à direita; ausência de pessoas, placas em branco e chão livre dos dois lados, para as personagens.

### Calçada, chuva à noite · `street_bus_stop_rain.png`

```text
Edit the attached sidewalk to 11 p.m. with the first drops of rain and keep the camera and every object identical. Change only light and weather: low clouds, thin rain, wet paving reflecting warm shop light and the cyan glow of the building entrance, water dripping from both awnings, two soft headlights glowing at the far corner. Calm, a little magical. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda.

### Lobby de dia, telão apagado · `pixelneko_lobby_blank.png`

O jogo desenha a linha do telão por cima, porque ela muda a cada capítulo. A versão de noite já existe.

```text
Edit the attached daytime studio lobby and keep the room, camera, light and every object identical. Change only one thing: the wall monitor on the right becomes an empty dark navy screen with a soft reflection and nothing drawn on it, exactly like the monitor in the attached night version. The laptop on the reception desk keeps a plain lid with no emblem. No people.
```

**Conferir:** telão liso, na mesma posição da versão de noite.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch03_cg1.png` | O chão de barbante | 3.4, cena 3 | `tools/masters/yara_master.jpg`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_meeting_room.png` | Bom ter | **Gerado** |
| `ch03_cg2.png` | Quem assina, conserta | 3.6, cenas 3 e 4 | `tools/masters/yara_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Essencial | **Gerado** |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### O chão de barbante · `ch03_cg1.png`

O `GROUP BY` aparece no desenho antes do código: o barbante solto vira poucos nós. É a primeira cena de time com a Íris.

```text
Meeting room seen from the ceiling, straight top view. The whole carpet is covered with small blank photo cards joined by red string, and the messy lines slowly gather into a few dense knots. Four people sit or kneel around it in their socks: Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) tangled in string up to the elbow, Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) placing a card with two fingers, Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) fixing one crooked pile when she thinks nobody sees, and the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) holding the end of a string. All four look at the same knot. Late afternoon light from one side, sudden silence. The soft cream carpet is the one of the attached meeting room; the big table has been pushed out of the picture. One of the intern's socks has a small hole. Exactly four people. The photo cards show only plain grey head shapes.
```

**Conferir:** quatro pessoas, todas de meia; Yara de fone no pescoço; fotos sem letras.

### Quem assina, conserta · `ch03_cg2.png`

É o erro central dele, e a imagem diz que ele não ficou sozinho. Sem humor e sem romance.

```text
Data team office, grey daylight fading to evening, medium shot from the side. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) sits very straight at a monitor whose pale light falls on his shoulders and tense hands on the keyboard. Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) stands right behind the chair with one hand on its back, neither comforting nor scolding, just staying. Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) sits beside him holding a ruler under one line on the screen. In the background Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) has closed the lid of her own laptop. Nobody speaks. Cool desaturated palette, one small warm lamp. The room is the same office as the attached background. The screen shows only plain bars, one row a little brighter. Two books lie under the monitor as a stand. Yara's hand is on the chair, never on him. Exactly four people.
```

**Conferir:** a mão da Yara fica **na cadeira**, não no ombro dele; tela sem letras; clima sóbrio.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `badge_plain.png`<br>`badge_label.png`<br>`badge_junior.png` | Crachá provisório (3 estados) | 3.2 até o último quadro | `game/images/characters/visitor_back.png` | Essencial | **Gerado** |
| `labelled_mug.png` | Caneca etiquetada | 3.2, final C e último quadro | nenhuma | Bom ter | **Gerado** |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Crachá provisório (3 estados) · `badge_plain.png`, `badge_label.png`, `badge_junior.png`

Uma folha com 3, para cortar. O jogo escreve "provisório" e "Júnior" por cima.

```text
Three versions of the same plastic visitor badge on a cyan cord, side by side in one row, front view, same size, evenly spaced with wide gaps: 1 clean, with a small pixel cat drawing at the top and an empty white field below; 2 the same badge with one blank paper label stuck on the field, perfectly straight; 3 the same badge months later, the label worn and lifted at the corners, with an empty strip under it for handwriting.
```

**Conferir:** os três do mesmo tamanho; campos em branco; ordem limpo, etiquetado, gasto.

### Caneca etiquetada · `labelled_mug.png`

```text
A plain cream coffee mug with one small blank rectangular label stuck exactly level on its side, standing on a round cork coaster, a little steam rising. Three-quarter view from slightly above. The label is bigger than expected, a bit too serious for a mug.
```

**Conferir:** etiqueta reta e vazia.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch03.md`, seção "Assets e prompts".
