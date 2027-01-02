# Prompts do Capítulo 5: Guia Mangá, cenários, ilustrações e objeto

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 5 eles descobrem que a porta aberta aos bots é um código da Lia. O tom é de cuidado: silêncio, chuva e uma copa apagada.

**Total:** 9 folhas do Guia Mangá (36 quadros) · 3 arquivos de cenário · 2 arquivos de ilustração · 1 arquivo de objeto.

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

- A "Dona Nanci" não tem rosto: nas folhas do Guia, quem usa o xale é o gatinho.
- Nomes trocados: o quarto à noite é `player_bedroom_night.png` (o roteiro dizia `protagonist_room_night.png`), para combinar com o quarto de dia que já está no jogo.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | GET e status | 5.1 | `ch05_p1_get_status.png` a `ch05_p4_get_status.png` | **No jogo** (2027-01-02) |
| 2 | Parâmetros | 5.1 | `ch05_p5_params.png` a `ch05_p8_params.png` | **No jogo** (2027-01-02) |
| 3 | JSON aninhado | 5.2 | `ch05_p9_nested_json.png` a `ch05_p12_nested_json.png` | **No jogo** (2027-01-02) |
| 4 | Token e 401 | 5.2 | `ch05_p13_token.png` a `ch05_p16_token.png` | **No jogo** (2027-01-02) |
| 5 | 4xx x 5xx | 5.3 | `ch05_p17_error_families.png` a `ch05_p20_error_families.png` | **No jogo** (2027-01-02) |
| 6 | while | 5.3 | `ch05_p21_while.png` a `ch05_p24_while.png` | **No jogo** (2027-01-02) |
| 7 | Paginação | 5.4 | `ch05_p25_pagination.png` a `ch05_p28_pagination.png` | **No jogo** (2027-01-02) |
| 8 | 429 com espera | 5.4 | `ch05_p29_rate_limit.png` a `ch05_p32_rate_limit.png` | **No jogo** (2027-01-02) |
| 9 | Código único do pedido | 5.5 | `ch05_p33_post_key.png` a `ch05_p36_post_key.png` | **No jogo** (2027-01-02) |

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

### GET e status (5.1)

Arquivos, na ordem: `ch05_p1_get_status.png`, `ch05_p2_get_status.png`, `ch05_p3_get_status.png`, `ch05_p4_get_status.png`

**Tem de ficar claro sem legenda:** toda pergunta recebe resposta, mas nem toda resposta é boa.

```text
Four-frame wordless sheet, 2x2. Frame 1: a grey visitor kitten knocks at an apartment building instead of walking in. Frame 2: the calico kitten dressed as a doorkeeper in a flowered shawl sits at the front desk in a folding beach chair and always answers. Frame 3: three answers as pictograms: open stairs, an empty apartment with a cobweb, a broken elevator. Frame 4: the grey kitten sorts the answers into three separate trays instead of celebrating every one.
```

### Parâmetros (5.1)

Arquivos, na ordem: `ch05_p5_params.png`, `ch05_p6_params.png`, `ch05_p7_params.png`, `ch05_p8_params.png`

**Tem de ficar claro sem legenda:** pedir com detalhes traz só o necessário.

```text
Four-frame wordless sheet, 2x2. Frame 1: a grey visitor kitten shrugs with open paws, and the calico kitten dressed as a doorkeeper in a flowered shawl unloads the contents of the whole building on the pavement. Frame 2: the grey kitten holds up a card with two pictograms: a gift box and a moon. Frame 3: only gift boxes with a moon sticker are brought down. Frame 4: a short, light delivery reaches the grey kitten, and the rest of the building stays untouched.
```

### JSON aninhado (5.2)

Arquivos, na ordem: `ch05_p9_nested_json.png`, `ch05_p10_nested_json.png`, `ch05_p11_nested_json.png`, `ch05_p12_nested_json.png`

**Tem de ficar claro sem legenda:** com pressa a torre cai; abrindo uma tampa por vez, chega-se ao fundo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a large cardboard box holds a smaller box, which holds an even smaller one, and the kitten grabs a middle one in a hurry so the whole tower falls. Frame 2: the kitten starts again and opens only the outer lid, setting it aside. Frame 3: it opens the next lid, then the next, with the lids laid out in order on the floor. Frame 4: in the smallest box lies a single card, and the kitten lifts it with both paws.
```

### Token e 401 (5.2)

Arquivos, na ordem: `ch05_p13_token.png`, `ch05_p14_token.png`, `ch05_p15_token.png`, `ch05_p16_token.png`

**Tem de ficar claro sem legenda:** sem a chave presa na carta, a portaria não sabe quem você é; a chave vai junto de cada pedido e tem prazo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a grey visitor kitten wants to see the sender card on a parcel, and the calico kitten dressed as a doorkeeper in a flowered shawl covers it with one paw. Frame 2: the grey kitten hands her a letter with an empty key-shaped slot, and she tilts her head with a question mark. Frame 3: the grey kitten clips a glowing key with a small hourglass into the slot of the letter, and the doorkeeper smiles in recognition and uncovers the card. Frame 4: on the next letter the hourglass has run out and the key is grey, so the grey kitten holds out a paw for a fresh glowing one.
```

### 4xx x 5xx (5.3)

Arquivos, na ordem: `ch05_p17_error_families.png`, `ch05_p18_error_families.png`, `ch05_p19_error_families.png`, `ch05_p20_error_families.png`

**Tem de ficar claro sem legenda:** se o erro está na carta, corrige-se a carta; se está no prédio, espera-se e manda-se a mesma carta.

```text
Four-frame wordless sheet, 2x2. Frame 1: a grey visitor kitten holds a pink letter marked with a moon in front of a door marked with a star, and the door stays shut. Frame 2: the grey kitten sits at a desk and corrects the moon on the pink letter to a star. Frame 3: at another door the grey kitten holds a blue letter that matches the door, but the whole building has a blackout and the doorkeeper cat is asleep. Frame 4: the grey kitten has sat and waited without touching the blue letter, the lights are back, and the doorkeeper cat accepts the very same letter.
```

### while (5.3)

Arquivos, na ordem: `ch05_p21_while.png`, `ch05_p22_while.png`, `ch05_p23_while.png`, `ch05_p24_while.png`

**Tem de ficar claro sem legenda:** insistir sem limite fecha a porta; com contador, para sozinho.

```text
Four-frame wordless sheet, 2x2. Frame 1: a wind-up toy kitten knocks at a door without stopping while its owner goes for a glass of water. Frame 2: the door is now locked with chains and an angry neighbour bangs on the wall. Frame 3: the owner adds a counter wheel and a stop pin to the toy. Frame 4: the toy knocks a few times, the pin clicks and it sits down politely.
```

### Paginação (5.4)

Arquivos, na ordem: `ch05_p25_pagination.png`, `ch05_p26_pagination.png`, `ch05_p27_pagination.png`, `ch05_p28_pagination.png`

**Tem de ficar claro sem legenda:** uma página não é o livro; segue-se a fita até a última, juntando tudo na mesma cesta.

```text
Four-frame wordless sheet, 2x2. Frame 1: the kitten proudly closes a thick book after a single page, with just a few picture cards in its basket. Frame 2: a small red ribbon sticks out of the page corner and points to the next page, and the kitten notices it. Frame 3: the kitten follows ribbon after ribbon and drops the cards from every page into the same basket. Frame 4: the last page has no ribbon, so the kitten stops and hugs the basket, now full to the brim.
```

### 429 com espera (5.4)

Arquivos, na ordem: `ch05_p29_rate_limit.png`, `ch05_p30_rate_limit.png`, `ch05_p31_rate_limit.png`, `ch05_p32_rate_limit.png`

**Tem de ficar claro sem legenda:** pediram para esperar; quem espera de verdade é atendido.

```text
Four-frame wordless sheet, 2x2. Frame 1: a grey visitor kitten presses the doorbell again and again in a blur. Frame 2: the calico kitten dressed as a doorkeeper in a flowered shawl raises one paw and turns over an hourglass. Frame 3: the grey kitten sits on the step and really waits, back straight, proud of its manners. Frame 4: the sand ends and the door opens for the next request.
```

### Código único do pedido (5.5)

Arquivos, na ordem: `ch05_p33_post_key.png`, `ch05_p34_post_key.png`, `ch05_p35_post_key.png`, `ch05_p36_post_key.png`

**Tem de ficar claro sem legenda:** o mesmo pedido gera sempre o mesmo bilhete, e bilhete repetido não ganha outro presente.

```text
Four-frame wordless sheet, 2x2. Frame 1: the same grey visitor kitten receives a gift again and again from a counter that never checks anything, its pile of gifts already taller than itself. Frame 2: a ticket is made of two halves, a grey cat head and a gift box, and when the grey kitten asks again the second ticket comes out identical. Frame 3: the calico kitten dressed as a doorkeeper in a flowered shawl holds the second ticket over the first one, already hanging on her board, and the shapes match exactly. Frame 4: the grey kitten gets the same receipt with a check mark and no second gift, while an orange kitten behind it, with an orange cat-head ticket, gets its first gift.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `player_bedroom_night.png` | Quarto do protagonista, 2h50 da madrugada | 5.3 e 6.2 | `game/images/backgrounds/player_bedroom.png` | Essencial | **Gerado** (2027-01-02) |
| `pixelneko_break_room_dim.png` | Copa apagada | 5.5 e 7.4 | `game/images/backgrounds/pixelneko_break_room.png` | Essencial | **Gerado** (2027-01-02) |
| `station_photo_booth.png` | Cabine de fotos da estação | Bond da Maya, Rank 2 | nenhuma | Bom ter | **Gerado** (2027-01-02) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Quarto do protagonista, 2h50 da madrugada · `player_bedroom_night.png`

O episódio 5.3 acontece inteiro aqui, com cinco janelas de chat por cima. A esquerda precisa ficar escura e calma.

```text
Edit the attached bedroom to 2:50 a.m. and keep the camera, furniture and every object identical. Changes: the window shows a dark sky and faint street light; the laptop on the desk is now open with a plain dark-cyan glowing screen that lights the wall, the chair and the dragon figure; a glass of water stands beside it in place of the paper cup; the hoodie hangs on a single clothes hanger from the shelf bracket. Everything else in deep navy shadow with soft edges. The left half of the picture is dark, simple and quiet. Whisper-quiet, a little lonely, honest. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. Notebook aberto, cabide visível, metade esquerda escura.

### Copa apagada · `pixelneko_break_room_dim.png`

A Lia está sentada no chão, encostada no armário, com a cafeteira fora da tomada. É a mesma copa do Cap. 1.

```text
Edit the attached kitchen to early evening with the lights off and keep the camera, furniture and every object identical. Changes: ceiling lights and track lights off, blue evening light from the window on the left, the vending machine panel dimmed to a faint glow, the espresso machine unplugged with its cord neatly rolled up beside it, the door at the back almost closed with a thin line of warm light at its edge and on the floor. Floor and lower cupboards in soft shadow but still readable. Very quiet, sad but gentle. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. Fio enrolado ao lado da cafeteira; armários de baixo ainda visíveis.

### Cabine de fotos da estação · `station_photo_booth.png`

```text
Inside a narrow station photo booth, camera at the height of the lens looking at the small round stool and the half-closed curtain, slightly oblique view. Pale plain backdrop, a small blank preview screen on one side, a coin slot, a slit with a little tray where photos drop, bright flash light from one side and warm station light leaking in behind the curtain. Tight, awkward, funny: two people would barely fit. Free space in the middle for two characters. No people.
```

**Conferir:** telinha em branco; nada de instruções escritas.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch05_cg1.png` | Trinta segundos | 5.4, cena 3 | `tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Essencial | **Gerado** (2027-01-02) |
| `ch05_cg2.png` | O chão da copa | 5.5, cenas 1 e 2 | `tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_break_room.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### Trinta segundos · `ch05_cg1.png`

É a virada do capítulo e não tem fala: ela lê, por cima do ombro dele, a linha de código que ela mesma escreveu.

```text
Data team office at 4 p.m. on a rainy grey day, medium close shot over the shoulder of the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible). The monitor in front of him glows with rows of plain bars, one of them pink, and his hand hovers over the keyboard without finding the key. Only once in the picture, as a reflection in the dark edge of the screen (his own reflection is not visible), Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) with a full steaming mug in one hand and a biscuit she has just taken out of her mouth, reading over his shoulder, her smile gone. The cyan-and-pink streak is the only bright colour in the picture. Everything else is still. Fine rain on the window behind. The rest of the office is empty. Lia's lips are slightly parted, as if following the line without sound.
```

**Conferir:** a Lia aparece **uma vez só**, no reflexo; o rosto dele não aparece nem no reflexo; tela só com barras.

### O chão da copa · `ch05_cg2.png`

Serve às três escolhas da cena (silêncio, café, código). Por isso as mãos dele ficam vazias.

```text
Small office kitchen with the lights off, early evening, low camera near the floor. Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) sits on the floor against the cupboards, knees up, sleeves over her hands, looking at the floor in front of her, not crying. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) sits down at a careful distance, his back resting on the same cupboard. The espresso machine above them is unplugged. Blue window light on the wooden floor, one thin warm line under the door reaching almost to their shoes. Quiet, safe, room for one more person. The kitchen is the attached one: long light cupboards, wooden counter, tall fridge at the end. The cord of the espresso machine is rolled up beside it. His hands are empty. Exactly two people.
```

**Conferir:** ela não chora; distância respeitosa; mãos dele vazias; cafeteira com o fio enrolado.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `blank_note.png` | Post-it em branco no monitor | 5.5 e 6.5 | nenhuma | Bom ter | **Gerado** (2027-01-02) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Post-it em branco no monitor · `blank_note.png`

A Yara colou e não escreveu nada. No 6.5 ele cai.

```text
One plain yellow sticky note, completely blank, stuck slightly tilted on the lower corner of a dark monitor frame, one edge curling as if it will fall soon. Only a small piece of the monitor corner is visible, screen dark.
```

**Conferir:** papel totalmente em branco.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch05.md`, seção "Assets e prompts".
