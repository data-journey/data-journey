"""Mapa andável da cidade: cenários, portas, colisão, caminho do clique e passo do boneco.

Coordenadas em pixels da tela (1920x1080); a posição de um boneco é a dos pés.
Spec: openspec/changes/archive/2026-12-31-add-city-map/proposal.md
"""

from collections import deque
from dataclasses import dataclass, field
from itertools import pairwise
from math import hypot

PLACE_HOME = "home"
PLACE_CAFE = "cafe"
PLACE_WORK = "work"

SCENE_STREET = "street"
SCENE_HOME = "home"
SCENE_CAFE = "cafe"
SCENE_STUDIO = "studio"

SCREEN_SIZE = (1920, 1080)

## Linhas da folha de sprites, de cima para baixo.
FACING_DOWN = 0
FACING_LEFT = 1
FACING_RIGHT = 2
FACING_UP = 3

DIRECTIONS = {
    FACING_DOWN: (0, 1),
    FACING_LEFT: (-1, 0),
    FACING_RIGHT: (1, 0),
    FACING_UP: (0, -1),
}

STANDING_COLUMN = 1
WALK_COLUMNS = (0, 1, 2, 1)
STEP_SECONDS = 0.13

PLAYER_SPEED = 430
PEOPLE_SPEED = 110
MAX_STEP_SECONDS = 0.05  # um engasgo da tela não atravessa parede

GRID = 20
FOOT_HALF_WIDTH = 32
DOOR_RADIUS = 24
TALK_RADIUS = 130


@dataclass(frozen=True)
class Spot:
    """Um ponto de uso. Porta (`leads_to`) troca de cenário; o resto devolve o lugar (`place_id`)."""

    spot_id: str
    pos: tuple[int, int]
    area: tuple[int, int, int, int]
    place_id: str
    leads_to: str = ""
    arrive_at: tuple[int, int] = (0, 0)
    on_touch: bool = True

    @property
    def radius(self):
        return DOOR_RADIUS if self.on_touch else TALK_RADIUS


@dataclass(frozen=True)
class WalkScene:
    """Um cenário: onde dá para pisar (`floors` menos `blocks`) e o que dá para usar."""

    scene_id: str
    floors: tuple
    blocks: tuple
    spots: tuple
    zoom: float

    def can_stand(self, x, y):
        feet = ((x - FOOT_HALF_WIDTH, y), (x, y), (x + FOOT_HALF_WIDTH, y))
        return all(_in_any(self.floors, *foot) and not _in_any(self.blocks, *foot) for foot in feet)

    def spot_near(self, x, y):
        """O ponto de uso ao alcance dos pés, ou None."""
        return next((spot for spot in self.spots if _distance(spot.pos, (x, y)) <= spot.radius), None)

    def spot_clicked(self, x, y):
        """O ponto de uso cuja área (prédio, balcão, mesa) recebeu o clique, ou None."""
        return next((spot for spot in self.spots if _inside(spot.area, x, y)), None)


def _inside(rect, x, y):
    left, top, width, height = rect
    return left <= x <= left + width and top <= y <= top + height


def _in_any(rects, x, y):
    return any(_inside(rect, x, y) for rect in rects)


def _distance(start, end):
    return hypot(end[0] - start[0], end[1] - start[1])


def _facing(start, end):
    """Para onde olhar ao ir de um ponto a outro: vale o eixo com a maior distância."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    if abs(dx) >= abs(dy):
        return FACING_LEFT if dx < 0 else FACING_RIGHT
    return FACING_UP if dy < 0 else FACING_DOWN


def walk_column(seconds):
    """A coluna da folha de sprites depois de `seconds` andando sem parar."""
    return WALK_COLUMNS[int(seconds / STEP_SECONDS) % len(WALK_COLUMNS)]


def _nearest_cell(scene, x, y):
    cells = (
        (column * GRID, row * GRID)
        for column in range(SCREEN_SIZE[0] // GRID + 1)
        for row in range(SCREEN_SIZE[1] // GRID + 1)
        if scene.can_stand(column * GRID, row * GRID)
    )
    return min(cells, key=lambda cell: _distance(cell, (x, y)))


def find_path(scene, start, goal):
    """Os cantos do caminho livre mais curto. Clique em parede leva ao ponto livre mais próximo."""
    first, last = _nearest_cell(scene, *start), _nearest_cell(scene, *goal)
    came_from = {first: None}
    queue = deque([first])
    while queue and last not in came_from:
        x, y = cell = queue.popleft()
        for step_x, step_y in DIRECTIONS.values():
            neighbor = (x + step_x * GRID, y + step_y * GRID)
            if neighbor not in came_from and scene.can_stand(*neighbor):
                came_from[neighbor] = cell
                queue.append(neighbor)
    if last not in came_from:
        return []
    path = [last]
    while came_from[path[-1]] is not None:
        path.append(came_from[path[-1]])
    path.reverse()
    return _corners(path)


def _corners(path):
    """Tira do caminho os pontos no meio de uma reta."""
    turns = [
        here
        for before, here, after in zip(path, path[1:], path[2:], strict=False)
        if _facing(before, here) != _facing(here, after)
    ]
    return [*turns, path[-1]]


@dataclass
class Walker:
    """O boneco do jogador: posição, lado para onde olha e o caminho que falta."""

    x: float
    y: float
    facing: int = FACING_DOWN
    path: list = field(default_factory=list)
    walked_seconds: float = 0.0

    @property
    def column(self):
        return walk_column(self.walked_seconds) if self.walked_seconds else STANDING_COLUMN

    def stop(self):
        self.path = []
        self.walked_seconds = 0.0

    def go_to(self, scene, goal):
        self.path = find_path(scene, (self.x, self.y), goal)

    def jump_to_goal(self):
        """Com "Reduzir Movimento", o boneco aparece direto no destino."""
        if self.path:
            self.x, self.y = self.path[-1]
        self.stop()

    def update(self, scene, facing, seconds):
        """Avança um quadro. `facing` é a tecla apertada (ou None); a tecla cancela o caminho do clique."""
        seconds = min(max(seconds, 0.0), MAX_STEP_SECONDS)
        if facing is not None:
            self.path = []
            self._step(scene, facing, seconds)
        elif self.path:
            self._follow(seconds)
        else:
            self.stop()

    def _step(self, scene, facing, seconds):
        self.facing = facing
        self.walked_seconds += seconds
        step_x, step_y = DIRECTIONS[facing]
        target = (self.x + step_x * PLAYER_SPEED * seconds, self.y + step_y * PLAYER_SPEED * seconds)
        if scene.can_stand(*target):
            self.x, self.y = target

    def _follow(self, seconds):
        self.walked_seconds += seconds
        reach = PLAYER_SPEED * seconds
        target = self.path[0]
        distance = _distance((self.x, self.y), target)
        if distance > 0:
            self.facing = _facing((self.x, self.y), target)
        if distance <= reach:
            self.x, self.y = target
            self.path.pop(0)
            return
        self.x += (target[0] - self.x) * reach / distance
        self.y += (target[1] - self.y) * reach / distance


@dataclass(frozen=True)
class Person:
    """Alguém que passeia pelo cenário, dando voltas por `route`."""

    sheet: str
    route: tuple

    def pose(self, seconds):
        """Posição, lado e coluna da folha depois de `seconds` de passeio."""
        legs = list(pairwise((*self.route, self.route[0])))
        lap = sum(_distance(*leg) for leg in legs)
        walked = seconds * PEOPLE_SPEED % lap
        for start, end in legs:
            length = _distance(start, end)
            if walked < length:
                share = walked / length
                pos = (start[0] + (end[0] - start[0]) * share, start[1] + (end[1] - start[1]) * share)
                return pos, _facing(start, end), walk_column(seconds)
            walked -= length
        return self.route[0], FACING_DOWN, STANDING_COLUMN


def can_visit(place_id, visited):
    """O café recebe 1 visita por manhã. Casa e trabalho estão sempre abertos."""
    return place_id != PLACE_CAFE or place_id not in visited


STREET_START = (343, 740)
STREET_CAFE = (1058, 740)
STREET_WORK = (1557, 740)
ROOM_ENTRANCE = (960, 880)
ROOM_DOORWAY = (905, 930, 110, 60)
ROOM_EXIT_AREA = (890, 940, 140, 140)


def _exit(place_id, arrive_at):
    return Spot("exit", (960, 965), ROOM_EXIT_AREA, place_id, SCENE_STREET, arrive_at)


WALK_SCENES = {
    SCENE_STREET: WalkScene(
        SCENE_STREET,
        floors=((40, 725, 1840, 320), (300, 640, 90, 100), (1013, 640, 90, 100), (1500, 640, 115, 100)),
        blocks=((640, 700, 60, 48),),
        spots=(
            Spot("home_door", (343, 655), (100, 170, 480, 480), PLACE_HOME, SCENE_HOME, ROOM_ENTRANCE),
            Spot("cafe_door", (1058, 655), (705, 140, 475, 510), PLACE_CAFE, SCENE_CAFE, ROOM_ENTRANCE),
            Spot("work_door", (1557, 655), (1285, 60, 540, 590), PLACE_WORK, SCENE_STUDIO, ROOM_ENTRANCE),
        ),
        zoom=1.2,
    ),
    SCENE_HOME: WalkScene(
        SCENE_HOME,
        floors=((435, 320, 1050, 615), ROOM_DOORWAY),
        blocks=(
            (435, 296, 200, 352),
            (648, 296, 110, 112),
            (1128, 296, 352, 186),
            (1250, 480, 118, 92),
            (1393, 645, 90, 97),
            (1395, 810, 75, 100),
            (442, 716, 80, 92),
        ),
        spots=(
            _exit(PLACE_HOME, STREET_START),
            Spot("desk", (1200, 540), (1128, 250, 352, 330), PLACE_HOME, on_touch=False),
        ),
        zoom=1.5,
    ),
    SCENE_CAFE: WalkScene(
        SCENE_CAFE,
        floors=((250, 325, 1430, 610), ROOM_DOORWAY),
        blocks=(
            (482, 296, 960, 249),
            *((x, 530, 84, 82) for x in (527, 708, 890, 1072, 1254)),
            (390, 729, 304, 120),
            (1228, 729, 304, 120),
            (250, 296, 80, 60),
            (1530, 296, 150, 62),
            (250, 860, 126, 80),
            (1594, 845, 90, 100),
        ),
        spots=(
            _exit(PLACE_CAFE, STREET_CAFE),
            Spot("counter", (840, 660), (482, 220, 960, 400), PLACE_CAFE, on_touch=False),
        ),
        zoom=1.5,
    ),
    SCENE_STUDIO: WalkScene(
        SCENE_STUDIO,
        floors=((195, 312, 1530, 623), ROOM_DOORWAY),
        blocks=(
            (397, 370, 392, 132),
            (817, 330, 92, 174),
            (1275, 296, 270, 148),
            (240, 625, 324, 157),
            (366, 772, 60, 78),
            (1357, 625, 324, 157),
            (1484, 772, 60, 78),
            (1590, 440, 145, 138),
            (202, 345, 75, 101),
            (1065, 308, 72, 102),
            (1642, 315, 75, 100),
            (195, 832, 75, 103),
            (1650, 832, 75, 103),
        ),
        spots=(
            _exit(PLACE_WORK, STREET_WORK),
            Spot("office_door", (960, 325), (885, 75, 150, 225), PLACE_WORK),
        ),
        zoom=1.5,
    ),
}
