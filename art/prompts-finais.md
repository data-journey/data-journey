# Prompts dos finais

**Para:** o agente que gera as imagens. **Pedido do criador:** 2026-12-31. **Molde:** `art/prompts-cap1.md`.

São cinco finais (A Yara, B Lia, C Íris, D Maya, E equipe) e um último quadro igual em todos. Os arquivos usam números neutros, para não entregar o final a quem abrir a pasta.

**Total:** 1 arquivo de cenário · 1 arquivo de sprite · 5 arquivos de ilustração · 5 arquivos de objeto.

**O que pode ser feito já e o que é provisório.** Tudo aqui foi escrito a partir das cenas planejadas, e **as falas finais ainda não existem**. Antes de gerar, confira se a cena final não citou um objeto novo.

**Os nomes de arquivo daqui valem.** Se outro documento usar um nome diferente, siga este.

## Ordem

1. Cenários, de cima para baixo na tabela.
2. Sprites, de cima para baixo na tabela.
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

- **Não gerar antes de aprovar as falas dos finais.** São as imagens mais importantes do jogo e as que mais dependem do texto.
- A Yara está **sem fone no pescoço** em todos. No final A, o fone aparece aberto entre os dois.
- Romance por gesto: sem beijo e sem abraço.
- Nome trocado: o visitante novo é `newcomer_back.png`. O roteiro dizia `visitor_back.png`, mas esse arquivo já existe e **é o protagonista**. Não sobrescrever.
- Nome trocado: o terraço ao amanhecer é `pixelneko_rooftop_dawn.png` (o roteiro dizia `pixelneko_terrace_dawn.png`).
- O protagonista aparece sempre de costas, de moletom **azul-marinho**, como nas ilustrações do Cap. 1. Os prompts antigos diziam cinza-azulado.

## Cenários

Pasta final: `game/images/backgrounds/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `pixelneko_rooftop_dawn.png` | Terraço, 5h40 da manhã | final A | `game/images/backgrounds/pixelneko_rooftop.png`<br>`game/images/backgrounds/pixelneko_rooftop_night.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

### Negativo de cenário

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
```

### Terraço, 5h40 da manhã · `pixelneko_rooftop_dawn.png`

Faça depois do terraço à noite, do Cap. 7: as luzinhas do parapeito são as mesmas.

```text
Edit the attached rooftop terrace to 5:40 in the morning and keep the camera and every object identical. Changes: pale grey-pink sky, the first thin line of sun behind the low city, the string of small warm bulbs along the parapet still on but fading, one empty paper coffee cup on the parapet, long soft shadows. Hushed and tender. No people.
```

**Conferir:** mesma câmera e mesmos objetos da imagem anexada; só a luz muda.

## Sprites

Pasta final: `game/images/characters/`. Tamanho final: PNG com fundo transparente, altura indicada na tabela. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Altura | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| `newcomer_back.png` | Visitante novo, de costas | último quadro | 920 | `game/images/characters/visitor_back.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de sprite

```text
Single visual novel character sprite, one adult person, thigh-up, facing three-quarters toward the viewer, full head and arms inside the frame with comfortable margins, natural relaxed pose, everyday office clothes, nothing sexualised. Flat solid pure green background (#00FF00), no shadow on the background, no green in the character, no objects touching the edges.
```

### Negativo de sprite

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, suggestive pose, multiple people, cropped head, cut off arms, complex background, gradient background, drop shadow, green clothes
```

### Visitante novo, de costas · `newcomer_back.png`

É a pessoa que chega três meses depois, no mesmo lugar em que o jogador começou. A referência serve só para traço e tamanho: **não** é a mesma pessoa.

```text
Full-back view of an anonymous young adult visitor standing still, thigh-up, same drawing style and scale as the attached reference but clearly a different person: short neutral light-brown hair, simple plain warm-grey jacket, a document folder pressed to the chest with only its edges visible at both sides, shoulders slightly raised with nerves. No visible face, no recognisable features. The figure should feel like anyone.
```

**Conferir:** diferente do protagonista à primeira vista; rosto invisível.

## Ilustrações

Pasta final: `game/images/cg/`. Tamanho final: 1920x1080, PNG.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `end_cg1.png` | O fio curto | final A | `game/images/characters/yara_nophones_happy.png`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_rooftop.png` | Essencial | **Gerado** (2027-01-02) |
| `end_cg2.png` | Linha 31 | final B | `tools/masters/lia_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_data_room.png` | Essencial | **Gerado** (2027-01-02) |
| `end_cg3.png` | A gaveta aberta | final C | `tools/masters/iris_master.jpg`<br>`game/images/characters/visitor_back.png`<br>a imagem do arquivo à noite | Essencial | **Gerado** (2027-01-02) |
| `end_cg4.png` | O notebook fechado | final D | `tools/masters/maya_master.jpg`<br>`game/images/characters/visitor_back.png`<br>a imagem da calçada com chuva | Essencial | **Gerado** (2027-01-02) |
| `end_cg5.png` | Causa raiz | final E | `game/images/characters/yara_nophones_happy.png`<br>`tools/masters/lia_master.jpg`<br>`tools/masters/iris_master.jpg`<br>`tools/masters/maya_master.jpg`<br>`game/images/characters/visitor_back.png`<br>`game/images/backgrounds/pixelneko_break_room.png` | Essencial | **Gerado** (2027-01-02) |

### Estilo de ilustração

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

### Negativo de ilustração

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
```

### O fio curto · `end_cg1.png`

O fone que era mudo desde o Cap. 1 finalmente toca. O fio é curto, e os ombros encostam.

```text
Rooftop terrace at 5:40 a.m., medium shot, first sun behind a low city. Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, a pair of matte-black headphones held open between two people) and the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) stand side by side at the parapet, shoulders touching because the headphones are shared: one ear cup against her ear, the other against his, a short thin cable hanging down to a small player in her hand. Her eyes are closed and she is almost smiling. An empty paper cup on the parapet. Pale pink and grey sky, the first warm light on her cheek. No kiss, no hug: the distance is already the answer. The headphones are the matte-black pair Yara wore during the whole game, now with a short thin cable. The parapet has a string of small fading bulbs. Exactly two people.
```

**Conferir:** um lado do fone em cada um; rosto dele invisível; sem beijo e sem abraço.

### Linha 31 · `end_cg2.png`

No Cap. 2 ela não sabia onde pôr as mãos. Aqui sabe.

```text
Data team office at 9 p.m., lit by one laptop and a desk lamp, a party glowing through the glass wall behind. Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, open navy-and-pink plaid shirt over a cream T-shirt with a small pixel cat, jeans) sits on top of the desk, feet off the floor, talking fast and looking anywhere but at him, deep blush. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) sits in the chair reading her laptop to the end. On the table between them, her hand has found his and stayed there. The screen shows only plain bars with one gold line at the bottom. Warm, nervous, very happy. The room is the same office as the attached background, at night. The party behind the glass is only warm light and simple blurred shapes. Exactly two clear people.
```

**Conferir:** mãos dadas em cima da mesa, com dedos certos; tela só com barras; ela sentada na mesa em pose comum.

### A gaveta aberta · `end_cg3.png`

Quem guarda tudo joga fora, pela primeira vez, a etiqueta "provisório". Gere depois do arquivo da Íris, do Cap. 3.

```text
Archive room at 10 p.m., one green-shaded lamp, medium shot. Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) stands by a small bin, her hand just opened after dropping a crumpled paper label, surprised by herself, cheeks pink, the other hand still halfway to a tidy folder she no longer needs. Beside her, an open drawer full of neatly kept small things: receipts, a ruler, a biscuit wrapper. On the table a plastic badge with a pale rectangle where a label used to be. The intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) watches from the other side of the table. Golden light, held laughter. The room is the attached archive at night. The drawer holds small things kept with care, each with a blank tag: a ruler, a folded printed page, a biscuit wrapper. The cream mug with a blank label steams on the table. Exactly two people.
```

**Conferir:** crachá com a marca clara da etiqueta; papéis em branco; mão dela aberta sobre a lixeira.

### O notebook fechado · `end_cg4.png`

Ela passou o jogo sem escolher. Fechar o notebook e estender a mão é a escolha. Gere depois da calçada com chuva, do Cap. 3.

```text
Under the awning of an office entrance at 11:10 p.m., the first big drops of rain falling, medium shot. Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) has just closed the laptop she was carrying on her forearm and holds out her free hand, palm up, not towards the rain but towards the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible), whose hand is already on its way. Her eyes are wide awake for the first time. The headlights of an arriving bus turn the rain into gold threads, wet asphalt reflects cyan and pink. Certain, simple, a bit breathless. The place is the attached rainy street, under the wide awning of the entrance. The closed slim laptop is tucked under her other arm. No umbrella. Exactly two people.
```

**Conferir:** notebook **fechado**; mão estendida para ele, não para a chuva; olhos dela bem abertos.

### Causa raiz · `end_cg5.png`

É a foto torta que a Íris prende na parede da copa. Tem de parecer foto de amigos, não pose.

```text
Crooked, slightly blurred group snapshot in a small office kitchen at night, tilted horizon, flash light. Yara (adult woman, mid-20s, straight dark-navy hair in a high ponytail with side bangs, dark grey eyes, dark-navy zip jacket with thin cyan piping over a cream top, dark trousers, NO headphones, bare neck) on the floor beside a half-open espresso machine, holding a flashlight and laughing with her eyes closed; Lia (adult woman, early 20s, messy shoulder-length brown hair with one cyan-and-pink streak, amber eyes, only a cream T-shirt with a small pixel cat, jeans) with a roll of black tape, her navy-and-pink plaid shirt draped over the machine; Íris (adult woman, late 20s, short with mature adult proportions, blunt chin-length copper-red bob with straight full bangs, round thin dark-brass glasses, fully buttoned mustard cardigan over a white collared shirt, long navy skirt) showing a thick manual; Maya (adult woman, late 20s, tall, light brown skin, long ash-lilac hair in one loose low braid over the shoulder, sleepy grey-teal eyes, long open pale sky-blue coat over a cream turtleneck, wide navy trousers) with one ear against the machine; the intern (adult man, early 20s, short dark-brown hair, plain dark-navy hoodie, seen from behind, face not visible) with his back to the camera, pressing the button. Paper cups, a paper plate used as a form, steam everywhere. Loud, warm, everybody belongs. The kitchen is the attached one: same silver espresso machine, coloured mugs, wooden counter. The manual cover and the paper plate have no writing. Exactly five people.
```

**Conferir:** cinco pessoas; camisa xadrez sobre a cafeteira, e a Lia de camiseta; horizonte torto de propósito.

## Objetos

Pasta final: `game/images/props/`. Tamanho final: PNG com fundo transparente, 400 a 800 px de altura. Fundo verde liso na geração; o recorte é feito depois.

| Arquivo final | O que é | Onde aparece | Referência para anexar | Prioridade | Situação |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `last_detail_1.png`<br>`last_detail_2.png`<br>`last_detail_3.png`<br>`last_detail_4.png`<br>`last_detail_5.png` | Detalhe do último quadro (5 objetos) | último quadro, um por final | `game/images/props/labelled_mug.png` | Bom ter | **Gerado** (2027-01-02) |

### Estilo de objeto

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

### Negativo de objeto

```text
text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs, people, table, background scene, drop shadow, extra objects
```

### Detalhe do último quadro (5 objetos) · `last_detail_1.png`, `last_detail_2.png`, `last_detail_3.png`, `last_detail_4.png`, `last_detail_5.png`

Só um aparece por jogo, sem fala, e diz qual final foi. Ordem: Yara, Lia, Íris, Maya, equipe. Folha com 5, para cortar.

```text
Five small separate objects in one row, evenly spaced with wide gaps, same light and same scale: 1 one matte-black headphone ear cup with a short cable peeking out of a dark-navy hoodie pocket; 2 a paper cup with a small blank spaceship sticker; 3 a cream mug with one small blank label, held by a hand from the side; 4 a canvas sneaker with a little beach sand on the toe; 5 a silver espresso machine corner repaired with black tape.
```

**Conferir:** cinco objetos separados, na ordem; uma mão só, na caneca.

## Antes de entregar

- Conferir mãos, número de pessoas e letras falsas em telas, placas e papéis. Corrigir por edição local, sem gerar tudo de novo.
- Salvar o original em `art/raw/backgrounds/`, `art/raw/characters/`, `art/raw/cg/`, `art/raw/props/`, com o nome do arquivo final.
- Finalizar com `python tools/process_assets.py`: cenário, `--mode background`; sprite, `--mode sprite --target-height N`, com a altura da tabela; ilustração, `--mode background`; objeto, `--mode sprite --target-height 600`.
- Marcar a situação na tabela deste arquivo.
- Não mudar código, `placeholders.rpy` nem os textos do jogo.
- Registrar arquivo, ferramenta e data no `CREDITS.md`, no mesmo commit.

Música e sons não estão aqui: ficam em `openspec/specs/story-script/endings.md`, seção "Assets e prompts".
