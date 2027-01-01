## Gerenciador Inteligente de Assets & Placeholders (Fases 2B–4)
## Se o PNG definitivo existir em game/images/..., ele é carregado automaticamente;
## caso contrário, exibe o placeholder padronizado sem nunca quebrar o jogo.

init offset = -1

init python:
    def dj_asset(path, placeholder):
        """Carrega o PNG definitivo se existir em game/, senão usa o placeholder seguro."""
        if renpy.loadable(path):
            return path
        return placeholder

## Cenários (1920x1080) --------------------------------------------------------

image bg pixelneko_lobby = dj_asset(
    "images/backgrounds/pixelneko_lobby.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_INK),
        (40, 40), Solid(DJ_PAPER),
        (60, 60), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • PIXELNEKO STUDIOS — LOBBY\n(Open House • Pôsteres de Starlight Chronicles)", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
        (120, 250), Text("Substituir por: game/images/backgrounds/pixelneko_lobby.png (1920x1080)", size=26, color=DJ_CYAN, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_data_room = dj_asset(
    "images/backgrounds/pixelneko_data_room.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_DARK_BG),
        (40, 40), Solid(DJ_CYAN),
        (52, 52), Solid(DJ_DARK_SURFACE),
        (120, 120), Text("BG PLACEHOLDER • PIXELNEKO STUDIOS — SALA DE DADOS\n(Monitores, gráficos de retenção e canecas de café)", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
        (120, 250), Text("Substituir por: game/images/backgrounds/pixelneko_data_room.png (1920x1080)", size=26, color=DJ_PINK, xsize=1640, substitute=False),
    ),
)

## Cap. 1: mapa, padaria e quarto ------------------------------------------------

image bg corner_bakery = dj_asset(
    "images/backgrounds/corner_bakery.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_BAKERY),
        (120, 120), Text("BG PLACEHOLDER • PADARIA DA ESQUINA", size=44, color=DJ_INK, xsize=1640, substitute=False),
    ),
)

image bg player_bedroom = dj_asset(
    "images/backgrounds/player_bedroom.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • QUARTO DO PROTAGONISTA (DE DIA)", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_corridor = dj_asset(
    "images/backgrounds/pixelneko_corridor.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • CORREDOR DE VIDRO", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_meeting_room = dj_asset(
    "images/backgrounds/pixelneko_meeting_room.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • SALA DE REUNIÃO (COM A CAIXINHA DE SOM)", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_server_room = dj_asset(
    "images/backgrounds/pixelneko_server_room.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • SALA DE SERVIDORES", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_break_room = dj_asset(
    "images/backgrounds/pixelneko_break_room.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • COPA", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_break_room_day = dj_asset("images/backgrounds/pixelneko_break_room_day.png", "bg pixelneko_break_room")

## O telão vem apagado na arte da noite: a linha dos jogadores (`lobby_player_line`) entra por cima.
image bg pixelneko_lobby_night = dj_asset(
    "images/backgrounds/pixelneko_lobby_blank_night.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg pixelneko_lobby", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
        (0, 0), "images/backgrounds/pixelneko_lobby_night_window.svg",
    ),
)

image bg pixelneko_stairwell = dj_asset(
    "images/backgrounds/pixelneko_stairwell.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_PLACEHOLDER_NAVY),
        (120, 120), Text("BG PLACEHOLDER • ESCADA DE EMERGÊNCIA", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_rooftop = dj_asset(
    "images/backgrounds/pixelneko_rooftop.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_CYAN_PALE),
        (0, 760), Solid(DJ_PAPER_BORDER),
        (120, 120), Text("BG PLACEHOLDER • TERRAÇO (CAIXA D'ÁGUA E VARAL)", size=44, color=DJ_INK, xsize=1640, substitute=False),
    ),
)

image bg pixelneko_data_room_night = dj_asset(
    "images/backgrounds/pixelneko_data_room_night.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg pixelneko_data_room", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

image bg corner_bakery_rain = dj_asset(
    "images/backgrounds/corner_bakery_rain.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg corner_bakery", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

image bg pixelneko_corridor_night = dj_asset(
    "images/backgrounds/pixelneko_corridor_night.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg pixelneko_corridor", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

image bg pixelneko_break_room_dim = dj_asset(
    "images/backgrounds/pixelneko_break_room_dim.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg pixelneko_break_room", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

image bg pixelneko_meeting_room_night = dj_asset(
    "images/backgrounds/pixelneko_meeting_room_night.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg pixelneko_meeting_room", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

image bg player_bedroom_night = dj_asset(
    "images/backgrounds/player_bedroom_night.png",
    Composite(
        (1920, 1080),
        (0, 0), Transform("bg player_bedroom", matrixcolor=TintMatrix(DJ_NIGHT_TINT)),
    ),
)

## Ilustrações (CG) --------------------------------------------------------------

## A arte definitiva traz a Lia sentada no chão: nenhum sprite entra por cima.
image cg ch01_clothesline = dj_asset(
    "images/cg/ch01_clothesline.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_CYAN_PALE),
        (0, 300), Solid(DJ_INK, ysize=6),
        (160, 300), Solid(DJ_PAPER, xsize=220, ysize=150),
        (500, 300), Solid(DJ_PAPER, xsize=220, ysize=150),
        (840, 300), Solid(DJ_PAPER, xsize=220, ysize=150),
        (1180, 300), Solid(DJ_PAPER, xsize=220, ysize=150),
        (1520, 300), Solid(DJ_PAPER, xsize=220, ysize=150),
        (120, 120), Text("CG PLACEHOLDER • O VARAL DAS FICHAS", size=44, color=DJ_INK, xsize=1640, substitute=False),
    ),
)

## A arte definitiva traz a Yara segurando a porta: nenhum sprite entra por cima.
image cg ch01_elevator_door = dj_asset(
    "images/cg/ch01_elevator_door.png",
    Composite(
        (1920, 1080),
        (0, 0), Solid(DJ_INK),
        (560, 0), Solid(DJ_PAPER_BORDER, xsize=800, ysize=1080),
        (900, 0), Solid(DJ_INK, xsize=8, ysize=1080),
        (120, 120), Text("CG PLACEHOLDER • A PORTA DO ELEVADOR", size=44, color=DJ_PAPER, xsize=1640, substitute=False),
    ),
)

## Nas ilustrações do Capítulo 2 as personagens já aparecem: nenhum sprite entra por cima.
## A conta que a Lia anotou às 3h07 é escrita pelo jogo, para ser a mesma em todas as imagens.
define DJ_LID_NOTE = "118 → 458"

init python:
    def dj_lid_note(size, center, tilt):
        """A anotação da tampa, centrada em `center` e inclinada junto com o papelão."""
        note = Text(DJ_LID_NOTE, size=size, bold=True, color=DJ_INK, substitute=False)
        return Transform(note, rotate=tilt, anchor=(0.5, 0.5), pos=center)

    def dj_ch02_cg(file_name, placeholder_text, note):
        """Ilustração do Capítulo 2 com a anotação da tampa por cima."""
        placeholder = Composite(
            (1920, 1080),
            (0, 0), Solid(DJ_INK),
            (120, 120), Text("CG PLACEHOLDER • " + placeholder_text, size=44, color=DJ_PAPER, xsize=1640, substitute=False),
        )
        return Fixed(dj_asset("images/cg/" + file_name, placeholder), note, xysize=(1920, 1080))

image cg ch02_cg1 = dj_ch02_cg("ch02_cg1.png", "A LUZ APAGA A CADA DEZ MINUTOS", dj_lid_note(28, (1010, 640), -4))
image cg ch02_cg1_wave = dj_ch02_cg("ch02_cg1_wave.png", "A LUZ APAGA A CADA DEZ MINUTOS (ACENANDO)", dj_lid_note(28, (1087, 648), 4))
image cg ch02_cg2 = dj_ch02_cg("ch02_cg2.png", "A TAMPA DA PIZZA", dj_lid_note(34, (430, 640), -9))

## Objetos ----------------------------------------------------------------------

transform prop_center:
    align (0.5, 0.3)

image pizza_lid = dj_asset("images/props/pizza_lid.png", Solid(DJ_PAPER_BORDER, xsize=560, ysize=600))

## A conta que a Lia anotou às 3h07: o jogo escreve por cima da tampa em branco.
image pizza_lid_marked = Fixed(
    "pizza_lid",
    Text(DJ_LID_NOTE, size=84, color=DJ_INK, align=(0.5, 0.45), substitute=False),
    fit_first=True,
)

init python:
    def dj_tape_closeup(floor_path):
        """A fita vista de perto, no chão da copa: um quadro com o piso do próprio cenário."""
        floor = Transform(dj_asset(floor_path, Solid(DJ_PAPER_BORDER, xysize=(1920, 1080))), crop=(900, 850, 550, 225), xysize=(1100, 450))
        return Fixed(
            Solid(DJ_INK),
            Transform(floor, pos=(6, 6)),
            Transform(dj_asset("images/props/tape_arc.png", Solid(DJ_INK, xysize=(960, 80))), pos=(76, 48)),
            Transform(Text("2 m", size=40, bold=True, color=DJ_INK, substitute=False), rotate=-9, anchor=(0.5, 0.5), pos=(928, 368)),
            xysize=(1112, 462),
        )

image tape_arc = dj_tape_closeup("images/backgrounds/pixelneko_break_room_day.png")
image tape_arc night = dj_tape_closeup("images/backgrounds/pixelneko_break_room_dim.png")

image projector = dj_asset("images/props/projector.png", Solid(DJ_PAPER_BORDER, xsize=620, ysize=340))

image world_map_floor = dj_asset("images/props/world_map_floor.png", Solid(DJ_PAPER, xsize=1100, ysize=700))

## A linha dos jogadores no telão do lobby à noite: lisa, sem subir nem descer.
image lobby_player_line = Solid(DJ_CYAN, xsize=298, ysize=4)

## Em cima da mesa da sala de reunião
transform projector_on_table:
    pos (900, 560)
    zoom 0.4

transform lobby_screen_line:
    pos (1110, 470)

## A luz do lobby apagada: cobre o cenário e as personagens, nunca a caixa de texto.
image lights_out = Transform(Solid(DJ_INK), alpha=0.88)

## Sprites Dalva (4 expressões) --------------------------------------------------

image dalva neutral = dj_asset(
    "images/characters/dalva_neutral.png",
    Composite(
        (520, 900),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_DALVA),
        (44, 60), Text("DALVA\n(neutral)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

image dalva grin = dj_asset(
    "images/characters/dalva_grin.png",
    Composite(
        (520, 900),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_DALVA),
        (44, 60), Text("DALVA\n(grin)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

image dalva stern = dj_asset(
    "images/characters/dalva_stern.png",
    Composite(
        (520, 900),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_DALVA),
        (44, 60), Text("DALVA\n(stern)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

image dalva quiet = dj_asset(
    "images/characters/dalva_quiet.png",
    Composite(
        (520, 900),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_DALVA),
        (44, 60), Text("DALVA\n(quiet)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

## Sprites Yara (6 expressões MVP) ---------------------------------------------

image yara neutral = dj_asset(
    "images/characters/yara_neutral.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_NEUTRAL),
        (44, 60), Text("YARA\n(neutral)", size=42, color=DJ_PAPER, substitute=False),
        (44, 190), Text("Rabo de cavalo alto\nFone no pescoço\nJaqueta startup", size=24, color=DJ_CYAN, substitute=False),
    ),
)

image yara smug = dj_asset(
    "images/characters/yara_smug.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_SMUG),
        (44, 60), Text("YARA\n(smug)", size=42, color=DJ_GOLD, substitute=False),
        (44, 190), Text("Sorriso sarcástico\nsob controle", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image yara blush = dj_asset(
    "images/characters/yara_blush.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_BLUSH),
        (44, 60), Text("YARA\n(blush)", size=42, color=DJ_PINK, substitute=False),
        (44, 190), Text("Corada disfarçando\najeitando o fone", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image yara shock = dj_asset(
    "images/characters/yara_shock.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_SHOCK),
        (44, 60), Text("YARA\n(shock!)", size=42, color=DJ_FAIL, substitute=False),
        (44, 190), Text("VOCÊ VENDEU\nO SSR?!", size=26, color=DJ_PAPER, substitute=False),
    ),
)

image yara explaining = dj_asset(
    "images/characters/yara_explaining.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_EXPLAINING),
        (44, 60), Text("YARA\n(explaining)", size=42, color=DJ_CYAN, substitute=False),
        (44, 190), Text("Modo Guia Mangá\nprecisão técnica", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image yara happy = dj_asset(
    "images/characters/yara_happy.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PASS),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_HAPPY),
        (44, 60), Text("YARA\n(happy)", size=42, color=DJ_PASS, substitute=False),
        (44, 190), Text("Aprovação discreta\norgulho contido", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image yara sad = dj_asset(
    "images/characters/yara_sad.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_NEUTRAL),
        (44, 60), Text("YARA\n(sad)", size=42, color=DJ_CYAN, substitute=False),
        (44, 190), Text("Cansada, sem armadura\nmão no fone", size=24, color=DJ_PAPER, substitute=False),
    ),
)

## Sprites Yara sem fone (Cap. 6.6+, 7 expressões) -----------------------------

image yara nophones neutral = dj_asset(
    "images/characters/yara_nophones_neutral.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_NEUTRAL),
        (44, 60), Text("YARA (sem fone)\n(neutral)", size=38, color=DJ_PAPER, substitute=False),
    ),
)

image yara nophones smug = dj_asset(
    "images/characters/yara_nophones_smug.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_SMUG),
        (44, 60), Text("YARA (sem fone)\n(smug)", size=38, color=DJ_GOLD, substitute=False),
    ),
)

image yara nophones blush = dj_asset(
    "images/characters/yara_nophones_blush.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_BLUSH),
        (44, 60), Text("YARA (sem fone)\n(blush)", size=38, color=DJ_PINK, substitute=False),
    ),
)

image yara nophones shock = dj_asset(
    "images/characters/yara_nophones_shock.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_SHOCK),
        (44, 60), Text("YARA (sem fone)\n(shock)", size=38, color=DJ_FAIL, substitute=False),
    ),
)

image yara nophones explaining = dj_asset(
    "images/characters/yara_nophones_explaining.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_EXPLAINING),
        (44, 60), Text("YARA (sem fone)\n(explaining)", size=38, color=DJ_CYAN, substitute=False),
    ),
)

image yara nophones happy = dj_asset(
    "images/characters/yara_nophones_happy.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PASS),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_HAPPY),
        (44, 60), Text("YARA (sem fone)\n(happy)", size=38, color=DJ_PASS, substitute=False),
    ),
)

image yara nophones sad = dj_asset(
    "images/characters/yara_nophones_sad.png",
    Composite(
        (540, 950),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_YARA_NEUTRAL),
        (44, 60), Text("YARA (sem fone)\n(sad)", size=38, color=DJ_CYAN, substitute=False),
    ),
)

## Sprites Lia (5 expressões MVP) ----------------------------------------------

image lia neutral = dj_asset(
    "images/characters/lia_neutral.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_NEUTRAL),
        (44, 60), Text("LIA\n(neutral)", size=42, color=DJ_PAPER, substitute=False),
        (44, 190), Text("Mecha colorida\nCamisa xadrez\nNotebook c/ adesivos", size=24, color=DJ_GOLD, substitute=False),
    ),
)

image lia excited = dj_asset(
    "images/characters/lia_excited.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_EXCITED),
        (44, 60), Text("LIA\n(excited!)", size=42, color=DJ_GOLD, substitute=False),
        (44, 190), Text("Energia + café duplo!", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image lia grin = dj_asset(
    "images/characters/lia_grin.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_GRIN),
        (44, 60), Text("LIA\n(grin)", size=42, color=DJ_CYAN, substitute=False),
        (44, 190), Text("Gambiarra em Python\naprovada!", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image lia panic = dj_asset(
    "images/characters/lia_panic.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_PANIC),
        (44, 60), Text("LIA\n(panic!)", size=42, color=DJ_FAIL, substitute=False),
        (44, 190), Text("Quase lá! Checa\na linha vermelha!", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image lia explaining = dj_asset(
    "images/characters/lia_explaining.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_EXPLAINING),
        (44, 60), Text("LIA\n(explaining)", size=42, color=DJ_CYAN, substitute=False),
        (44, 190), Text("Analogia de RPG\nGuia Mangá", size=24, color=DJ_PAPER, substitute=False),
    ),
)

image lia blush = dj_asset(
    "images/characters/lia_blush.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_NEUTRAL),
        (44, 60), Text("LIA\n(blush)", size=42, color=DJ_PINK, substitute=False),
    ),
)

image lia sad = dj_asset(
    "images/characters/lia_sad.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_LIA_NEUTRAL),
        (44, 60), Text("LIA\n(sad)", size=42, color=DJ_CYAN, substitute=False),
    ),
)

## Sprites Íris (6 expressões, Cap. 3+) ----------------------------------------

image iris neutral = dj_asset(
    "images/characters/iris_neutral.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(neutral)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

image iris explaining = dj_asset(
    "images/characters/iris_explaining.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(explaining)", size=42, color=DJ_CYAN, substitute=False),
    ),
)

image iris happy = dj_asset(
    "images/characters/iris_happy.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(happy)", size=42, color=DJ_PASS, substitute=False),
    ),
)

image iris panic = dj_asset(
    "images/characters/iris_panic.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(panic)", size=42, color=DJ_FAIL, substitute=False),
    ),
)

image iris blush = dj_asset(
    "images/characters/iris_blush.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(blush)", size=42, color=DJ_PINK, substitute=False),
    ),
)

image iris sad = dj_asset(
    "images/characters/iris_sad.png",
    Composite(
        (500, 880),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_GOLD),
        (20, 20), Solid(DJ_PLACEHOLDER_IRIS),
        (44, 60), Text("ÍRIS\n(sad)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

## Sprites Maya (6 expressões, Cap. 4+) ----------------------------------------

image maya neutral = dj_asset(
    "images/characters/maya_neutral.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(neutral)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

image maya explaining = dj_asset(
    "images/characters/maya_explaining.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(explaining)", size=42, color=DJ_CYAN, substitute=False),
    ),
)

image maya happy = dj_asset(
    "images/characters/maya_happy.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PASS),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(happy)", size=42, color=DJ_PASS, substitute=False),
    ),
)

image maya shock = dj_asset(
    "images/characters/maya_shock.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_FAIL),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(shock)", size=42, color=DJ_FAIL, substitute=False),
    ),
)

image maya blush = dj_asset(
    "images/characters/maya_blush.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_PINK),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(blush)", size=42, color=DJ_PINK, substitute=False),
    ),
)

image maya sad = dj_asset(
    "images/characters/maya_sad.png",
    Composite(
        (560, 980),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_MAYA),
        (44, 60), Text("MAYA\n(sad)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

## Visitante de costas (Finais) ------------------------------------------------

image visitor back = dj_asset(
    "images/characters/visitor_back.png",
    Composite(
        (520, 920),
        (0, 0), Solid(DJ_INK_GLASS),
        (12, 12), Solid(DJ_CYAN),
        (20, 20), Solid(DJ_PLACEHOLDER_VISITOR),
        (44, 60), Text("VISITANTE\n(de costas)", size=42, color=DJ_PAPER, substitute=False),
    ),
)

## Painéis Guia Mangá do Capítulo 0 (1280x720) ---------------------------------

image manga ch00_p1_input = dj_asset(
    "images/manga_panels/ch00_p1_input.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • PAINEL 1/4: O QUE É UM ALGORITMO?", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("[ ITEM DA MOCHILA (Entrada) ]  --->  [ REGRAS (Processamento) ]  --->  [ AÇÃO (Saída) ]", size=25, color=DJ_CYAN_DEEP, xsize=1140, substitute=False),
        (60, 300), Text("Computador não adivinha intenção: ele executa seus passos exatos na ordem definida.", size=28, color=DJ_INK_MUTED, xsize=1140, substitute=False),
    ),
)

image manga ch00_p2_if_else = dj_asset(
    "images/manga_panels/ch00_p2_if_else.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • PAINEL 2/4: A ENCRUZILHADA IF / ELSE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("Cada item chega com uma etiqueta chamada rarity: 'C', 'R', 'SR' ou 'SSR'.", size=28, color=DJ_CYAN_DEEP, xsize=1140, substitute=False),
        (60, 300), Text("IF (SE) a condição for verdadeira -> aplica a ação.\nELIF / ELSE (SENÃO) -> testa o próximo caminho!", size=28, color=DJ_INK_MUTED, xsize=1140, substitute=False),
    ),
)

image manga ch00_p3_order = dj_asset(
    "images/manga_panels/ch00_p3_order.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • PAINEL 3/4: A PEGADINHA DA ORDEM!", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("As regras rodam DE CIMA PARA BAIXO. A primeira que bater vence!", size=28, color=DJ_PINK_DEEP, xsize=1140, substitute=False),
        (60, 300), Text("Se colocar ELSE no topo, ele engole tudo — inclusive o seu SSR lendário!", size=28, color=DJ_INK_MUTED, xsize=1140, substitute=False),
    ),
)

image manga ch00_p4_spec = dj_asset(
    "images/manga_panels/ch00_p4_spec.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • PAINEL 4/4: CONTRATO DA PIXELNEKO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("• rarity == 'SSR'        -->  'LOCK_SSR' (Trancar!)\n• rarity in ('R', 'SR')  -->  'KEEP' (Guardar)\n• ELSE (resto / 'C')     -->  'SELL' (Vender)", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p5_loop = dj_asset(
    "images/manga_panels/ch00_p5_loop.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAÇO 1/4: UMA CONTA, 200 MIL MOCHILAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("for item in items:\n    # a mesma conta, item por item", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p6_accumulator = dj_asset(
    "images/manga_panels/ch00_p6_accumulator.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAÇO 2/4: O PLACAR", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("total = 0\nfor item in items:\n    total += item['sell_gold']\n# 0 -> 10 -> 35", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p7_loop_trap = dj_asset(
    "images/manga_panels/ch00_p7_loop_trap.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAÇO 3/4: A PEGADINHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("for item in items:\n    total = 0      # zera todo round!\n    return total   # sai no 1º item!", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p8_filter_sum = dj_asset(
    "images/manga_panels/ch00_p8_filter_sum.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAÇO 4/4: O PORTEIRO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("for item in items:\n    if item['rarity'] == 'C':\n        total += item['sell_gold']", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p9_test_case = dj_asset(
    "images/manga_panels/ch00_p9_test_case.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TESTES 1/4: ENTRADA + ESPERADO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("count_ssr(mochila_toda)  esperado 1  obtido 1  ✓", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p10_edge_cases = dj_asset(
    "images/manga_panels/ch00_p10_edge_cases.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TESTES 2/4: UM VERDE NÃO BASTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("mochila toda   ✓\nsem SSR        ✗\nvazia          ✓", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p11_read_failure = dj_asset(
    "images/manga_panels/ch00_p11_read_failure.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TESTES 3/4: O ✗ É PISTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("esperado 1, obtido 0  -> condição errada\nsó o 1º item somado   -> return dentro do for", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch00_p12_minimal_fix = dj_asset(
    "images/manga_panels/ch00_p12_minimal_fix.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TESTES 4/4: CONSERTE O MÍNIMO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("1 linha trocada -> rodar tudo de novo\n6/6 ✓ = pronto", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

## Painéis Guia Mangá do Capítulo 1 (1280x720): sem texto na arte final; aqui, um resumo ----

image manga ch01_p1_jars = dj_asset(
    "images/manga_panels/ch01_p1_jars.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • VARIÁVEL 1/4: POTES IGUAIS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("Vários potes iguais, sem etiqueta.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p2_label = dj_asset(
    "images/manga_panels/ch01_p2_label.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • VARIÁVEL 2/4: ETIQUETA E RECHEIO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("snack = \"pudding\"", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p3_print = dj_asset(
    "images/manga_panels/ch01_p3_print.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • VARIÁVEL 3/4: PEDE PELA ETIQUETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("print(snack)    ->  pudding\nprint(\"snack\")  ->  snack", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p4_swap = dj_asset(
    "images/manga_panels/ch01_p4_swap.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • VARIÁVEL 4/4: TROCA O RECHEIO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("snack = \"yogurt\"\nprint(snack)    ->  yogurt", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p5_same_card = dj_asset(
    "images/manga_panels/ch01_p5_same_card.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • F-STRING 1/4: CONVITES IGUAIS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("O mesmo texto sai igual para todo mundo.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p6_window = dj_asset(
    "images/manga_panels/ch01_p6_window.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • F-STRING 2/4: RECORTA UMA JANELA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("f\"...\"   avisa que a frase tem janela\n{{ }      é o recorte", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p7_behind = dj_asset(
    "images/manga_panels/ch01_p7_behind.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • F-STRING 3/4: O VALOR NA JANELA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("level = 7\nf\"You reached level {{level}!\"  ->  You reached level 7!", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p8_own_name = dj_asset(
    "images/manga_panels/ch01_p8_own_name.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • F-STRING 4/4: UMA FRASE, TODO MUNDO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("A frase fica. O que aparece na janela muda.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p9_text_methods = dj_asset(
    "images/manga_panels/ch01_p9_text_methods.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODOS DE TEXTO 1/4: EMBRULHADO DEMAIS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("\"  PudDing \"", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p10_text_methods = dj_asset(
    "images/manga_panels/ch01_p10_text_methods.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODOS DE TEXTO 2/4: STRIP CORTA AS PONTAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("\"  PudDing \".strip()  ->  \"PudDing\"", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p11_text_methods = dj_asset(
    "images/manga_panels/ch01_p11_text_methods.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODOS DE TEXTO 3/4: LOWER NIVELA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("\"PudDing\".lower()  ->  \"pudding\"", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p12_text_methods = dj_asset(
    "images/manga_panels/ch01_p12_text_methods.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODOS DE TEXTO 4/4: GUARDA O NOVO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("snack = snack.strip()", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p13_read_error = dj_asset(
    "images/manga_panels/ch01_p13_read_error.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LER O ERRO 1/4: TUDO VERMELHO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("A tampa fecha. O erro continua lá dentro.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p14_read_error = dj_asset(
    "images/manga_panels/ch01_p14_read_error.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LER O ERRO 2/4: DOIS DEDOS DE TAMPA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("O texto é comprido, mas não é bronca.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p15_read_error = dj_asset(
    "images/manga_panels/ch01_p15_read_error.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LER O ERRO 3/4: DE BAIXO PRA CIMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("NameError: name 'snak' is not defined", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p16_read_error = dj_asset(
    "images/manga_panels/ch01_p16_read_error.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LER O ERRO 4/4: O NÚMERO É O ENDEREÇO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("line 2: snak  ->  snack", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p17_int = dj_asset(
    "images/manga_panels/ch01_p17_int.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TIPOS E INT 1/4: DOIS PAPÉIS, UMA COLA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("\"3\" + \"1\"  ->  31", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p18_int = dj_asset(
    "images/manga_panels/ch01_p18_int.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TIPOS E INT 2/4: ELE NÃO AVISA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("Grudou, e ninguém gritou.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p19_int = dj_asset(
    "images/manga_panels/ch01_p19_int.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TIPOS E INT 3/4: INT FAZ MOEDA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("int(\"3\")  ->  3", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p20_int = dj_asset(
    "images/manga_panels/ch01_p20_int.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TIPOS E INT 4/4: AGORA SOMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("int(\"3\") + int(\"1\")  ->  4", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p21_boolean = dj_asset(
    "images/manga_panels/ch01_p21_boolean.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPARAÇÃO 1/4: UMA PERGUNTA POR VEZ", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("coins > price", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p22_boolean = dj_asset(
    "images/manga_panels/ch01_p22_boolean.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPARAÇÃO 2/4: EMPATE TAMBÉM CONTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("10 >= 10  ->  True", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p23_boolean = dj_asset(
    "images/manga_panels/ch01_p23_boolean.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPARAÇÃO 3/4: DOIS LADOS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("True / False", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p24_boolean = dj_asset(
    "images/manga_panels/ch01_p24_boolean.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPARAÇÃO 4/4: A RESPOSTA SE GUARDA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("can_buy = coins >= price", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p25_and_or_not = dj_asset(
    "images/manga_panels/ch01_p25_and_or_not.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • AND, OR E NOT 1/4: ENTROU, TIROU FOTO, SAIU", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("Uma pergunta só não basta.", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p26_and_or_not = dj_asset(
    "images/manga_panels/ch01_p26_and_or_not.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • AND, OR E NOT 2/4: AND EXIGE AS DUAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("has_card and has_key", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p27_and_or_not = dj_asset(
    "images/manga_panels/ch01_p27_and_or_not.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • AND, OR E NOT 3/4: OR ACEITA UMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("has_card or has_key", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p28_and_or_not = dj_asset(
    "images/manga_panels/ch01_p28_and_or_not.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • AND, OR E NOT 4/4: NOT É DO CONTRA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("not banned", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p29_list_index = dj_asset(
    "images/manga_panels/ch01_p29_list_index.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA E ÍNDICE 1/4: TODO MUNDO NA FILA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue = [\"Mia\", \"Leo\", \"Zoe\"]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p30_list_index = dj_asset(
    "images/manga_panels/ch01_p30_list_index.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA E ÍNDICE 2/4: O PRIMEIRO É O ZERO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue[0]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p31_list_index = dj_asset(
    "images/manga_panels/ch01_p31_list_index.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA E ÍNDICE 3/4: A COROA ERRADA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue[1]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p32_list_index = dj_asset(
    "images/manga_panels/ch01_p32_list_index.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA E ÍNDICE 4/4: DE TRÁS PRA FRENTE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue[-1]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p33_slice = dj_asset(
    "images/manga_panels/ch01_p33_slice.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FATIA DE LISTA 1/4: UM PEDAÇO DA FILA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue[0:2]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p34_slice = dj_asset(
    "images/manga_panels/ch01_p34_slice.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FATIA DE LISTA 2/4: PARA ANTES", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("0, 1 | 2", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p35_slice = dj_asset(
    "images/manga_panels/ch01_p35_slice.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FATIA DE LISTA 3/4: QUEM FICOU DE FORA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("2", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p36_slice = dj_asset(
    "images/manga_panels/ch01_p36_slice.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FATIA DE LISTA 4/4: A LISTA CONTINUA INTEIRA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("queue[1:3]", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p37_append = dj_asset(
    "images/manga_panels/ch01_p37_append.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • APPEND COM FILTRO 1/4: UMA FILA ENORME", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("guests = []", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p38_append = dj_asset(
    "images/manga_panels/ch01_p38_append.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • APPEND COM FILTRO 2/4: O SEGURANÇA É O IF", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("if tickets > 0:", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p39_append = dj_asset(
    "images/manga_panels/ch01_p39_append.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • APPEND COM FILTRO 3/4: APPEND ABRE A PORTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("guests.append(tickets)", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p40_append = dj_asset(
    "images/manga_panels/ch01_p40_append.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • APPEND COM FILTRO 4/4: QUANTOS E QUEM", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text("len(guests)", size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p41_dict = dj_asset(
    "images/manga_panels/ch01_p41_dict.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DICIONÁRIO 1/4: GAVETA COM ETIQUETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('{{"name": "Mia"}', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p42_dict = dj_asset(
    "images/manga_panels/ch01_p42_dict.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DICIONÁRIO 2/4: OS DOIS-PONTOS SEPARAM", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('"age": 3, "toys": 5', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p43_dict = dj_asset(
    "images/manga_panels/ch01_p43_dict.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DICIONÁRIO 3/4: CHAMA PELO NOME", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('cat["toys"]', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p44_dict = dj_asset(
    "images/manga_panels/ch01_p44_dict.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DICIONÁRIO 4/4: NÚMERO NÃO ABRE GAVETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('cat[2]  # KeyError: 2', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p45_list_of_dicts = dj_asset(
    "images/manga_panels/ch01_p45_list_of_dicts.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA DE DICIONÁRIOS 1/4: UMA PILHA DE FICHAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('cats = [{{"name": "Mia"}, {{"name": "Leo"}]', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p46_list_of_dicts = dj_asset(
    "images/manga_panels/ch01_p46_list_of_dicts.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA DE DICIONÁRIOS 2/4: O FOR VIRA A FICHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('for cat in cats:', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p47_list_of_dicts = dj_asset(
    "images/manga_panels/ch01_p47_list_of_dicts.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA DE DICIONÁRIOS 3/4: SEMPRE A MESMA GAVETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('    total = total + cat["toys"]', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p48_list_of_dicts = dj_asset(
    "images/manga_panels/ch01_p48_list_of_dicts.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LISTA DE DICIONÁRIOS 4/4: LADO A LADO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('Mia_01, Mia_02, Mia_03', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p49_function = dj_asset(
    "images/manga_panels/ch01_p49_function.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FUNÇÃO E RETURN 1/4: NOVE CÓPIAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('feed × 9', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p50_function = dj_asset(
    "images/manga_panels/ch01_p50_function.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FUNÇÃO E RETURN 2/4: ENSINA UMA VEZ", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('def feed(cats):', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p51_function = dj_asset(
    "images/manga_panels/ch01_p51_function.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FUNÇÃO E RETURN 3/4: CHAMA PELO NOME", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('feed(cats)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p52_function = dj_asset(
    "images/manga_panels/ch01_p52_function.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • FUNÇÃO E RETURN 4/4: DEVOLVER NÃO É GRITAR", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('return / print', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p53_scope = dj_asset(
    "images/manga_panels/ch01_p53_scope.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • ESCOPO 1/4: PORTA FECHADA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('dishes', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p54_scope = dj_asset(
    "images/manga_panels/ch01_p54_scope.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • ESCOPO 2/4: AQUI FORA NÃO TEM", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('NameError: dishes', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p55_scope = dj_asset(
    "images/manga_panels/ch01_p55_scope.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • ESCOPO 3/4: A JANELINHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('return', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch01_p56_scope = dj_asset(
    "images/manga_panels/ch01_p56_scope.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • ESCOPO 4/4: O SEU POTE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('clean = wash()', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p1_try_except = dj_asset(
    "images/manga_panels/ch02_p1_try_except.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TRY / EXCEPT 1/4: UMA FICHA PARA TUDO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ValueError', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p2_try_except = dj_asset(
    "images/manga_panels/ch02_p2_try_except.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TRY / EXCEPT 2/4: A REDE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('try / except', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p3_try_except = dj_asset(
    "images/manga_panels/ch02_p3_try_except.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TRY / EXCEPT 3/4: A ESTEIRA NÃO PARA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('except ValueError', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p4_try_except = dj_asset(
    "images/manga_panels/ch02_p4_try_except.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • TRY / EXCEPT 4/4: REDE SE CONTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('skipped = 1', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p5_none_get = dj_asset(
    "images/manga_panels/ch02_p5_none_get.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • .GET 1/4: O BURACO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('KeyError', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p6_none_get = dj_asset(
    "images/manga_panels/ch02_p6_none_get.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • .GET 2/4: PEDIR COM RESERVA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('.get(campo, reserva)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p7_none_get = dj_asset(
    "images/manga_panels/ch02_p7_none_get.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • .GET 3/4: TEM GAVETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('valor do campo', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p8_none_get = dj_asset(
    "images/manga_panels/ch02_p8_none_get.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • .GET 4/4: NÃO TEM GAVETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('reserva ou None', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p9_sort = dj_asset(
    "images/manga_panels/ch02_p9_sort.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SORTED 1/4: TUDO MISTURADO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('40, 9120, 3', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p10_sort = dj_asset(
    "images/manga_panels/ch02_p10_sort.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SORTED 2/4: O MENOR NA FRENTE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('sorted(points)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p11_sort = dj_asset(
    "images/manga_panels/ch02_p11_sort.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SORTED 3/4: A ALAVANCA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('reverse=True', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p12_sort = dj_asset(
    "images/manga_panels/ch02_p12_sort.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SORTED 4/4: DE QUEM É?", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('só números', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p13_lambda = dj_asset(
    "images/manga_panels/ch02_p13_lambda.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAMBDA 1/4: FICHAS COM PERNAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ficha inteira', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p14_lambda = dj_asset(
    "images/manga_panels/ch02_p14_lambda.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAMBDA 2/4: A JANELINHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('key=lambda ficha: campo', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p15_lambda = dj_asset(
    "images/manga_panels/ch02_p15_lambda.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAMBDA 3/4: A FICHA VAI JUNTO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('compara o campo', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p16_lambda = dj_asset(
    "images/manga_panels/ch02_p16_lambda.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • LAMBDA 4/4: E NO EMPATE?", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ordem de chegada', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p17_comprehension = dj_asset(
    "images/manga_panels/ch02_p17_comprehension.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPREHENSION 1/4: O SACO INTEIRO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('fichas inteiras', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p18_comprehension = dj_asset(
    "images/manga_panels/ch02_p18_comprehension.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPREHENSION 2/4: SÓ A ETIQUETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('o que eu quero', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p19_comprehension = dj_asset(
    "images/manga_panels/ch02_p19_comprehension.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPREHENSION 3/4: UMA POR UMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('for player in players', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p20_comprehension = dj_asset(
    "images/manga_panels/ch02_p20_comprehension.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • COMPREHENSION 4/4: ENTREGA LEVE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('[id, id, id]', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p21_set = dj_asset(
    "images/manga_panels/ch02_p21_set.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SET 1/4: DOIS DE CADA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('lista com repetidos', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p22_set = dj_asset(
    "images/manga_panels/ch02_p22_set.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SET 2/4: UM FURO POR FORMATO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('set(ids)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p23_set = dj_asset(
    "images/manga_panels/ch02_p23_set.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SET 3/4: O SEGUNDO VOLTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('sem ordem', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p24_set = dj_asset(
    "images/manga_panels/ch02_p24_set.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SET 4/4: PODE PASSAR", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('uma vez cada', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p25_count_group = dj_asset(
    "images/manga_panels/ch02_p25_count_group.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CONTAR POR GRUPO 1/4: UM MAPA E UM SACO DE GRÃOS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('um grão, um jogador', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p26_count_group = dj_asset(
    "images/manga_panels/ch02_p26_count_group.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CONTAR POR GRUPO 2/4: ILHA NOVA, CONTADOR NOVO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('if country not in counts', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p27_count_group = dj_asset(
    "images/manga_panels/ch02_p27_count_group.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CONTAR POR GRUPO 3/4: JÁ TEM? SÓ SOMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('counts[country] + 1', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p28_count_group = dj_asset(
    "images/manga_panels/ch02_p28_count_group.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CONTAR POR GRUPO 4/4: UM TOTAL POR ILHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('{ilha: total}', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p29_match_by_id = dj_asset(
    "images/manga_panels/ch02_p29_match_by_id.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CRUZAR POR ID 1/4: DOIS QUADROS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('quem mora • quem jogou', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p30_match_by_id = dj_asset(
    "images/manga_panels/ch02_p30_match_by_id.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CRUZAR POR ID 2/4: UM FIO POR PAR", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('player_id in event_ids', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p31_match_by_id = dj_asset(
    "images/manga_panels/ch02_p31_match_by_id.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CRUZAR POR ID 3/4: O FIO SOLTO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('sem par', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p32_match_by_id = dj_asset(
    "images/manga_panels/ch02_p32_match_by_id.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CRUZAR POR ID 4/4: DUAS PILHAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('com par • sem par', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p33_import = dj_asset(
    "images/manga_panels/ch02_p33_import.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • IMPORT 1/4: A CÓPIA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('uma cópia, um conserto a mais', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p34_import = dj_asset(
    "images/manga_panels/ch02_p34_import.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • IMPORT 2/4: O CONSERTO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('as outras ficam quebradas', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p35_import = dj_asset(
    "images/manga_panels/ch02_p35_import.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • IMPORT 3/4: UMA SÓ, DOIS CABOS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('from local_time import local_hour', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p36_import = dj_asset(
    "images/manga_panels/ch02_p36_import.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • IMPORT 4/4: UM CONSERTO, TODO MUNDO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('um conserto só', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p37_dates = dj_asset(
    "images/manga_panels/ch02_p37_dates.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DATAS 1/4: DATA CONGELADA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('texto congelado', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p38_dates = dj_asset(
    "images/manga_panels/ch02_p38_dates.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DATAS 2/4: O GELO ABRE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('datetime.fromisoformat(text)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p39_dates = dj_asset(
    "images/manga_panels/ch02_p39_dates.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DATAS 3/4: SÓ A HORA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('moment.hour', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p40_dates = dj_asset(
    "images/manga_panels/ch02_p40_dates.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • DATAS 4/4: CADA FICHA, A SUA HORA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('uma hora por ficha', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p41_csv = dj_asset(
    "images/manga_panels/ch02_p41_csv.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CSV 1/4: O REI NA FITA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('"Rei, o Breve",Portugal,7', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p42_csv = dj_asset(
    "images/manga_panels/ch02_p42_csv.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CSV 2/4: A TESOURA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('line.split(",")', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p43_csv = dj_asset(
    "images/manga_panels/ch02_p43_csv.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CSV 3/4: DUAS METADES", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('nome: Rei / país: o Breve', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p44_csv = dj_asset(
    "images/manga_panels/ch02_p44_csv.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CSV 4/4: O CORTADOR COM OLHO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('csv.reader(file)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p45_json = dj_asset(
    "images/manga_panels/ch02_p45_json.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • JSON 1/4: A CARTA DO SERVIDOR", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('texto que veio do servidor', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p46_json = dj_asset(
    "images/manga_panels/ch02_p46_json.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • JSON 2/4: ABRIU, VIROU ARMÁRIO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('json.loads(text)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p47_json = dj_asset(
    "images/manga_panels/ch02_p47_json.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • JSON 3/4: UMA GAVETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('card["days"]', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p48_json = dj_asset(
    "images/manga_panels/ch02_p48_json.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • JSON 4/4: UM POR UM", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('for item in lista', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p49_class = dj_asset(
    "images/manga_panels/ch02_p49_class.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CLASSE 1/4: QUATRO FITAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('4 listas soltas', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p50_class = dj_asset(
    "images/manga_panels/ch02_p50_class.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CLASSE 2/4: O MOLDE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('def __init__(self, level):', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p51_class = dj_asset(
    "images/manga_panels/ch02_p51_class.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CLASSE 3/4: NASCEU!", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('self.level = level', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p52_class = dj_asset(
    "images/manga_panels/ch02_p52_class.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • CLASSE 4/4: CADA UM COM A SUA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ana = Player(12)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p53_method = dj_asset(
    "images/manga_panels/ch02_p53_method.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODO 1/4: TRÊS RÉGUAS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('quem voltou?', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p54_method = dj_asset(
    "images/manga_panels/ch02_p54_method.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODO 2/4: A REGRA NO MOLDE", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('def came_back(self):', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p55_method = dj_asset(
    "images/manga_panels/ch02_p55_method.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODO 3/4: ELA SE OLHA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('return self.days > 1', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p56_method = dj_asset(
    "images/manga_panels/ch02_p56_method.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • MÉTODO 4/4: UMA RESPOSTA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ana.came_back()', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p57_inheritance = dj_asset(
    "images/manga_panels/ch02_p57_inheritance.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • HERANÇA 1/4: QUASE IGUAIS", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('copiar o molde inteiro?', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p58_inheritance = dj_asset(
    "images/manga_panels/ch02_p58_inheritance.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • HERANÇA 2/4: DO ZERO, NÃO!", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('class Cookie(Snack):', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p59_inheritance = dj_asset(
    "images/manga_panels/ch02_p59_inheritance.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • HERANÇA 3/4: ENCAIXA EM CIMA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('Cookie().taste()', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p60_inheritance = dj_asset(
    "images/manga_panels/ch02_p60_inheritance.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • HERANÇA 4/4: AS DUAS PASSAM", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('só o que é novo', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p61_super = dj_asset(
    "images/manga_panels/ch02_p61_super.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SUPER() 1/4: CADÊ O NOME?", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('ficha sem nome', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p62_super = dj_asset(
    "images/manga_panels/ch02_p62_super.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SUPER() 2/4: PUXA O SINO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('super()', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p63_super = dj_asset(
    "images/manga_panels/ch02_p63_super.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SUPER() 3/4: A MÃE PRIMEIRO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('super().__init__(price)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p64_super = dj_asset(
    "images/manga_panels/ch02_p64_super.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • SUPER() 4/4: FICHA COMPLETA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('self.shape = shape', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p65_raise = dj_asset(
    "images/manga_panels/ch02_p65_raise.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • RAISE 1/4: BONITO E ERRADO", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('total errado a caminho', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p66_raise = dj_asset(
    "images/manga_panels/ch02_p66_raise.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • RAISE 2/4: A BALANÇA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('if total != expected:', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p67_raise = dj_asset(
    "images/manga_panels/ch02_p67_raise.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • RAISE 3/4: A ALAVANCA", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('raise ValueError(...)', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)

image manga ch02_p68_raise = dj_asset(
    "images/manga_panels/ch02_p68_raise.png",
    Composite(
        (1280, 720),
        (0, 0), Solid(DJ_INK),
        (12, 12), Solid(DJ_PAPER),
        (60, 60), Text("GUIA MANGÁ • RAISE 4/4: DIGA POR QUÊ", size=38, color=DJ_INK, xsize=1140, substitute=False),
        (60, 180), Text('parou, e disse por quê', size=30, color=DJ_INK, xsize=1140, substitute=False),
    ),
)
