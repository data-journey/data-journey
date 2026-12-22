## Placeholders padronizados (Fases 2B–3)
## Seguem exatamente o inventário oficial de openspec/specs/manga-assets-pipeline/spec.md.
## Quando um PNG definitivo for colocado no caminho correspondente em game/images/,
## basta substituir ou remover o bloco abaixo sem editar o roteiro.

init offset = -1

## Cenários (1920x1080) --------------------------------------------------------

image bg pixelneko_lobby = Composite(
    (1920, 1080),
    (0, 0), Solid("#1A233A"),
    (40, 40), Solid("#FAF6EE"),
    (60, 60), Solid("#23304F"),
    (120, 120), Text("BG PLACEHOLDER • PIXELNEKO STUDIOS — LOBBY\n(Open House • Pôsteres de Starlight Chronicles)", size=44, color="#FAF6EE", substitute=False),
    (120, 250), Text("Substituir por: game/images/backgrounds/pixelneko_lobby.png (1920x1080)", size=26, color="#38BDF8", substitute=False),
)

image bg pixelneko_data_room = Composite(
    (1920, 1080),
    (0, 0), Solid("#161B26"),
    (40, 40), Solid("#38BDF8"),
    (52, 52), Solid("#1E2636"),
    (120, 120), Text("BG PLACEHOLDER • PIXELNEKO STUDIOS — SALA DE DADOS\n(Monitores, gráficos de retenção e canecas de café)", size=44, color="#FAF6EE", substitute=False),
    (120, 250), Text("Substituir por: game/images/backgrounds/pixelneko_data_room.png (1920x1080)", size=26, color="#F472B6", substitute=False),
)

## Sprites Yara (6 expressões MVP) ---------------------------------------------

image yara neutral = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#F472B6"),
    (20, 20), Solid("#26324DE6"),
    (44, 60), Text("YARA\n(neutral)", size=42, color="#FAF6EE", substitute=False),
    (44, 190), Text("Rabo de cavalo alto\nFone no pescoço\nJaqueta startup", size=24, color="#38BDF8", substitute=False),
)

image yara smug = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#F472B6"),
    (20, 20), Solid("#2D254CE6"),
    (44, 60), Text("YARA\n(smug)", size=42, color="#FACC15", substitute=False),
    (44, 190), Text("Sorriso sarcástico\nsob controle", size=24, color="#FAF6EE", substitute=False),
)

image yara blush = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#F472B6"),
    (20, 20), Solid("#4A2540E6"),
    (44, 60), Text("YARA\n(blush)", size=42, color="#F472B6", substitute=False),
    (44, 190), Text("Corada disfarçando\najeitando o fone", size=24, color="#FAF6EE", substitute=False),
)

image yara shock = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#F87171"),
    (20, 20), Solid("#4C1D24E6"),
    (44, 60), Text("YARA\n(shock!)", size=42, color="#F87171", substitute=False),
    (44, 190), Text("VOCÊ VENDEU\nO SSR?!", size=26, color="#FAF6EE", substitute=False),
)

image yara explaining = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#38BDF8"),
    (20, 20), Solid("#1F334DE6"),
    (44, 60), Text("YARA\n(explaining)", size=42, color="#38BDF8", substitute=False),
    (44, 190), Text("Modo Guia Mangá\nprecisão técnica", size=24, color="#FAF6EE", substitute=False),
)

image yara happy = Composite(
    (540, 950),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#4ADE80"),
    (20, 20), Solid("#203A3AE6"),
    (44, 60), Text("YARA\n(happy)", size=42, color="#4ADE80", substitute=False),
    (44, 190), Text("Aprovação discreta\norgulho contido", size=24, color="#FAF6EE", substitute=False),
)

## Sprites Lia (5 expressões MVP) ----------------------------------------------

image lia neutral = Composite(
    (520, 920),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#FACC15"),
    (20, 20), Solid("#2B354AE6"),
    (44, 60), Text("LIA\n(neutral)", size=42, color="#FAF6EE", substitute=False),
    (44, 190), Text("Mecha colorida\nCamisa xadrez\nNotebook c/ adesivos", size=24, color="#FACC15", substitute=False),
)

image lia excited = Composite(
    (520, 920),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#FACC15"),
    (20, 20), Solid("#3F3420E6"),
    (44, 60), Text("LIA\n(excited!)", size=42, color="#FACC15", substitute=False),
    (44, 190), Text("Energia + café duplo!", size=24, color="#FAF6EE", substitute=False),
)

image lia grin = Composite(
    (520, 920),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#38BDF8"),
    (20, 20), Solid("#223A4AE6"),
    (44, 60), Text("LIA\n(grin)", size=42, color="#38BDF8", substitute=False),
    (44, 190), Text("Gambiarra em Python\naprovada!", size=24, color="#FAF6EE", substitute=False),
)

image lia panic = Composite(
    (520, 920),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#F87171"),
    (20, 20), Solid("#4B232AE6"),
    (44, 60), Text("LIA\n(panic!)", size=42, color="#F87171", substitute=False),
    (44, 190), Text("Quase lá! Checa\na linha vermelha!", size=24, color="#FAF6EE", substitute=False),
)

image lia explaining = Composite(
    (520, 920),
    (0, 0), Solid("#1A233AE6"),
    (12, 12), Solid("#38BDF8"),
    (20, 20), Solid("#24364BE6"),
    (44, 60), Text("LIA\n(explaining)", size=42, color="#38BDF8", substitute=False),
    (44, 190), Text("Analogia de RPG\nGuia Mangá", size=24, color="#FAF6EE", substitute=False),
)

## Painéis Guia Mangá do Capítulo 0 (1280x720) ---------------------------------

image manga ch00_p1_input = Composite(
    (1280, 720),
    (0, 0), Solid("#1A233A"),
    (12, 12), Solid("#FAF6EE"),
    (60, 60), Text("GUIA MANGÁ • PAINEL 1/4: O QUE É UM ALGORITMO?", size=38, color="#1A233A", substitute=False),
    (60, 180), Text("[ ITEM DA MOCHILA (Entrada) ]  --->  [ REGRAS (Processamento) ]  --->  [ AÇÃO (Saída) ]", size=26, color="#0284C7", substitute=False),
    (60, 300), Text("Computador não adivinha intenção: ele executa seus passos exatos na ordem definida.", size=28, color="#475569", substitute=False),
)

image manga ch00_p2_if_else = Composite(
    (1280, 720),
    (0, 0), Solid("#1A233A"),
    (12, 12), Solid("#FAF6EE"),
    (60, 60), Text("GUIA MANGÁ • PAINEL 2/4: A ENCRUZILHADA IF / ELSE", size=38, color="#1A233A", substitute=False),
    (60, 180), Text("Cada item chega com uma etiqueta chamada rarity: 'C', 'R', 'SR' ou 'SSR'.", size=28, color="#0284C7", substitute=False),
    (60, 300), Text("IF (SE) a condição for verdadeira -> aplica a ação.\nELIF / ELSE (SENÃO) -> testa o próximo caminho!", size=28, color="#475569", substitute=False),
)

image manga ch00_p3_order = Composite(
    (1280, 720),
    (0, 0), Solid("#1A233A"),
    (12, 12), Solid("#FAF6EE"),
    (60, 60), Text("GUIA MANGÁ • PAINEL 3/4: A PEGADINHA DA ORDEM!", size=38, color="#1A233A", substitute=False),
    (60, 180), Text("As regras rodam DE CIMA PARA BAIXO. A primeira que bater vence!", size=28, color="#DB2777", substitute=False),
    (60, 300), Text("Se colocar ELSE no topo, ele engole tudo — inclusive o seu SSR lendário!", size=28, color="#475569", substitute=False),
)

image manga ch00_p4_spec = Composite(
    (1280, 720),
    (0, 0), Solid("#1A233A"),
    (12, 12), Solid("#FAF6EE"),
    (60, 60), Text("GUIA MANGÁ • PAINEL 4/4: CONTRATO DA PIXELNEKO", size=38, color="#1A233A", substitute=False),
    (60, 180), Text("• rarity == 'SSR'        -->  'LOCK_SSR' (Trancar!)\n• rarity in ('R', 'SR')  -->  'KEEP' (Guardar)\n• ELSE (resto / 'C')     -->  'SELL' (Vender)", size=30, color="#1A233A", substitute=False),
)
