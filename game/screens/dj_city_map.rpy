## Mapa da cidade, de manhã: o jogador escolhe o lugar e o boneco vai andando.
## Uso no capítulo: `call dj_run_city_morning("<episódio que dá o dia>", "<label do café>")` antes do cartão de abertura.
## Spec: openspec/changes/add-city-map/proposal.md

init -1 python:
    from engines.story.city_map import PLACE_CAFE, PLACE_HOME, PLACE_WORK, MapPlace, can_visit, walk_legs, walk_seconds

define DJ_MAP_PLACES = {
    PLACE_HOME: MapPlace(PLACE_HOME, _("Casa"), (330, 672)),
    PLACE_CAFE: MapPlace(PLACE_CAFE, _("Padaria da esquina"), (960, 672)),
    PLACE_WORK: MapPlace(PLACE_WORK, _("Trabalho"), (1590, 672)),
}
define DJ_MAP_NOTES = {
    PLACE_HOME: _("Refazer desafios"),
    PLACE_CAFE: _("Tomar café com a Dalva"),
    PLACE_WORK: _("Começar o dia"),
}
## A área clicável cobre o prédio, a rua na frente dele e o cartão.
define DJ_MAP_PLACE_TOP = 320
define DJ_MAP_PLACE_SIZE = (440, 720)
define DJ_MAP_CARD_SIZE = (420, 140)
define DJ_MAP_TOKEN = "images/map/player_token.png"
define DJ_MAP_TOKEN_SIZE = 76

transform dj_map_stand(door):
    subpixel True
    anchor (0.5, 1.0)
    pos door

transform dj_map_walk(door, legs):
    subpixel True
    anchor (0.5, 1.0)
    pos door
    linear legs[0].seconds pos legs[0].target
    linear legs[1].seconds pos legs[1].target
    linear legs[2].seconds pos legs[2].target

## O dia só avança em Trabalho. Casa e café são opcionais e não dão pontos.
label dj_run_city_morning(day_episode_id, cafe_label):
    $ renpy.dynamic("dj_map_here", "dj_map_visited")
    $ dj_map_here = PLACE_HOME
    $ dj_map_visited = ()
    while True:
        $ show_vn_hud = False
        scene bg city_map
        $ dj_stop_skipping()
        call screen dj_city_map(day_episode_id, dj_map_here, dj_map_visited)
        $ dj_map_here = _return
        $ dj_record_choice(DJ_MAP_PLACES[dj_map_here].name)
        if dj_map_here == PLACE_WORK:
            $ show_vn_hud = True
            return
        if dj_map_here == PLACE_HOME:
            scene bg player_bedroom
            call screen dj_home
        else:
            $ dj_map_visited += (dj_map_here,)
            call expression cafe_label from dj_after_cafe

screen dj_city_map(day_episode_id, here, visited):
    default target_id = None

    $ day = resolve_localized(EPISODES[day_episode_id].when, get_active_language())

    frame:
        align (0.5, 0.03)
        background Solid(DJ_INK)
        padding (28, 12)
        text day font gui.name_text_font size 32 color DJ_GOLD substitute False

    for place in DJ_MAP_PLACES.values():
        $ is_open = can_visit(place.place_id, visited)
        $ note = DJ_MAP_NOTES[place.place_id] if is_open else _("Já fui hoje")
        ## Quem já está na porta, ou pediu menos movimento, entra direto.
        $ enters_now = place.place_id == here or persistent.reduce_motion
        button:
            style "dj_map_button"
            pos (place.door[0], DJ_MAP_PLACE_TOP)
            sensitive is_open and target_id is None
            action (Return(place.place_id) if enters_now else SetScreenVariable("target_id", place.place_id))
            alt "{}. {}".format(__(place.name), __(note))
            ## A ponta liga o cartão à porta do lugar.
            text "▲" style "dj_map_pointer" alt ""
            frame:
                style "dj_map_card"
                vbox:
                    align (0.5, 0.5)
                    spacing 6
                    text "[place.name!t]" font gui.name_text_font size 34 color DJ_INK xalign 0.5
                    text "[note!t]" size 24 color DJ_INK_MUTED xalign 0.5

    $ door = DJ_MAP_PLACES[here].door
    if target_id is None:
        use dj_map_token(dj_map_stand(door))
    else:
        $ legs = walk_legs(door, DJ_MAP_PLACES[target_id].door)
        use dj_map_token(dj_map_walk(door, legs))
        timer walk_seconds(legs) action Return(target_id)
        ## Clique ou Enter no meio do caminho: chega na hora.
        key "dismiss" action Return(target_id)

style dj_map_button is default:
    activate_sound DJ_SFX_CLICK
    xanchor 0.5
    xysize DJ_MAP_PLACE_SIZE
    padding (0, 0)
    background None

style dj_map_pointer is default:
    align (0.5, 1.0)
    yoffset -DJ_MAP_CARD_SIZE[1] + 14
    size 44
    color DJ_INK
    hover_color DJ_CYAN_DEEP
    insensitive_color DJ_PAPER_BORDER

style dj_map_card is default:
    align (0.5, 1.0)
    xysize DJ_MAP_CARD_SIZE
    padding (16, 12)
    background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, border=5)
    insensitive_background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=3)
