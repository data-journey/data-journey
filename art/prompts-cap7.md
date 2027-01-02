# Prompts do Capítulo 7: Guia Mangá, cenários, ilustrações e objetos

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 7 chega o Mega Evento: dez vezes mais jogadores, trinta e oito mil contas falsas acordando à meia-noite e a decisão na mão dele.

**Total:** 12 folhas do Guia Mangá (48 quadros) · 2 arquivos de cenário · 2 arquivos de ilustração · 2 arquivos de objeto.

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

- A Yara está **sem fone** no capítulo inteiro. Use os sprites `yara_nophones_*` como referência.
- Nome trocado: o terraço no jogo chama `pixelneko_rooftop`, então a versão de noite é `pixelneko_rooftop_night.png` (o roteiro dizia `pixelneko_terrace_night.png`).
- **Falta decidir:** em 7.4 a Lia dorme num sofá da copa, e a copa pronta não tem sofá. Ou a fala muda para as banquetas, ou a copa apagada ganha um sofá. Decidir ao escrever a cena, antes de gerar.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | select (Spark) | 7.1 | `ch07_p1_spark_select.png` a `ch07_p4_spark_select.png` | **No jogo** (2027-01-02) |
| 2 | withColumn | 7.1 | `ch07_p5_with_column.png` a `ch07_p8_with_column.png` | **No jogo** (2027-01-02) |
| 3 | Preguiçoso x ação | 7.2 | `ch07_p9_lazy_action.png` a `ch07_p12_lazy_action.png` | **No jogo** (2027-01-02) |
| 4 | groupBy (Spark) | 7.2 | `ch07_p13_spark_group_by.png` a `ch07_p16_spark_group_by.png` | **No jogo** (2027-01-02) |
| 5 | Partição | 7.3 | `ch07_p17_partition.png` a `ch07_p20_partition.png` | **No jogo** (2027-01-02) |
| 6 | Skew | 7.3 | `ch07_p21_skew.png` a `ch07_p24_skew.png` | **No jogo** (2027-01-02) |
| 7 | Shuffle | 7.4 | `ch07_p25_shuffle.png` a `ch07_p28_shuffle.png` | **No jogo** (2027-01-02) |
| 8 | join (Spark) | 7.4 | `ch07_p29_spark_join.png` a `ch07_p32_spark_join.png` | **No jogo** (2027-01-02) |
| 9 | Broadcast | 7.5 | `ch07_p33_broadcast.png` a `ch07_p36_broadcast.png` | **No jogo** (2027-01-02) |
| 10 | Cache | 7.5 | `ch07_p37_cache.png` a `ch07_p40_cache.png` | **No jogo** (2027-01-02) |
| 11 | Ler o explain | 7.6 | `ch07_p41_explain.png` a `ch07_p44_explain.png` | **No jogo** (2027-01-02) |
| 12 | Escrita particionada | 7.7 | `ch07_p45_partitioned_write.png` a `ch07_p48_partitioned_write.png` | **No jogo** (2027-01-02) |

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

### select (Spark) (7.1)

Arquivos, na ordem: `ch07_p1_spark_select.png`, `ch07_p2_spark_select.png`, `ch07_p3_spark_select.png`, `ch07_p4_spark_select.png`

**Tem de ficar claro sem legenda:** várias máquinas dividem o peso, e só vai o que é preciso.

```text
Four-frame wordless sheet, 2x2. Frame 1: a kitten tries to lift a wardrobe alone and its laptop politely faints. Frame 2: six small machines share the load instead of one giant. Frame 3: from a very wide wardrobe only three drawers are taken out for the trip. Frame 4: the six machines carry the light drawers easily and a progress lamp moves on.
```

### withColumn (7.1)

Arquivos, na ordem: `ch07_p5_with_column.png`, `ch07_p6_with_column.png`, `ch07_p7_with_column.png`, `ch07_p8_with_column.png`

**Tem de ficar claro sem legenda:** uma coluna nova ao lado mostra há quanto tempo cada conta dorme.

```text
Four-frame wordless sheet, 2x2. Frame 1: a long line of sleeping accounts with nightcaps, all looking the same. Frame 2: the kitten slides a new empty column of little candles beside them. Frame 3: each candle burns down according to how long that account has slept. Frame 4: the longest-sleeping ones stand out in a quiet blue group, and the originals were not touched.
```

### Preguiçoso x ação (7.2)

Arquivos, na ordem: `ch07_p9_lazy_action.png`, `ch07_p10_lazy_action.png`, `ch07_p11_lazy_action.png`, `ch07_p12_lazy_action.png`

**Tem de ficar claro sem legenda:** anotar pedidos não cozinha nada; a campainha, sim.

```text
Four-frame wordless sheet, 2x2. Frame 1: a waiter kitten writes order after order on a pad, and the kitchen is completely still. Frame 2: the customer celebrates too early in front of an empty table. Frame 3: the customer finally rings the bell on the table. Frame 4: only now the kitchen bursts into action and cooks every order in one smart go.
```

### groupBy (Spark) (7.2)

Arquivos, na ordem: `ch07_p13_spark_group_by.png`, `ch07_p14_spark_group_by.png`, `ch07_p15_spark_group_by.png`, `ch07_p16_spark_group_by.png`

**Tem de ficar claro sem legenda:** cada máquina junta o seu, e depois tudo se encontra.

```text
Four-frame wordless sheet, 2x2. Frame 1: kittens arrive through several gates at different hours. Frame 2: each machine makes small piles by gate and hour. Frame 3: equal piles from all machines are brought together. Frame 4: the joined piles become a row of bars on the wall, one bar for each gate and hour.
```

### Partição (7.3)

Arquivos, na ordem: `ch07_p17_partition.png`, `ch07_p18_partition.png`, `ch07_p19_partition.png`, `ch07_p20_partition.png`

**Tem de ficar claro sem legenda:** dividir por algo quase sempre igual sobrecarrega uma máquina; dividir por algo variado equilibra todas.

```text
Four-frame wordless sheet, 2x2. Frame 1: crates are split among six machines by the colour of their flag. Frame 2: almost all go to one machine because most crates have no flag, while five machines nap. Frame 3: the kitten compares two sample rows of stickers, one where nearly every sticker looks the same and one where nearly every sticker is different, and leans toward the varied row. Frame 4: all six machines carry equal, comfortable stacks.
```

### Skew (7.3)

Arquivos, na ordem: `ch07_p21_skew.png`, `ch07_p22_skew.png`, `ch07_p23_skew.png`, `ch07_p24_skew.png`

**Tem de ficar claro sem legenda:** o bloco gigante se parte pela etiqueta (etiqueta igual, cor igual), cada máquina conta cada etiqueta uma vez, e depois tudo se soma.

```text
Four-frame wordless sheet, 2x2. Frame 1: six machines pass their crates around so that crates with the same flag colour end up together, and all the crates without a flag pile into one giant block on a single groaning machine, with a little desk fan blowing on it. Frame 2: the kitten gives each small crate in the block a coloured dot chosen by the shape of its own tag, so crates with the same tag always get the same colour. Frame 3: the block splits by dot colour and the pieces go to all six machines. Frame 4: each machine puts crates with the same tag together and adds just one bead for each different tag, and the kitten joins the beads of all six machines on a single string.
```

### Shuffle (7.4)

Arquivos, na ordem: `ch07_p25_shuffle.png`, `ch07_p26_shuffle.png`, `ch07_p27_shuffle.png`, `ch07_p28_shuffle.png`

**Tem de ficar claro sem legenda:** mudança custa caro: joga-se fora antes de mover.

```text
Four-frame wordless sheet, 2x2. Frame 1: every machine swaps every box with every other one and the hallway is jammed. Frame 2: a kitten walks by with a chair on its head, an entire sofa behind it. Frame 3: before moving, it throws out junk and keeps only the needed boxes. Frame 4: the few boxes left cross a free hallway.
```

### join (Spark) (7.4)

Arquivos, na ordem: `ch07_p29_spark_join.png`, `ch07_p30_spark_join.png`, `ch07_p31_spark_join.png`, `ch07_p32_spark_join.png`

**Tem de ficar claro sem legenda:** primeiro deixa-se uma ficha por etiqueta, depois se junta, e a contagem fica igual antes e depois.

```text
Four-frame wordless sheet, 2x2. Frame 1: one side of a big zip has a single card for each tag shape, the other side has a messy pile with several cards of the same shape, and the kitten's paw trembles above the slider. Frame 2: the kitten lets go of the slider and presses the cards of each shape on the messy side into one single card. Frame 3: the two sides zip together, every card with exactly one partner of the same shape. Frame 4: the counting gate before the zip and the gate after it hold the same amount of beads, and the kitten wipes its forehead.
```

### Broadcast (7.5)

Arquivos, na ordem: `ch07_p33_broadcast.png`, `ch07_p34_broadcast.png`, `ch07_p35_broadcast.png`, `ch07_p36_broadcast.png`

**Tem de ficar claro sem legenda:** copia-se a lista pequena, em vez de arrastar o arquivo gigante.

```text
Four-frame wordless sheet, 2x2. Frame 1: six machines drag a gigantic archive toward one small list pinned on a wall. Frame 2: the kitten runs to a copier with the small list. Frame 3: a copy is taped on every machine's screen. Frame 4: nobody gets up any more, and the giant archive stays where it is.
```

### Cache (7.5)

Arquivos, na ordem: `ch07_p37_cache.png`, `ch07_p38_cache.png`, `ch07_p39_cache.png`, `ch07_p40_cache.png`

**Tem de ficar claro sem legenda:** a foto poupa trabalho, mas não acompanha o que muda lá fora.

```text
Four-frame wordless sheet, 2x2. Frame 1: a tired machine looks at a closed flower bud in the window and draws the same picture of it again for every kitten in a line. Frame 2: the calico kitten takes an instant photo of the bud and pins it on the board. Frame 3: all the kittens look at the photo at once and the machine naps. Frame 4: in the photo the bud is still closed, while in the window right beside it the real flower is wide open, and the calico kitten looks from one to the other.
```

### Ler o explain (7.6)

Arquivos, na ordem: `ch07_p41_explain.png`, `ch07_p42_explain.png`, `ch07_p43_explain.png`, `ch07_p44_explain.png`

**Tem de ficar claro sem legenda:** começa-se pela lâmpada, no alto, e desce-se o cano até a fonte, embaixo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a dashboard lamp shows a calm light, and the kitten wonders where that light comes from. Frame 2: the kitten unrolls a tall blueprint on the wall, with the same lamp drawn at the very top and a pipe running down from it. Frame 3: starting at the lamp, it follows the pipe downwards, step by step, with one paw on the blueprint. Frame 4: at the very bottom the pipe reaches two possible sources, a window and a wall cabinet, and the kitten shines a flashlight to see which one is really connected.
```

### Escrita particionada (7.7)

Arquivos, na ordem: `ch07_p45_partitioned_write.png`, `ch07_p46_partitioned_write.png`, `ch07_p47_partitioned_write.png`, `ch07_p48_partitioned_write.png`

**Tem de ficar claro sem legenda:** gavetas separadas deixam conferir e refazer só uma.

```text
Four-frame wordless sheet, 2x2. Frame 1: one enormous drawer holds every decision mixed together. Frame 2: the kitten splits it into small drawers, each with its own region pictogram. Frame 3: it opens only the smallest drawer and checks the cards inside one by one with a magnifier. Frame 4: one drawer is emptied and filled again, and all the others stay closed and untouched.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pixelneko_rooftop_night.png` | Terraço, à noite | 7.4 (véspera com a Maya) | `game/images/backgrounds/pixelneko_rooftop.png` | Essencial | **Gerado** (2027-01-02) |
| `karaoke_room.png` | Karaokê da esquina | Bond da Maya, Rank 4 | nenhuma | Bom ter | **Gerado** (2027-01-02) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Terraço, à noite · `pixelneko_rooftop_night.png`

A Maya lê as janelas do prédio vizinho e chega à janela deles. O prédio precisa estar perto e com janelas acesas.

```text
Edit the attached rooftop terrace to a clear night and keep the camera, clothesline, chairs, water tank and every object identical. Changes: deep blue sky with a few stars, a neighbouring building behind the parapet with scattered warm lit windows, a string of small warm bulbs along the parapet, soft moonlight on the concrete floor. Calm, the night before something big. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. Janelas acesas sem silhuetas.

### Karaokê da esquina · `karaoke_room.png`

```text
Small empty karaoke room at 6 p.m., eye level, oblique two-point perspective. L-shaped worn sofa, low table with two microphones and a thick song catalogue with a blank cover, a big blank screen glowing cyan, a slow mirror ball throwing pink and gold dots on the wall. Free floor in front of the screen for one singing character. Slightly sad and very inviting. No people.
```

**Conferir:** telão em branco: o jogo escreve a nota.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch07_cg1.png` | O notebook preto | 7.6, cena 7 | `game/images/characters/yara_nophones_neutral.png`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Essencial | **Gerado** (2027-01-02) |
| `ch07_cg2.png` | Um pixel | 7.7, cena 9 | `game/images/characters/yara_nophones_happy.png`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/maya_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_lobby_blank_night.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### O notebook preto · `ch07_cg1.png`

No começo do jogo era ela quem testava ele. Agora ela entrega o próprio notebook e corre.

```text
Data team office at 11 p.m. in the middle of an emergency, close shot along the surface of a long table. A matte-black laptop has just been pushed across it and its edge touches the fingertips of the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) in the foreground. At the other end of the table Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, NO headphones, bare neck) still has her arm stretched out, body already turning to run, looking straight at him with calm trust. Monitors behind her flash red and gold, papers in mid-air. The line between the two hands is the sharpest thing in the picture. The room is the same office as the attached background, at night. Screens show only plain bars. The laptop lid is plain. Exactly two people, the intern seen only as shoulder and hands.
```

**Conferir:** Yara **sem** fone; os dedos dele tocam o notebook; tampa sem marca.

### Um pixel · `ch07_cg2.png`

É o clímax do jogo. A linha sobe um pixel, todo mundo grita e a Yara olha para ele, não para o telão.

```text
Office lobby at midnight, wide shot from behind the crowd towards the glowing wall screen. More than twenty adult office workers, drawn as simple cheerful silhouettes with rim light, throw their arms up in one huge shout. In front, Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) jumping with both fists up, Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) hugging a ruler to her chest, Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) with eyes closed and a real smile. In the still centre of the noise the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) stands with his back to us, facing the screen, and next to him, in profile, Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, NO headphones, bare neck), a smudge of grease on her chin, does not look at the screen but at him. Pink and gold light from the screen on every face, a half-eaten dragon cake in a corner. The place is the attached lobby at night: dragon painting, reception desk, wall monitor. The wall screen glows but stays plain, with nothing drawn on it, because the game draws the line. The crowd silhouettes have no faces.
```

**Conferir:** telão sem desenho nenhum; Yara sem fone, com graxa no queixo, olhando para ele; ele de costas.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `waiting_dragon_sleep.png`<br>`waiting_dragon_sneeze.png` | Dragão da sala de espera | 7.6 e final B | nenhuma | Essencial | **Gerado** (2027-01-02) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Dragão da sala de espera · `waiting_dragon_sleep.png`, `waiting_dragon_sneeze.png`

A Lia faz esta tela em seis minutos, no meio da crise. O jogo alterna as duas poses quando clicam nele. Folha com 2, para cortar.

```text
Two poses of the same small round golden dragon with star-speckled wings, side by side, same size, same baseline, wide gap between them: 1 curled up asleep on a small cloud with a bubble at its nose; 2 the same dragon on the same cloud mid-sneeze, eyes shut, wings popping open, a puff of tiny stars and one harmless spark. Cute, simple shapes, readable when small.
```

**Conferir:** mesmo tamanho e mesma nuvem nas duas; é o dragão dourado do quadro do lobby, em versão filhote.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch07.md`, seção "Assets e prompts".
