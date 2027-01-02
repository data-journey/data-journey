# Assets e prompts: o que vale para todos os capítulos

**Situação (2026-12-27):** versão 1, para o criador ajustar. Cada capítulo (`ch01.md` a `ch07.md` e `endings.md`) tem a sua lista e os seus prompts na seção "Assets e prompts". Aqui fica o que é comum: estilo, tamanhos, regras, fichas das personagens e totais.

**Quem manda em quê:** caminhos, tamanhos e licenças seguem `../manga-assets-pipeline/spec.md`. Os prompts do Cap. 0 ficam em `../manga-assets-pipeline/prompts.md`. História, elenco e números seguem [spec.md](spec.md).

**Antes de produzir:** o jogo está na Fase 3 (Vertical Slice). Este arquivo é planejamento. Arte definitiva só depois do Gate 3B e de escolher **uma** ferramenta de imagem. Até lá, o jogo roda com placeholder nos mesmos caminhos.

**Prompts prontos para gerar (2026-12-31):** `art/prompts-cap1.md` a `art/prompts-cap7.md` e `art/prompts-finais.md`. Eles juntam o estilo daqui, o prompt de cada capítulo e os detalhes das cenas. **Em nome de arquivo e situação, valem eles.** Nomes que mudaram: `pixelneko_terrace*` virou `pixelneko_rooftop*`, `protagonist_room_night` virou `player_bedroom_night`, e o visitante novo do último quadro é `newcomer_back` (`visitor_back` é o protagonista). O moletom dele é azul-marinho.

## 1. Como usar um prompt

1. Copie o **núcleo de estilo** (seção 2) e o **bloco do tipo** (cenário, CG, sprite, objeto ou guia).
2. Cole o prompt do asset logo depois. Ele já descreve a cena inteira, inclusive a aparência de quem aparece.
3. Cole o **prompt negativo** no campo próprio. Se a ferramenta não tiver esse campo, escreva "Avoid:" e cole no fim.
4. Se houver personagem, anexe a imagem-mestre dela como referência. Mestres prontas em `tools/masters/`: Yara (`yara_master.jpg`), Lia (`lia_master.jpg`), Dalva (`dalva_master.jpg`), Íris (`iris_master.jpg`) e Maya (`maya_master.jpg`).
5. Gere de 3 a 4 opções, escolha uma e corrija detalhes por edição local, sem gerar tudo de novo.
6. Guarde o original em `art/raw/` e passe por `tools/process_assets.py` (seção 3).
7. Registre arquivo, ferramenta e data no `CREDITS.md` **no mesmo commit**.

**Exemplo de montagem:** núcleo + bloco Cenário + prompt "Sala de reunião" + negativo de cenário.

## 2. Estilo comum

### Núcleo de estilo (em todo prompt)

```text
Modern colourful manga visual novel illustration, flat 2D anime look, crisp clean dark-navy ink outlines (#1A233A) with slightly varied line weight, cel shading with two tones and soft studio light, warm slice-of-life office comedy mood. Palette: warm paper cream (#FAF6EE), dark navy ink (#1A233A), sky cyan (#38BDF8), neon pink (#F472B6), amber gold (#F5B82E) used sparingly as a highlight. Friendly, all-ages, professional finish. No text, no letters, no numbers, no logos, no watermark.
```

Este núcleo não cita artista, estúdio nem obra. Descreva sempre a luz, a cor e o traço que você quer.

<a id="cenario"></a>
### Cenário

```text
Visual novel background, 16:9 widescreen. Oblique two-point perspective, three depth layers (foreground, middle, background), one clear light source, cool shadows against warm light, lived-in details in natural places. Keep the lower third and the centre calm and open for characters and a dialogue box. Empty scene, no people. The city is never identified.
```

<a id="cg"></a>
### CG

```text
Full-screen event illustration for a visual novel, 16:9 widescreen, cinematic framing with one clear focal point. Keep the bottom quarter simple for a dialogue box. All characters are adults over 20 in everyday office clothes, natural poses, nothing sexualised. Match the attached character references exactly: hair, clothes, colours and proportions. The intern's face is never visible.
```

<a id="sprite"></a>
### Sprite

```text
Single visual novel character sprite, one adult person, thigh-up, facing three-quarters toward the viewer, full head and arms inside the frame with comfortable margins, natural relaxed pose, everyday office clothes, nothing sexualised. Flat solid pure green background (#00FF00), no shadow on the background, no green in the character, no objects touching the edges.
```

<a id="objeto"></a>
### Objeto e ícone

```text
Isolated game prop illustration, centred with generous margins, same ink outline and cel shading as the characters, soft light from the upper left. Flat solid pure green background (#00FF00), no shadow on the background, no green in the object.
```

O dragão, o Santo Bug e as folhas com vários objetos usam o mesmo bloco. Corte a folha depois.

<a id="guia"></a>
### Guia Mangá

```text
Wordless educational manga page, one sheet divided into a strict 2 by 2 grid of four equal 16:9 frames, read left to right and top to bottom, thin navy frame borders (#1A233A), equal gutters. Warm cream paper background (#FAF6EE), light radial speed lines only where there is surprise. Recurring mascot: a small round white calico kitten with orange patches on its ears and tail, two legs, very expressive face, no clothes unless described. Simple props, one idea per frame, large readable shapes. Allowed symbols: arrows, check mark, cross, question mark. No letters, no words, no numbers, no speech balloons with text.
```

Teste de clareza: sem a legenda, a sequência ainda precisa fazer sentido.

<a id="som"></a>
### Som

Não há prompt em inglês. Cada item descreve o clima, em português, para quem compõe, sintetiza (`tools/make_bgm.py`, `tools/make_sfx.py`) ou procura uma faixa com licença livre. Nunca peça "no estilo de" alguém.

### Prompt negativo

```text
Comum: text, letters, words, numbers, logo, brand, watermark, signature, photorealistic, 3d render, blurry, lowres, muddy colors, bad anatomy, bad hands, extra fingers, extra limbs
Cenário, some: people, crowd, silhouette, flat frontal wall, symmetrical view, sterile office, national flag, readable signs
CG, some: child, teenager, school uniform, revealing clothes, cleavage, suggestive pose, kissing, face of the man, duplicated character
Sprite, some: child, teenager, school uniform, revealing clothes, suggestive pose, multiple people, cropped head, cut off arms, complex background, gradient background, drop shadow, green clothes
Objeto, some: hands (unless described), people, table, background scene, drop shadow
Guia, some: speech bubble, caption, messy sketch, realistic cat, more than four frames, uneven grid
```

## 3. Tamanho, fundo e acabamento

| Tipo | Pasta em `game/` | Tamanho final | Fundo | Como finalizar |
| :-- | :-- | :-- | :-- | :-- |
| Cenário | `images/backgrounds/` | 1920x1080 PNG | cheio | `process_assets.py --mode background` |
| Sprite | `images/characters/` | altura: Yara 950, Lia 920, Dalva 900, Íris 880, Maya 980, Visitante 920 | transparente | gerar em verde `#00FF00`; `--mode sprite --target-height N` |
| Guia Mangá | `images/manga_panels/` | 1280x720 PNG, até 700 KB | papel creme | gerar folha 2x2 (2560x1440), cortar em 4, `--mode manga_panel`, reduzir a 256 cores |
| CG *(pasta proposta)* | `images/cg/` | 1920x1080 PNG | cheio | `--mode background` serve |
| Objeto *(pasta proposta)* | `images/props/` | altura de 400 a 800 PNG | transparente | `--mode sprite` com a altura desejada |
| Ícone de chat *(pasta proposta)* | `images/avatars/` | 256x256 PNG | círculo de cor | cortar da folha |
| Música e efeito | `audio/bgm/`, `audio/sfx/` | OGG Vorbis | não se aplica | citar o caminho no `CREDITS.md` |
| Voz | `audio/voice/<personagem>_<tag>.ogg` | OGG, até 2 s | não se aplica | crédito por voz |

**Corte da folha do guia** (N muda por quadro): `ffmpeg -i sheet.png -vf "scale=2560:1440,crop=1280:720:X:Y" out.png`, com X:Y igual a `0:0`, `1280:0`, `0:720` e `1280:720`. Se a grade sair torta, corte à mão.

As alturas de Íris e Maya são proposta. A bíblia diz que a Íris tem 1,60 m (6.4).

## 4. Regras de consistência

1. **Sempre da mestre.** Toda expressão nasce da imagem-mestre congelada, nunca da expressão anterior.
2. **Mesma roupa o jogo inteiro.** Exceções do roteiro: Yara sem fone a partir de 6.6 e a camisa da Lia sobre a cafeteira no final E.
3. **Uma ferramenta só** para todos os sprites. Hoje há duas em uso (ver seção 8).
4. **Texto nunca vai na imagem.** Nome, número, carimbo, etiqueta e tela são escritos pelo jogo, em 3 idiomas. Deixe a área vazia.
5. **Linha do telão:** desenhada pelo jogo sobre `pixelneko_lobby_blank`. Ela cai, treme, para e sobe sem precisar de uma arte por capítulo.
6. **Uma cafeteira só.** A copa é desenhada como o outro lado do balcão do lobby: mesma máquina prateada, mesmas canecas coloridas.
7. **Variação de luz é edição** da imagem-base, com a mesma câmera. Noite e chuva não são cenários novos.
8. **O protagonista não tem rosto.** Ele não tem sprite no projeto. Nos CGs aparece de costas, em mãos ou ombro.
9. **Bento, Dora e ZecaPudim não têm rosto.** Só ícone de objeto. A Dona Nanci também não: nos guias, quem usa o xale é o gatinho.
10. **Quem é adulto parece adulto.** Todas têm mais de 20 anos. Roupa de escritório, pose natural, romance por gesto.
11. **Nome de arquivo neutro.** `ch05_cg1`, `end_cg3`, `last_detail_2`. Nada de "bots", "traição" ou nome de casal.
12. **Sem marca, bandeira ou cidade reconhecível.** A ilha do Cap. 2 é um desenho inventado.
13. **Conferir antes de aceitar:** mãos, número de pessoas, quantidade de objetos pedida, borda verde do recorte, letras falsas em telas e papéis. Depois, `tools/verify_sprite_consistency.py --mode pose`.
14. **Texto alternativo:** todo CG, objeto com pista e quadro de guia precisa de uma descrição nos 3 idiomas. O prompt serve de rascunho.

## 5. Regra do projeto sobre arte gerada por IA

O projeto permite, com condições já escritas em `CREDITS.md` e nos specs:
- registrar no `CREDITS.md` cada arquivo e a ferramenta que o fez;
- declarar conteúdo gerado por IA na página do itch.io e na Steam;
- conferir os termos comerciais do plano de cada ferramenta **antes de publicar** (ainda em aberto);
- não copiar personagem, logo ou estilo de obra existente.

## 6. Fichas das personagens

<a id="yara"></a>
### Yara · visual já definido

**Identidade:** rabo de cavalo alto azul-marinho, fone preto no pescoço, jaqueta marinho com friso ciano. **Silhueta:** vertical, com o rabo de cavalo saindo para trás. **Cor dominante:** marinho e ciano. **Situação:** 6 expressões no jogo, como arte MVP. Referência: `tools/masters/yara_master.jpg`.

**Prompt-base** · + estilo comum: Sprite

> Adult woman in her mid-20s, senior data engineer and tech lead. Straight dark-navy hair in a neat high ponytail with soft side bangs, sharp dark grey eyes, composed and slightly ironic presence. Dark-navy zip jacket with thin cyan piping, open over a plain cream top, dark trousers. Matte-black over-ear headphones resting around her neck. One hand relaxed at her side. Calm, slightly cool neutral expression.

**Expressões** (trocar a última frase do prompt-base):

| Arquivo | Pose e rosto |
| :-- | :-- |
| `yara_neutral` | Calm, slightly cool neutral expression, weight on one leg. |
| `yara_smug` | Arms loosely crossed, one eyebrow raised, small confident smirk. |
| `yara_blush` | One hand adjusting an ear cup, eyes escaping to the side, blush across the nose, tight embarrassed mouth. |
| `yara_shock` | Leaning back with both hands half raised, eyes wide with small pupils, mouth open in comic horror. |
| `yara_explaining` | One finger raised, focused and clear gaze, mouth slightly open mid-sentence. |
| `yara_happy` | Shoulders relaxed, rare small genuine smile, softened eyes, quiet pride. |

Novas: `yara_sad` (pronto no jogo em 2026-12-29, prompt no [Cap. 4](ch04.md)); o conjunto sem fone (7 expressões), no [Cap. 6](ch06.md).

<a id="lia"></a>
### Lia · visual já definido

**Identidade:** mecha ciano e rosa, camisa xadrez aberta, camiseta com gato de pixel. **Silhueta:** solta e larga, cabelo no ombro com pontas para fora. **Cor dominante:** rosa e marrom quente. **Situação:** 5 expressões no jogo, como arte MVP. Referência: `tools/masters/lia_master.jpg`.

**Prompt-base** · + estilo comum: Sprite

> Adult woman in her early 20s, Python backend developer. Messy shoulder-length dark-brown hair with one cyan-and-pink streak beside her face, bright amber eyes, energetic and welcoming presence. Open navy-and-pink plaid shirt with the sleeves a little too long, over a cream T-shirt with a tiny pixel cat, blue jeans. One hand near her hip, as if about to start talking. Friendly relaxed smile.

**Expressões** (trocar a última frase do prompt-base):

| Arquivo | Pose e rosto |
| :-- | :-- |
| `lia_neutral` | Friendly relaxed smile, head slightly tilted. |
| `lia_excited` | Both fists up, sparkling eyes, huge open smile. |
| `lia_grin` | Peace sign beside a winking eye, mischievous cat-like grin. |
| `lia_panic` | Both hands on her head, wavy open mouth, one sweat drop. |
| `lia_explaining` | One open hand drawing something in the air, bright mentor smile, mouth open. |

Novas: `lia_blush` e `lia_sad` (prontos no jogo em 2026-12-29, prompts no [Cap. 2](ch02.md)).

<a id="dalva"></a>
### Dalva · visual completo em 2026-12-30 (mestre + 4/4 expressões no jogo)

**Identidade:** uns 60 anos ("cinquenta e nove"), cabelo castanho-escuro curto com fios grisalhos, batom vermelho, lápis amarelo atrás da orelha, pano de prato creme dobrado no ombro e avental bordô sobre blusa creme de gola e calça marinho. **Silhueta:** firme, postura de quem manda no balcão da padaria. **Cor dominante:** bordô e creme. **Situação:** mestre `tools/masters/dalva_master.jpg` congelada e todas as 4 expressões (`dalva_neutral`, `dalva_grin`, `dalva_stern`, `dalva_quiet`) no jogo.

**Prompt-base** · + estilo comum: Sprite

> Adult woman around 60 years old, charismatic owner of a neighborhood corner bakery counter. Warm medium-light tan skin, dignified laugh lines around her eyes and mouth, short neat dark-brown hair streaked with silver-grey, observant dark brown eyes, classic bright red lipstick, a wooden yellow pencil tucked behind one ear. Crisp warm-cream collared short-sleeve blouse (#FAF6EE), clean folded white cotton dish towel draped neatly over one shoulder, sturdy burgundy-red cotton bib apron (#9F2D3A), dark-navy trousers (#1A233A). Relaxed upright posture, one hand near her apron pocket. Observant measuring look with a small confident closed-mouth smile.

**Expressões** (usar `tools/masters/dalva_master.jpg` como referência e trocar a última frase):

| Arquivo | Pose e rosto | Situação |
| :-- | :-- | :-- |
| `dalva_neutral` | Relaxed upright posture, observant measuring look, small confident closed-mouth smile. | no jogo |
| `dalva_grin` | One index finger pointed playfully upward, other hand on hip, bright sparkling eyes with happy laugh lines, wide victorious smile. | no jogo |
| `dalva_stern` | One hand firmly on her hip, one eyebrow sharply raised, piercing steady eyes, firm pressed closed red lips. | no jogo |
| `dalva_quiet` | Holding a plain dark-navy smartphone gently at waist/chest level (no text on screen), looking down at the phone instead of the viewer, softened eyebrows, quiet closed mouth, no tears. | no jogo |

<a id="iris"></a>
### Íris · visual completo em 2026-12-30 (`tools/masters/iris_master.jpg`; 6/6 expressões no jogo)

**Ideia:** uma pessoa arrumada como uma gaveta. Tudo reto, fechado e no lugar, até ela gostar de alguém. **Silhueta:** baixa (1,60 m), adulta e geométrica. O sprite corta na coxa, então a diferença está da cintura para cima: chanel reto como capacete, ombros retos, gola fechada e as mãos juntas na frente. **Cor dominante:** mostarda e cobre, que nenhuma das outras usa. **Marcas:** óculos redondos finos, caneta atrás da orelha, rolinho de etiquetas em branco preso a um cordão. **Cores:** pele `#F3D9C4`, olhos `#8A7B3F`, cabelo `#9A4A2C`, cardigã `#D99A1F`, camisa `#FAF6EE`, saia `#1A233A`, óculos `#8C6D3F` (latão; o dourado fica só para SSR). **De costas:** a linha reta do chanel na nuca e o cordão das etiquetas.

**Prompt-base** · + estilo comum: Sprite

> Adult woman in her late 20s with clearly mature adult proportions and face, short in height, database administrator. Fair warm skin. Blunt chin-length copper-red bob with perfectly straight full bangs, calm hazel eyes behind round thin dark-brass glasses, a pen behind one ear. Mustard cardigan fully buttoned over a white collared shirt, long straight navy skirt, a small roll of blank paper labels hanging from a cord around her neck. Very upright posture, square shoulders, hands folded in front of her at waist height. Polite small closed smile that could be a welcome or a warning.

**Expressões** (trocar a última frase do prompt-base):

| Arquivo | Pose e rosto | Onde aparece |
| :-- | :-- | :-- |
| `iris_neutral` | Hands folded, polite small closed smile that could be a welcome or a warning. | "Primeiro: boa tarde." |
| `iris_explaining` | One finger raised as if numbering a list, clear steady gaze, mouth slightly open. | listas e aulas de SQL |
| `iris_happy` | Holding one blank label with both hands near her chest, eyes curved, small honest smile. | catalogar algo que ama |
| `iris_panic` | Perfectly still body, only the eyes huge behind the glasses, one hand frozen in mid-air, colour gone from her face. | caneca sem porta-copo |
| `iris_blush` | Holding the frame of her glasses with two fingers, blush up to the ears, looking at a point beside the viewer. | afinidade |
| `iris_sad` | One hand resting on the label roll, eyes lowered, smile kept in place out of politeness. | caixas, 6.5 |

**Se não aprovar:** manter silhueta e óculos, trocar mostarda por verde-escuro e o ruivo por cabelo preto preso em coque. Perde contraste com a Yara.

<a id="maya"></a>
### Maya · visual completo em 2026-12-30 (`tools/masters/maya_master.jpg`; 6/6 expressões no jogo)

**Ideia:** uma pessoa que parece trazer o próprio clima. Tudo comprido, solto e lento. **Silhueta:** a mais alta das quatro; o sprite corta na coxa, então a diferença está da cintura para cima: trança frouxa e grossa caindo no peito, gola alta larga, lapelas caídas e mangas compridas que cobrem metade das mãos. **Cor dominante:** azul-claro e lilás acinzentado, com pele morena clara. **Marcas:** olhos de sono, notebook fino aberto sobre o antebraço, presilha de concha. **Cores:** cabelo `#B4A7C7`, casaco `#BFE3F5`, gola `#FAF6EE`, calça `#1A233A`, olhos `#5F8C95`, presilha `#F472B6`. O guarda-chuva **não** entra no sprite (ver seção 8).

**Prompt-base** · + estilo comum: Sprite

> Tall adult woman in her late 20s, analytics engineer. Light brown skin, very long ash-lilac hair in one loose low braid over the front of her shoulder, sleepy grey-teal eyes, a small pink shell hair clip. Long open pale sky-blue coat with wide drooping lapels and loose sleeves covering half of her hands, over a cream slouchy turtleneck, wide navy trousers. A slim plain laptop rests open on her forearm like a tray. Unhurried posture, head slightly tilted. Calm unreadable look, as if listening to the weather.

**Expressões** (trocar a última frase do prompt-base):

| Arquivo | Pose e rosto | Onde aparece |
| :-- | :-- | :-- |
| `maya_neutral` | Head slightly tilted, calm unreadable look, as if listening to the weather. | quase sempre |
| `maya_explaining` | Free hand drawing a slow wave in the air, curious eyes, mouth open in a question. | perguntas e aulas |
| `maya_happy` | Eyes almost closed, a slow small smile that arrives late. | pequenas vitórias |
| `maya_shock` | Same quiet body, eyes fully open for once, lips parted, one loose strand of hair out of place. | quando erra uma leitura |
| `maya_blush` | Laptop half closed and held against her chest, soft blush, looking straight at the viewer without a sentence ready. | afinidade |
| `maya_sad` | Looking down at the laptop without reading it, free hand holding the end of her braid. | 4.3, 6.5 |

**Se não aprovar:** manter altura, trança e casaco, trocar o lilás por castanho-claro. Fica mais comum e mais perto da Lia.

### Protagonista · sem sprite

O projeto não prevê sprite dele, e o nome é editável. Por isso o rosto nunca aparece. **PROPOSTA para os CGs, falta o criador aprovar:** adulto de 20 e poucos anos, cabelo castanho-escuro curto, moletom cinza-azulado liso, crachá com cordão ciano. Sempre de costas, em ombro ou em mãos. Os prompts já trazem essa descrição.

### As quatro lado a lado

| | Yara | Lia | Íris | Maya |
| :-- | :-- | :-- | :-- | :-- |
| Altura do sprite | 950 | 920 | 880 | 980 |
| Forma | vertical, afiada | solta, aberta | reta, fechada | longa, caída |
| Cabelo | marinho, rabo alto | castanho, ombro, mecha | cobre, chanel | lilás cinza, trança longa |
| Cor que se vê de longe | marinho e ciano | rosa xadrez | mostarda | azul-claro |
| Na mão | fone | café, adesivos | etiqueta | notebook |

**Teste rápido:** corte na coxa, como no jogo, e pinte as quatro silhuetas de preto. Se duas se confundirem, o visual volta para ajuste.

## 7. Totais

> Contagem de antes da arte dos Caps. 1 e 2. A situação atual de cada arquivo está nas tabelas de cada capítulo.

Contados a partir das tabelas "Assets novos" dos capítulos. Reaproveitados não entram. **1 asset** é uma linha da tabela; **arquivos** é quantos PNG ou OGG ela pede.

### Por tipo

| Tipo | Assets | Existe | Placeholder | Falta | Essencial | Bom ter | Arquivos | Já no disco |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| cenário | 19 | 0 | 2 | 17 | 12 | 7 | 27 | 2 |
| CG | 19 | 0 | 0 | 19 | 15 | 4 | 19 | 0 |
| sprite/expressão nova | 8 | 0 | 2 | 6 | 8 | 0 | 34 | 11 |
| objeto/ícone | 12 | 0 | 0 | 12 | 5 | 7 | 26 | 0 |
| painel Guia Mangá | 87 | 0 | 0 | 87 | 82 | 5 | 348 | 0 |
| som/música | 18 | 1 | 2 | 15 | 8 | 10 | 63 | 7 |
| **Total** | **163** | **1** | **6** | **156** | **130** | **33** | **517** | **20** |

### Por capítulo

| Capítulo | Assets | Existe | Placeholder | Falta | Essencial | Bom ter | Arquivos | Já no disco |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Cap. 1 | 37 | 1 | 6 | 30 | 30 | 7 | 125 | 20 |
| Cap. 2 | 25 | 0 | 0 | 25 | 22 | 3 | 78 | 0 |
| Cap. 3 | 25 | 0 | 0 | 25 | 19 | 6 | 88 | 0 |
| Cap. 4 | 16 | 0 | 0 | 16 | 13 | 3 | 57 | 0 |
| Cap. 5 | 14 | 0 | 0 | 14 | 12 | 2 | 41 | 0 |
| Cap. 6 | 19 | 0 | 0 | 19 | 14 | 5 | 60 | 0 |
| Cap. 7 | 18 | 0 | 0 | 18 | 13 | 5 | 55 | 0 |
| Finais | 9 | 0 | 0 | 9 | 7 | 2 | 13 | 0 |
| **Total** | **163** | **1** | **6** | **156** | **130** | **33** | **517** | **20** |

### Tipo em cada capítulo

| Capítulo | Cenário | CG | Sprite | Objeto | Guia | Som | Total |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Cap. 1 | 8 | 2 | 2 | 3 | 14 | 8 | 37 |
| Cap. 2 | 2 | 2 | 1 | 1 | 17 | 2 | 25 |
| Cap. 3 | 3 | 2 | 1 | 2 | 15 | 2 | 25 |
| Cap. 4 | 1 | 2 | 2 | 1 | 9 | 1 | 16 |
| Cap. 5 | 2 | 2 | 0 | 1 | 9 | 0 | 14 |
| Cap. 6 | 2 | 2 | 1 | 2 | 11 | 1 | 19 |
| Cap. 7 | 1 | 2 | 0 | 1 | 12 | 2 | 18 |
| Finais | 0 | 5 | 1 | 1 | 0 | 2 | 9 |
| **Total** | **19** | **19** | **8** | **12** | **87** | **18** | **163** |

O Cap. 1 parece maior porque recebe o que já existe do Cap. 0 e os cenários usados até o fim. Uma linha só conta como "placeholder" mesmo quando parte dos arquivos dela falta (ex.: a sala de dados tem o dia, falta a noite). Os 12 painéis do Cap. 0 ficam fora desta conta.

**Atualização (2027-01-02):** todas as imagens de cenário, ilustração, sprite e objeto dos Caps. 3 a 7 e dos finais, e os quadros do Guia Mangá, estão em `game/images/`. As contagens acima são de 2026-12-27; vale a coluna Situação de cada capítulo.

**Só o Essencial que falta:** 10 cenários; 15 CGs; 6 linhas de sprite; 5 objetos; 82 guias; 5 sons.

## 8. Escopo e pontos abertos

**Nada é cortado (criador, 2026-12-28).** "Bom ter" quer dizer só que o asset é feito por último, nesta ordem: guias, CG, cenários só de Bond Event, objetos e vozes.

**Guias que podem usar outro no lugar:**

| Guia "Bom ter" | Use no lugar |
| :-- | :-- |
| Datas em SQL (3.7) | Datas (2.5) |
| Soma acumulada (4.3) | Laço e placar do Cap. 0 (`ch00_p5` a `ch00_p8`) |
| select no Spark (7.1) | SELECT (3.1) |
| groupBy no Spark (7.2) | GROUP BY (3.4) |
| join no Spark (7.4) | INNER JOIN (3.5) e JOIN que multiplica (3.6) |

**Cenário "Bom ter" sem arte:** padaria, pastel e fliperama usam a calçada; cabine e karaokê usam o corredor; depósito usa o arquivo; escada usa o corredor.

**Conflitos entre roteiro e arte (nada foi mudado; o criador decide):**

1. **Pastas novas.** A pipeline não prevê CG, objeto nem ícone. As pastas `cg/`, `props/` e `avatars/` são proposta.
2. **Quatro arquivos por guia.** A tela do Guia Mangá mostra 4 quadros, um arquivo por quadro. São 348 arquivos novos; no limite de 700 KB, até 238 MB.
3. **Fone da Yara.** O sprite mostra um fone de arco, sem fio visível. Em 1.6 "o cabo pende solto" e no final dela "o fio é curto" e cada um fica com um lado. O CG resolve com o fone aberto entre os dois e um cabo curto.
4. **Guarda-chuva da Maya (acertado).** O de 4.1 e 4.2 era emprestado da portaria. No Bond Maya 3 ela já devolveu e não decide qual comprar.
5. **Cafeteira.** Está no lobby (Cap. 0 e 1.1) e na copa (2.3 em diante). Por isso a copa fica no mesmo andar, do outro lado do balcão (regra 6 da seção 4).
6. **Andares (acertado).** Portaria no térreo; lobby e copa no 1º andar; sala de dados, servidores, reunião e corredor de vidro no 2º; arquivo da Íris no 3º.
7. **Cidade.** `prompts.md` pede um estúdio em Tóquio. O roteiro tem padaria, pastel, coxinha e cobrador de ônibus. Aqui a cidade fica sem nome.
8. **Estilo por obra.** `prompts.md` cita animes e um estúdio como referência. Este arquivo não cita. Os dois precisam ficar iguais.
9. **Dourado (acertado).** `prompts.md` agora usa o oficial, `#F5B82E`.
10. **Gatinho dos guias.** No Cap. 0 ele é calico em quase todos os quadros vistos e rajado em `ch00_p2`. Aqui vale o calico.
11. **Duas ferramentas de imagem** em uso (NovelAI e Nano Banana). O risco "Frankenstein Visual" segue aberto em `game-concept`.
12. **Visual e tags de voz de Íris e Maya:** nomes aprovados em 2026-12-27. Conceito visual aprovado em 2026-12-28, com ajustes. O criador ainda aprova a primeira imagem de cada uma antes das expressões.
13. **Ordem dos guias (aprovada em 2026-12-27).** São 87 no jogo; produzir primeiro só os 14 do Cap. 1.
