"""Mapa andável: colisão, portas alcançáveis, caminho do clique e passo do boneco."""

import sys
import unittest
from pathlib import Path

GAME_DIR = Path(__file__).resolve().parents[1] / "game"
sys.path.insert(0, str(GAME_DIR))

from engines.story.city_map import (
    DIRECTIONS,
    FACING_DOWN,
    FACING_LEFT,
    FACING_RIGHT,
    FACING_UP,
    MAX_STEP_SECONDS,
    PLACE_CAFE,
    PLACE_HOME,
    PLACE_WORK,
    PLAYER_SPEED,
    SCENE_STREET,
    STANDING_COLUMN,
    STREET_START,
    WALK_SCENES,
    Person,
    Walker,
    can_visit,
    find_path,
)

STREET = WALK_SCENES[SCENE_STREET]
MANY_FRAMES = 2000


def starts_of(scene):
    """Todos os pontos onde o boneco aparece neste cenário."""
    arrivals = [
        spot.arrive_at for other in WALK_SCENES.values() for spot in other.spots if spot.leads_to == scene.scene_id
    ]
    return arrivals + [spot.pos for spot in scene.spots if not spot.on_touch]


def walk_until_stopped(walker, scene):
    for _ in range(MANY_FRAMES):
        if not walker.path:
            return
        walker.update(scene, None, MAX_STEP_SECONDS)
    raise AssertionError("o boneco não chegou")


class TestScenes(unittest.TestCase):
    def test_every_spot_is_reached_from_every_start(self):
        for scene in WALK_SCENES.values():
            for start in starts_of(scene):
                for spot in scene.spots:
                    with self.subTest(scene=scene.scene_id, start=start, spot=spot.spot_id):
                        walker = Walker(*start)
                        self.assertTrue(scene.can_stand(*start))
                        walker.go_to(scene, spot.pos)
                        walk_until_stopped(walker, scene)
                        self.assertIs(scene.spot_near(walker.x, walker.y), spot)

    def test_nobody_arrives_on_top_of_a_door(self):
        for scene in WALK_SCENES.values():
            for start in starts_of(scene):
                near = scene.spot_near(*start)
                self.assertFalse(near and near.on_touch, (scene.scene_id, start))

    def test_every_room_leads_back_to_the_street(self):
        for scene in WALK_SCENES.values():
            if scene is not STREET:
                self.assertIn(SCENE_STREET, [spot.leads_to for spot in scene.spots])

    def test_clicking_a_building_picks_its_door(self):
        self.assertEqual(STREET.spot_clicked(343, 400).place_id, PLACE_HOME)
        self.assertEqual(STREET.spot_clicked(900, 400).place_id, PLACE_CAFE)
        self.assertEqual(STREET.spot_clicked(1557, 300).place_id, PLACE_WORK)
        self.assertIsNone(STREET.spot_clicked(900, 900))

    def test_backgrounds_exist(self):
        for scene_id in WALK_SCENES:
            self.assertTrue((GAME_DIR / "images" / "map" / f"{scene_id}.png").is_file(), scene_id)

    def test_enter_reaches_the_spot_before_the_shortcuts(self):
        """No Ren'Py, o último filho da tela recebe a tecla primeiro; antes, o Enter no balcão abria a Casa."""
        screen = (GAME_DIR / "screens" / "dj_walk_world.rpy").read_text(encoding="utf-8")
        use_key = 'key ["K_RETURN", "K_KP_ENTER", "K_SPACE"] action Function(world.use_near)'
        self.assertGreater(screen.index(use_key), screen.index("action Return(place_id)"))


class TestWalker(unittest.TestCase):
    def test_walks_and_faces_each_direction(self):
        for facing, (step_x, step_y) in DIRECTIONS.items():
            walker = Walker(900, 880)
            walker.update(STREET, facing, MAX_STEP_SECONDS)
            reach = PLAYER_SPEED * MAX_STEP_SECONDS
            self.assertEqual((walker.x, walker.y), (900 + step_x * reach, 880 + step_y * reach))
            self.assertEqual(walker.facing, facing)

    def test_wall_stops_the_player_even_after_a_long_freeze(self):
        walker = Walker(900, 880)
        for _ in range(MANY_FRAMES):
            walker.update(STREET, FACING_UP, 5.0)
        self.assertTrue(STREET.can_stand(walker.x, walker.y))
        self.assertGreater(walker.y, 700)

    def test_negative_time_after_a_load_does_not_move(self):
        walker = Walker(900, 880)
        walker.update(STREET, FACING_LEFT, -30.0)
        self.assertEqual((walker.x, walker.y), (900, 880))

    def test_legs_move_only_while_walking(self):
        walker = Walker(900, 880)
        columns = set()
        for _ in range(20):
            walker.update(STREET, FACING_RIGHT, MAX_STEP_SECONDS)
            columns.add(walker.column)
        self.assertEqual(columns, {0, 1, 2})
        walker.update(STREET, None, MAX_STEP_SECONDS)
        self.assertEqual(walker.column, STANDING_COLUMN)

    def test_key_cancels_the_clicked_path(self):
        walker = Walker(*STREET_START)
        walker.go_to(STREET, (1500, 900))
        walker.update(STREET, FACING_DOWN, MAX_STEP_SECONDS)
        self.assertEqual(walker.path, [])

    def test_reduced_motion_jumps_to_the_goal(self):
        walker = Walker(*STREET_START)
        walker.go_to(STREET, (1500, 900))
        walker.jump_to_goal()
        self.assertEqual((walker.x, walker.y), (1500, 900))
        self.assertEqual(walker.path, [])


class TestPath(unittest.TestCase):
    def test_path_never_crosses_a_wall(self):
        for scene in WALK_SCENES.values():
            for spot in scene.spots:
                walker = Walker(*starts_of(scene)[0])
                walker.go_to(scene, spot.pos)
                # o 1º trecho encaixa o boneco na grade
                walker.update(scene, None, MAX_STEP_SECONDS)
                while walker.path:
                    walker.update(scene, None, MAX_STEP_SECONDS)
                    self.assertTrue(scene.can_stand(walker.x, walker.y), (scene.scene_id, walker.x, walker.y))

    def test_clicking_a_wall_goes_to_the_nearest_floor(self):
        self.assertTrue(STREET.can_stand(*find_path(STREET, STREET_START, (900, 100))[-1]))


class TestPeople(unittest.TestCase):
    def test_goes_and_comes_back(self):
        person = Person("dalva", ((100, 100), (320, 100)))
        self.assertEqual(person.pose(0)[:2], ((100, 100), FACING_RIGHT))
        self.assertEqual(person.pose(1)[0], (210, 100))
        self.assertEqual(person.pose(3)[:2], ((210, 100), FACING_LEFT))
        self.assertEqual(person.pose(4)[0], (100, 100))


class TestVisits(unittest.TestCase):
    def test_everything_is_open_in_the_morning(self):
        self.assertTrue(all(can_visit(place, ()) for place in (PLACE_HOME, PLACE_CAFE, PLACE_WORK)))

    def test_only_the_cafe_closes_after_the_visit(self):
        visited = (PLACE_HOME, PLACE_CAFE)
        self.assertFalse(can_visit(PLACE_CAFE, visited))
        self.assertTrue(can_visit(PLACE_HOME, visited))
        self.assertTrue(can_visit(PLACE_WORK, visited))


if __name__ == "__main__":
    unittest.main()
