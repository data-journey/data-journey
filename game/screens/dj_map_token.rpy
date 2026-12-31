## O boneco do mapa. Sem a imagem, aparece a inicial do nome.
## Spec: openspec/changes/add-city-map/proposal.md

screen dj_map_token(movement):
    if renpy.loadable(DJ_MAP_TOKEN):
        add DJ_MAP_TOKEN at movement
    else:
        frame at movement:
            xysize (DJ_MAP_TOKEN_SIZE, DJ_MAP_TOKEN_SIZE)
            background dj_bordered_box(DJ_INK, DJ_CYAN, border=4)
            padding (0, 0)
            text player_name[:1].upper() font gui.name_text_font size 36 color DJ_CYAN align (0.5, 0.5) substitute False
