"""Mapa da cidade: os lugares da manhã e o caminho do boneco pela rua.

Spec: openspec/changes/add-city-map/proposal.md
"""

from dataclasses import dataclass
from itertools import pairwise
from math import hypot

PLACE_HOME = "home"
PLACE_CAFE = "cafe"
PLACE_WORK = "work"

STREET_Y = 800
WALK_PIXELS_PER_SECOND = 900


@dataclass(frozen=True)
class MapPlace:
    """Um lugar do mapa e o ponto da porta, onde o boneco para."""

    place_id: str
    name: str
    door: tuple[int, int]


@dataclass(frozen=True)
class WalkLeg:
    """Um trecho reto do caminho: até onde o boneco vai e em quantos segundos."""

    target: tuple[int, int]
    seconds: float


def walk_legs(start, end):
    """Os 3 trechos de uma porta a outra: desce até a rua, segue por ela e sobe até a porta."""
    corners = (start, (start[0], STREET_Y), (end[0], STREET_Y), end)
    return tuple(
        WalkLeg(target, hypot(target[0] - origin[0], target[1] - origin[1]) / WALK_PIXELS_PER_SECOND)
        for origin, target in pairwise(corners)
    )


def walk_seconds(legs):
    return sum(leg.seconds for leg in legs)


def can_visit(place_id, visited):
    """O café recebe 1 visita por manhã. Casa e trabalho estão sempre abertos."""
    return place_id != PLACE_CAFE or place_id not in visited
