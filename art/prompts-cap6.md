# Prompts do Capítulo 6: Guia Mangá, cenários, sprites, ilustrações e objetos

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

No Capítulo 6 eles automatizam o trabalho, pagam dez giros a mais sem querer e a Yara tenta assumir a culpa sozinha. No 6.6 ela tira o fone, e daí em diante aparece sem ele.

**Total:** 11 folhas do Guia Mangá (44 quadros) · 3 arquivos de cenário · 7 arquivos de sprite · 2 arquivos de ilustração · 3 arquivos de objeto.

**O que pode ser feito já e o que é provisório.** As folhas do Guia Mangá podem ser geradas agora: dependem do conceito, não das falas. Cenários, ilustrações, sprites e objetos foram escritos a partir das cenas planejadas, mas **as falas finais ainda não existem**. Antes de gerar cada um, confira se a cena final não citou um objeto novo.

**Os nomes de arquivo daqui valem.** Se outro documento usar um nome diferente, siga este.

## Ordem

1. As folhas do Guia Mangá, na ordem dos episódios.
2. Cenários, de cima para baixo na tabela.
3. Sprites, de cima para baixo na tabela.
4. Ilustrações, de cima para baixo na tabela.
5. Objetos, de cima para baixo na tabela.

As listas seguem a ordem em que as imagens aparecem na história.

## Como montar cada prompt

Junte, nesta ordem: **núcleo** + **estilo do tipo** + **prompt da imagem** + **negativo do tipo**. Anexe as referências da tabela. Se a ferramenta não tiver campo negativo, escreva `Avoid:` e cole o negativo no fim.

### Núcleo (em todos)

```text
Modern colourful manga visual novel illustration, flat 2D anime look, crisp clean dark-navy ink outlines (#1A233A) with slightly varied line weight, cel shading with two tones and soft studio light, warm slice-of-life office comedy mood. Palette: warm paper cream (#FAF6EE), dark navy ink (#1A233A), sky cyan (#38BDF8), neon pink (#F472B6), amber gold (#F5B82E) used sparingly as a highlight. Friendly, all-ages, professional finish. No text, no letters, no numbers, no logos, no watermark.
```

## Atenção neste capítulo

- Os 7 sprites da Yara sem fone são o item mais importante: sem eles, o fone reaparece na tela seguinte à cena em que ela o tira. São **edições** dos sprites atuais.
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Guia Mangá

Cada folha tem 4 quadros, na ordem de leitura. Pasta final: `game/images/manga_panels/`. Tamanho final de cada quadro: 1280x720, PNG, até 700 KB. Referência para anexar em todas: `game/images/manga_panels/ch01_p17_int.png` (o gatinho e o traço).

| # | Folha (conceito) | Episódio | Arquivos finais | Situação |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Dependência | 6.1 | `ch06_p1_dependency.png` a `ch06_p4_dependency.png` | **No jogo** (2027-01-02) |
| 2 | Ciclo e ordem | 6.1 | `ch06_p5_cycle_order.png` a `ch06_p8_cycle_order.png` | **No jogo** (2027-01-02) |
| 3 | Agenda | 6.2 | `ch06_p9_schedule.png` a `ch06_p12_schedule.png` | **No jogo** (2027-01-02) |
| 4 | Nova tentativa | 6.2 | `ch06_p13_retry.png` a `ch06_p16_retry.png` | **No jogo** (2027-01-02) |
| 5 | Idempotência | 6.3 | `ch06_p17_idempotency.png` a `ch06_p20_idempotency.png` | **No jogo** (2027-01-02) |
| 6 | Carga incremental | 6.3 | `ch06_p21_incremental.png` a `ch06_p24_incremental.png` | **No jogo** (2027-01-02) |
| 7 | Bronze | 6.4 | `ch06_p25_bronze.png` a `ch06_p28_bronze.png` | **No jogo** (2027-01-02) |
| 8 | Silver | 6.4 | `ch06_p29_silver.png` a `ch06_p32_silver.png` | **No jogo** (2027-01-02) |
| 9 | Gold | 6.5 | `ch06_p33_gold.png` a `ch06_p36_gold.png` | **No jogo** (2027-01-02) |
| 10 | Teste de qualidade | 6.5 | `ch06_p37_quality_test.png` a `ch06_p40_quality_test.png` | **No jogo** (2027-01-02) |
| 11 | Log e alerta | 6.6 | `ch06_p41_log_alert.png` a `ch06_p44_log_alert.png` | **No jogo** (2027-01-02) |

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

### Dependência (6.1)

Arquivos, na ordem: `ch06_p1_dependency.png`, `ch06_p2_dependency.png`, `ch06_p3_dependency.png`, `ch06_p4_dependency.png`

**Tem de ficar claro sem legenda:** o entregador só sai quando a panela está pronta.

```text
Four-frame wordless sheet, 2x2. Frame 1: a delivery kitten leaves with an empty tray because the cook has not finished. Frame 2: a string is tied from the cook's pan to the delivery bell. Frame 3: the bell rings only when the pan is ready. Frame 4: the tray leaves full, and the string stays on the wall as a small map.
```

### Ciclo e ordem (6.1)

Arquivos, na ordem: `ch06_p5_cycle_order.png`, `ch06_p6_cycle_order.png`, `ch06_p7_cycle_order.png`, `ch06_p8_cycle_order.png`

**Tem de ficar claro sem legenda:** todos esperando todos não anda; cortar um fio cria a ordem.

```text
Four-frame wordless sheet, 2x2. Frame 1: three polite kittens stand in a ring, each holding a door open for the next, covered in cobwebs. Frame 2: seen from above, the strings between them form a closed circle. Frame 3: scissors cut the one string that was not needed. Frame 4: the kittens walk through in a clear line from a start flag to an end flag.
```

### Agenda (6.2)

Arquivos, na ordem: `ch06_p9_schedule.png`, `ch06_p10_schedule.png`, `ch06_p11_schedule.png`, `ch06_p12_schedule.png`

**Tem de ficar claro sem legenda:** o robô trabalha à noite com a folha do dia que já terminou.

```text
Four-frame wordless sheet, 2x2. Frame 1: a sleepy kitten sits up at night watching a clock. Frame 2: it hands a wind-up alarm robot a calendar page for the day that has already ended. Frame 3: the robot rings by itself under the moon, holding yesterday's page. Frame 4: the kitten sleeps soundly in bed.
```

### Nova tentativa (6.2)

Arquivos, na ordem: `ch06_p13_retry.png`, `ch06_p14_retry.png`, `ch06_p15_retry.png`, `ch06_p16_retry.png`

**Tem de ficar claro sem legenda:** esperar um pouco e tentar de novo resolve, com número certo de tentativas.

```text
Four-frame wordless sheet, 2x2. Frame 1: a robot knocks at a door where the partner has dozed off. Frame 2: it waits a little by an hourglass and knocks again. Frame 3: a token with three small lights shows how many tries it has left. Frame 4: the door opens on the second try, the robot delivers its parcel and stops knocking, one light still on.
```

### Idempotência (6.3)

Arquivos, na ordem: `ch06_p17_idempotency.png`, `ch06_p18_idempotency.png`, `ch06_p19_idempotency.png`, `ch06_p20_idempotency.png`

**Tem de ficar claro sem legenda:** as marcas nascem do que já foi entregue, e o robô confere a marca antes de cada porta; repetir não muda nada.

```text
Four-frame wordless sheet, 2x2. Frame 1: a robot pays gifts, trips halfway down the street and starts again from the first house, leaving the first houses with two gifts and the last one with none. Frame 2: the kitten reads the robot's pile of delivery receipts and hangs a gift-shaped mark on a board, on the hook of each house already served. Frame 3: the robot looks at the board before each door, walks past the marked houses and, at the only bare hook, hands over one gift and hangs the mark at the same moment. Frame 4: the robot runs the whole street again, finds every hook marked and comes home with its bag still full.
```

### Carga incremental (6.3)

Arquivos, na ordem: `ch06_p21_incremental.png`, `ch06_p22_incremental.png`, `ch06_p23_incremental.png`, `ch06_p24_incremental.png`

**Tem de ficar claro sem legenda:** o marcador deixa ler só o que é novo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a kitten re-reads a mountain of books from the first page every morning. Frame 2: it puts a glowing bookmark where it stopped. Frame 3: the next day it opens the book at the bookmark and reads only the few new pages. Frame 4: the bookmark moves forward and there is time left for breakfast.
```

### Bronze (6.4)

Arquivos, na ordem: `ch06_p25_bronze.png`, `ch06_p26_bronze.png`, `ch06_p27_bronze.png`, `ch06_p28_bronze.png`

**Tem de ficar claro sem legenda:** o original fica guardado como chegou, sujo e tudo.

```text
Four-frame wordless sheet, 2x2. Frame 1: a delivery of muddy, repeated and torn letters arrives. Frame 2: a librarian cat in a mustard cardigan guards the shelf with open arms so nobody cleans the originals. Frame 3: every letter is placed in a bronze box exactly as it came, with an arrival clock. Frame 4: the kitten works on a copy while the bronze box stays closed behind it.
```

### Silver (6.4)

Arquivos, na ordem: `ch06_p29_silver.png`, `ch06_p30_silver.png`, `ch06_p31_silver.png`, `ch06_p32_silver.png`

**Tem de ficar claro sem legenda:** na cópia, cada um aparece uma vez só, e falsos ficam de lado.

```text
Four-frame wordless sheet, 2x2. Frame 1: a copy of the messy letters lies on a clean table. Frame 2: duplicates are stacked and only one of each stays. Frame 3: hollow paper dolls are set apart from real kittens. Frame 4: a silver tray holds one neat letter for each kitten and gift.
```

### Gold (6.5)

Arquivos, na ordem: `ch06_p33_gold.png`, `ch06_p34_gold.png`, `ch06_p35_gold.png`, `ch06_p36_gold.png`

**Tem de ficar claro sem legenda:** de milhares de cartas saem quatro respostas simples.

```text
Four-frame wordless sheet, 2x2. Frame 1: a silver tray is full of thousands of tidy letters and a grey visitor kitten looks lost. Frame 2: the calico kitten presses them through a small golden press. Frame 3: only four clean pictograms come out: a kitten, a gift, a calendar, a closed door. Frame 4: the grey kitten understands everything at a glance on one golden page.
```

### Teste de qualidade (6.5)

Arquivos, na ordem: `ch06_p37_quality_test.png`, `ch06_p38_quality_test.png`, `ch06_p39_quality_test.png`, `ch06_p40_quality_test.png`

**Tem de ficar claro sem legenda:** bonito não basta; a página reprovada volta para conserto e só depois sai.

```text
Four-frame wordless sheet, 2x2. Frame 1: a beautiful framed page is about to leave through a gate. Frame 2: a guard kitten checks three things: a level scale, no holes, matching paw prints. Frame 3: the gate turns red because the page has one empty hole, and the page is stopped however pretty it is. Frame 4: the page has gone back to the workshop, where the kitten finds the missing piece and sets it in place, and an arrow leads the whole page to the gate, now open with all three checks green.
```

### Log e alerta (6.6)

Arquivos, na ordem: `ch06_p41_log_alert.png`, `ch06_p42_log_alert.png`, `ch06_p43_log_alert.png`, `ch06_p44_log_alert.png`

**Tem de ficar claro sem legenda:** cada passo deixa rastro; o alarme só toca em problema de verdade e passa ao próximo se ninguém atender.

```text
Four-frame wordless sheet, 2x2. Frame 1: a machine breaks at night and nobody knows, until a bus full of cats points at it in the morning. Frame 2: the repaired machine now leaves a footprint at each step on a long paper roll, and the kitten reads the trail. Frame 3: five kittens sleep in a row of beds, each with a bell: the first bell rings, its kitten snores on, and an arrow passes the ringing to the second kitten, who jumps up. Frame 4: on the left the machine stumbles and gets up by itself, leaving only a smudged footprint while the bells stay silent; on the right it lies broken and smoking, and a bell rings.
```

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `city_bus_interior.png` | Ônibus por dentro, manhã | 6.3 | nenhuma | Essencial | **Gerado** (2027-01-02) |
| `city_bus_interior_night.png` | Ônibus por dentro, noite | 6.4, Bond da Yara 5 e final D | a versão de manhã, depois de aprovada | Essencial | **Gerado** (2027-01-02) |
| `small_arcade.png` | Fliperama | Bond da Lia, Rank 4 | nenhuma | Bom ter | **Gerado** (2027-01-02) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Ônibus por dentro, manhã · `city_bus_interior.png`

O ônibus inteiro está feliz com dez giros que não deviam existir. A luz é alegre demais.

```text
Interior of a city bus at 7:40 a.m., seen from the back seats down the aisle at eye level, perspective slightly off centre. Rows of blue seats, yellow handrails and hanging straps, a small conductor seat near the middle, big windows with morning sun and passing trees, a stop button glowing pink. Ordinary and unusually cheerful light. Clear aisle for standing characters. No people, blank panels and no route sign.
```

**Conferir:** corredor livre; painéis sem letras.

### Ônibus por dentro, noite · `city_bus_interior_night.png`

```text
Edit the attached bus interior to night and keep the camera, seats, handrails and every object identical. Change only the light: dark windows with blurred city lights, fogged glass, soft white ceiling light, almost sleepy. No people, blank panels.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda. O vidro embaçado precisa de uma área livre: no final D alguém desenha uma linha nele.

### Fliperama · `small_arcade.png`

```text
Tiny old arcade at night, eye level, oblique two-point perspective. A row of cabinets with blank glowing screens, one spaceship cabinet in the foreground with two joysticks side by side and room for two players, patterned carpet that looks a bit sticky, a claw machine with plush cats, neon pink and cyan light, low ceiling. Loud and friendly. Free floor in front of the spaceship cabinet. No people, no letters on the cabinets.
```

**Conferir:** dois controles na máquina de naves; telas em branco.

## Sprites

Pasta final: `game/images/characters/`. Tamanho final: PNG com fundo transparente, altura indicada na tabela. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Altura | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| `yara_nophones_neutral.png` | Yara sem fone: neutral | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_neutral.png` | Essencial | **Gerado** |
| `yara_nophones_smug.png` | Yara sem fone: smug | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_smug.png` | Essencial | **Gerado** |
| `yara_nophones_blush.png` | Yara sem fone: blush | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_blush.png` | Essencial | **Gerado** |
| `yara_nophones_shock.png` | Yara sem fone: shock | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_shock.png` | Essencial | **Gerado** |
| `yara_nophones_explaining.png` | Yara sem fone: explaining | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_explaining.png` | Essencial | **Gerado** |
| `yara_nophones_happy.png` | Yara sem fone: happy | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_happy.png` | Essencial | **Gerado** |
| `yara_nophones_sad.png` | Yara sem fone: sad | 6.6, Cap. 7 e finais | 950 | `game/images/characters/yara_sad.png` | Essencial | **Gerado** |

### Estilo de sprite

```text
Single visual novel character sprite, one adult person, thigh-up, facing three-quarters toward the viewer, full head and arms inside the frame with comfortable margins, natural relaxed pose, everyday office clothes, nothing sexualised. Flat solid pure green background (#00FF00), no shadow on the background, no green in the character, no objects touching the edges.
```

### Negativo de sprite

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, suggestive pose, multiple people, cropped head, cut off arms, complex background, gradient background, drop shadow, green clothes
```

### Yara sem fone: neutral · `yara_nophones_neutral.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: smug · `yara_nophones_smug.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: blush · `yara_nophones_blush.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck. The raised hand keeps its place near her ear and hair, with nothing to hold.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: shock · `yara_nophones_shock.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: explaining · `yara_nophones_explaining.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: happy · `yara_nophones_happy.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

### Yara sem fone: sad · `yara_nophones_sad.png`

```text
Edit the attached sprite and keep the pose, face, hair, jacket, cream top, light, line weight, size and position identical. Remove only the headphones: show the bare neck, the round collar of the cream top and the open jacket collar, redrawn cleanly where the headphones were. No trace of the band behind the neck. The hand that rested on the headphones now closes softly on the empty jacket collar, out of habit.
```

**Conferir:** pescoço limpo, sem sobra da haste; rosto e pose idênticos ao original; mesmo tamanho de tela.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `ch06_cg1.png` | Cinco noites | 6.2, cena 4 | `tools/masters/yara_master.jpg`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/maya_master.jpg` | Bom ter | **Gerado** (2027-01-02) |
| `ch06_cg2.png` | Responsável(is) | 6.6, cenas 1 a 4 | `game/images/characters/yara_nophones_happy.png`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/maya_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_corridor.png`<br>`game/images/backgrounds/pixelneko_meeting_room.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### Cinco noites · `ch06_cg1.png`

Quadros mudos de quem cada uma é sozinha, minutos antes do erro das 2h12. Aqui todas saíram do trabalho direto para casa, com a mesma roupa.

```text
One illustration divided into four tall manga frames with navy borders, all at night, no dialogue. 1: Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) asleep face down on her bed with the light still on. 2: Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) ironing a handkerchief with total concentration. 3: Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) at a window, forehead near the glass, watching the street. 4: Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, matte-black over-ear headphones around her neck) sitting at a kitchen table, looking at a phone lying face down, one hand halfway to it. Each frame has its own lamp colour: warm yellow, white, moon blue, dim orange. Everybody is home, nobody quite knows how to rest. Exactly one person in each frame, four people in total. The four frames have equal width. Thin navy borders, no captions.
```

**Conferir:** quatro quadros, uma pessoa em cada; celular virado para baixo no quadro da Yara; Lia deitada de roupa comum, pose neutra.

### Responsável(is) · `ch06_cg2.png`

É a virada da Yara: o fone ficou na mesa, e são cinco nomes num formulário que tinha lugar para um. Gere depois dos sprites sem fone.

```text
Office corridor floor in front of an open meeting room door, Friday 6 p.m., warm low light, view from slightly above. Five people sit close around a printed form with five blank lines, drawn over with a ruler: Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) holding the ruler, Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) deciding between two pens, Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) pressing a cat sticker beside her squiggle, the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) leaning in with a pen, and Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, NO headphones, bare neck) in the open circle they left for her. Behind, on the meeting table inside, a pair of matte-black headphones lies alone under a lamp. Tired, relieved, together. The corridor is the attached one: wooden floor, glass wall on one side, wooden bench. The form is blank except for plain lines and squiggles. A sheet torn in four lies in a neat small pile near Íris. Exactly five people.
```

**Conferir:** Yara **sem** fone; fone sozinho na mesa ao fundo; cinco pessoas; formulário sem letras.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `two_coffees.png`<br>`two_coffees_clean.png` | Dois cafés e um parafuso | 6.2 e o menu do segundo café, nos finais | nenhuma | Bom ter | **Gerado** (2027-01-02) |
| `forum_fanart.png` | Desenho do Santo Bug, do fórum | 6.4 | nenhuma | Bom ter | **Gerado** (2027-01-02) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Dois cafés e um parafuso · `two_coffees.png`, `two_coffees_clean.png`

Gere a primeira e apague o parafuso por edição para fazer a segunda. O nome da segunda é proposta nova.

*Com o parafuso, `two_coffees.png`*

```text
Two small identical paper cups of coffee side by side on one white saucer, steam rising together, and a single tiny metal screw lying between them. Three-quarter view from slightly above. Plain cups, no print.
```

*Sem o parafuso, `two_coffees_clean.png`*

```text
Edit the attached picture and remove only the tiny screw. Keep the cups, saucer, steam, light and position identical.
```

**Conferir:** um parafuso só; copos sem marca.

### Desenho do Santo Bug, do fórum · `forum_fanart.png`

Os jogadores inventaram um santo para agradecer os giros. O desenho é de um fã, então pode ser torto.

```text
A deliberately naive fan drawing in coloured pencil on a sheet of lined paper with one bent corner: a round smiling ladybug with a golden halo and tiny wings, holding ten small spinning stars, surrounded by clouds and hearts. Clearly made by an enthusiastic player, charming and silly.
```

**Conferir:** **dez** estrelas; nada escrito no papel.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/manga_panels/`, `art/raw/backgrounds/`, `art/raw/characters/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final (folha do Guia: `sheet_<nome do primeiro quadro>.png`).
- Finalizar com `python tools/process_assets.py`: folha do Guia, cortar em 4 e usar `--mode manga_panel`; cenário, `--mode background`; sprite, `--mode sprite --target-height N`, com a altura da tabela; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/ch06.md`, seção "Assets e prompts".
