## Mapa andável, de manhã: a rua, a casa, a padaria e o estúdio.
## Uso no capítulo: `call dj_run_city_morning("<episódio que dá o dia>", "<label do café>")` antes do cartão de abertura.
## Regras (colisão, portas, caminho) em engines/story/city_map.py. Spec: openspec/changes/archive/2026-12-31-add-city-map/proposal.md

define DJ_WALK_CELL = (72, 104)
## Linha dos pés dentro do quadro da folha.
define DJ_WALK_FEET = 100
define DJ_WALK_PLAYER = "player"

init -1 python:
    import pygame_sdl2 as pygame
    from engines.story.city_map import (
        FACING_DOWN, FACING_LEFT, FACING_RIGHT, FACING_UP, PLACE_CAFE, PLACE_HOME, PLACE_WORK, SCENE_CAFE,
        SCENE_STREET, STANDING_COLUMN, STREET_CAFE, STREET_START, WALK_SCENES, Person, Walker, can_visit,
    )

    DJ_WALK_KEYS = {
        pygame.K_DOWN: FACING_DOWN, pygame.K_s: FACING_DOWN,
        pygame.K_LEFT: FACING_LEFT, pygame.K_a: FACING_LEFT,
        pygame.K_RIGHT: FACING_RIGHT, pygame.K_d: FACING_RIGHT,
        pygame.K_UP: FACING_UP, pygame.K_w: FACING_UP,
    }
    ## De quanto em quanto tempo a tela confere se o boneco pisou numa porta.
    DJ_WALK_CHECK_SECONDS = 0.05
    DJ_WALK_PROMPT_GAP = 14

    class DJWalkWorld(renpy.Displayable):
        """O cenário com os bonecos. Devolve o Spot usado pelo jogador."""

        def __init__(self, scene_id, start, facing, visited, people, prompts, **properties):
            super(DJWalkWorld, self).__init__(**properties)
            self.scene_id = scene_id
            self.walker = Walker(start[0], start[1], facing)
            self.visited = visited
            self.people = people
            self.prompts = prompts
            self.held = []
            self.goal_spot = None
            self.last_st = None
            ## Quem acabou de sair de uma porta só entra de novo depois de se afastar dela.
            self.doors_armed = False

        @property
        def scene(self):
            return WALK_SCENES[self.scene_id]

        def near(self):
            return self.scene.spot_near(self.walker.x, self.walker.y)

        def is_open(self, spot):
            return bool(spot.leads_to and self.scene_id != SCENE_STREET) or can_visit(spot.place_id, self.visited)

        def sprite(self, sheet, facing, column):
            width, height = DJ_WALK_CELL
            image = Transform(
                "images/map/{}_walk.png".format(sheet),
                crop=(column * width, facing * height, width, height),
                zoom=self.scene.zoom,
                nearest=True,
            )
            return image

        def render(self, width, height, st, at):
            elapsed = 0.0 if self.last_st is None else st - self.last_st
            self.last_st = st
            self.walker.update(self.scene, self.held[-1] if self.held else None, elapsed)

            canvas = renpy.Render(width, height)
            background = Transform("images/map/{}.png".format(self.scene_id), size=(width, height))
            canvas.blit(renpy.render(background, width, height, st, at), (0, 0))

            still = persistent.reduce_motion
            figures = [((self.walker.x, self.walker.y), DJ_WALK_PLAYER, self.walker.facing, STANDING_COLUMN if still else self.walker.column)]
            for person in self.people:
                pos, facing, column = person.pose(0 if still else st)
                figures.append((pos, person.sheet, FACING_DOWN if still else facing, STANDING_COLUMN if still else column))
            ## Quem está mais embaixo na tela aparece na frente.
            for pos, sheet, facing, column in sorted(figures):
                figure = renpy.render(self.sprite(sheet, facing, column), width, height, st, at)
                canvas.blit(figure, self.top_left(pos))
            self.draw_prompt(canvas, width, height, st, at)
            renpy.redraw(self, 0)
            return canvas

        def top_left(self, pos):
            zoom = self.scene.zoom
            return (int(pos[0] - DJ_WALK_CELL[0] * zoom / 2), int(pos[1] - DJ_WALK_FEET * zoom))

        def draw_prompt(self, canvas, width, height, st, at):
            spot = self.near()
            if spot is None:
                return
            key = spot.spot_id if self.is_open(spot) else "closed"
            bubble = renpy.render(self.prompts[key], width, height, st, at)
            left, top = self.top_left((self.walker.x, self.walker.y))
            bubble_width, bubble_height = bubble.get_size()
            x = min(max(self.walker.x - bubble_width / 2, 0), width - bubble_width)
            canvas.blit(bubble, (int(x), int(max(top - bubble_height - DJ_WALK_PROMPT_GAP, 0))))

        def event(self, ev, x, y, st):
            renpy.timeout(DJ_WALK_CHECK_SECONDS)
            ## Quem troca de janela com a tecla apertada solta a tecla longe do jogo.
            if self.held and not pygame.key.get_focused():
                self.held = []
            if ev.type == pygame.KEYDOWN and ev.key in DJ_WALK_KEYS:
                facing = DJ_WALK_KEYS[ev.key]
                self.goal_spot = None
                self.held = [key for key in self.held if key != facing] + [facing]
                raise renpy.IgnoreEvent()
            if ev.type == pygame.KEYUP and ev.key in DJ_WALK_KEYS:
                self.held = [key for key in self.held if key != DJ_WALK_KEYS[ev.key]]
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.click(x, y)
                raise renpy.IgnoreEvent()
            return self.arrive()

        def use_near(self):
            return self.use(self.near())

        def use(self, spot):
            if spot is None or not self.is_open(spot):
                return None
            self.held = []
            self.walker.stop()
            return spot

        def click(self, x, y):
            self.goal_spot = self.scene.spot_clicked(x, y)
            self.walker.go_to(self.scene, self.goal_spot.pos if self.goal_spot else (x, y))
            if persistent.reduce_motion:
                self.walker.jump_to_goal()

        def arrive(self):
            """Porta abre ao pisar. Balcão e mesa, só quando o clique foi neles e o boneco chegou."""
            spot = self.near()
            if spot is None:
                self.doors_armed = True
                return None
            if spot is self.goal_spot and not self.walker.path:
                self.goal_spot = None
                return self.use(spot)
            if spot.on_touch and self.doors_armed:
                return self.use(spot)
            return None

define DJ_MAP_NAMES = {
    PLACE_HOME: _("Casa"),
    PLACE_CAFE: _("Padaria da esquina"),
    PLACE_WORK: _("Trabalho"),
}
define DJ_MAP_NOTES = {
    PLACE_HOME: _("Refazer desafios"),
    PLACE_CAFE: _("Tomar café com a Dalva"),
    PLACE_WORK: _("Começar o dia"),
}
define DJ_WALK_PROMPTS = {
    "home_door": _("Casa"),
    "cafe_door": _("Padaria da esquina"),
    "work_door": _("Trabalho"),
    "exit": _("Sair"),
    "desk": _("Enter: refazer desafios"),
    "counter": _("Enter: falar com a Dalva"),
    "office_door": _("Começar o dia"),
    "closed": _("Já fui hoje"),
}
## Quem passeia em cada cenário. A Dalva fica atrás do balcão.
define DJ_WALK_PEOPLE = {
    SCENE_CAFE: (Person("dalva", ((600, 376), (840, 376))),),
}

## O dia só avança em Trabalho. Casa e café são opcionais e não dão pontos.
label dj_run_city_morning(day_episode_id, cafe_label, studio_people=()):
    $ renpy.dynamic("dj_walk_scene", "dj_walk_start", "dj_walk_facing", "dj_walk_visited", "dj_walk_people", "dj_walk_place")
    $ dj_walk_scene, dj_walk_start, dj_walk_facing = SCENE_STREET, STREET_START, FACING_DOWN
    $ dj_walk_visited = ()
    $ dj_walk_people = dict(DJ_WALK_PEOPLE, studio=studio_people)
    while True:
        $ show_vn_hud = False
        scene black
        $ dj_stop_skipping()
        call screen dj_walk_world(day_episode_id, dj_walk_scene, dj_walk_start, dj_walk_facing, dj_walk_visited, dj_walk_people.get(dj_walk_scene, ())) with dissolve
        if not isinstance(_return, str) and _return.leads_to:
            $ dj_walk_facing = FACING_DOWN if _return.leads_to == SCENE_STREET else FACING_UP
            $ dj_walk_scene, dj_walk_start = _return.leads_to, _return.arrive_at
        else:
            ## Os atalhos devolvem o lugar; o balcão, a mesa e a porta do estúdio devolvem o ponto usado.
            if isinstance(_return, str):
                $ dj_walk_place = _return
            else:
                $ dj_walk_place = _return.place_id
                $ dj_walk_start, dj_walk_facing = _return.pos, FACING_UP
            $ dj_record_choice(DJ_MAP_NAMES[dj_walk_place])
            if dj_walk_place == PLACE_WORK:
                $ show_vn_hud = True
                return
            if dj_walk_place == PLACE_HOME:
                scene bg player_bedroom
                call screen dj_home
            else:
                $ dj_walk_visited += (PLACE_CAFE,)
                $ dj_walk_scene, dj_walk_start, dj_walk_facing = SCENE_STREET, STREET_CAFE, FACING_DOWN
                call expression cafe_label from dj_after_cafe

screen dj_walk_world(day_episode_id, scene_id, start, facing, visited, people):
    default prompts = {spot_id: Window(Text(__(text), style="dj_walk_prompt_text"), style="dj_walk_prompt") for spot_id, text in DJ_WALK_PROMPTS.items()}
    default world = DJWalkWorld(scene_id, start, facing, visited, people, prompts)

    $ day = resolve_localized(EPISODES[day_episode_id].when, get_active_language())

    add world

    frame:
        pos (24, 20)
        background Solid(DJ_INK)
        padding (24, 10)
        text day font gui.name_text_font size 28 color DJ_GOLD substitute False

    ## Atalhos: quem não quer andar resolve a manhã em 1 clique.
    hbox:
        xalign 1.0
        xoffset -24
        ypos 20
        spacing 12
        for place_id, name in DJ_MAP_NAMES.items():
            $ is_open = can_visit(place_id, visited)
            $ note = DJ_MAP_NOTES[place_id] if is_open else _("Já fui hoje")
            textbutton name:
                style "dj_walk_shortcut"
                sensitive is_open
                action Return(place_id)
                alt "{}. {}".format(__(name), __(note))

    ## Depois dos atalhos, para receber a tecla antes deles: andar com as setas pode deixar o foco em "Casa".
    key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action Function(world.use_near)

    frame:
        align (0.0, 1.0)
        offset (24, -12)
        background Solid(DJ_INK)
        padding (20, 6)
        text _("Setas, WASD ou clique: andar") size 22 color DJ_PAPER

style dj_walk_prompt is default:
    background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
    padding (18, 8)
    xsize None
    xfill False
    yfill False
    xminimum 0
    yminimum 0

style dj_walk_prompt_text is default:
    font gui.name_text_font
    size 26
    color DJ_INK

style dj_walk_shortcut is default:
    activate_sound DJ_SFX_CLICK
    padding (18, 10)
    background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, border=3)
    insensitive_background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=3)

style dj_walk_shortcut_text is default:
    size 24
    color DJ_INK
    insensitive_color DJ_INK_MUTED
