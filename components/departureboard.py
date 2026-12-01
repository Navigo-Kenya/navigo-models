"""Departure board: a double-sided board hung from the ceiling over a concourse: a slim dark housing with rows
of amber departures on both faces, on two rods (2 x 0.2 m; the board 2.4 to 3.3 m above the floor, its rods to 3.4 m).

Modelled at its height above the floor (the catalogue's elevation, 2.4 m)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

E = 2.4
k = Component("departureboard", "Departure board", elevation=E)
P = k.palette()
housing = k.mat("board_housing", "#1B1D20", rough=0.4, metal=0.4)
amber = k.mat("neon_amber", "#FFB000", rough=0.3, emit="#FFB000", emit_strength=1.2)
white = k.mat("neon_white", "#F5F5F5", rough=0.3, emit="#FFFFFF", emit_strength=0.9)

bm = bmesh.new()
slab(bm, -1.0, -0.075, E, 1.0, 0.075, E + 0.9, 0, bevel=0.01)
for x in (-0.7, 0.7):
    tube(bm, (x, 0, E + 0.9), (x, 0, E + 1.0), 0.015, 8, 1)
k.add("body", bm, [housing, P["steel"]], smooth=False)

bm = bmesh.new()
for side in (-1, 1):
    y0, y1 = sorted((side * 0.076, side * 0.08))
    slab(bm, -0.94, y0, E + 0.74, 0.94, y1, E + 0.84, 1)                 # header row (white)
    for r in range(5):                                                   # departures: time, destination, platform
        z = E + 0.08 + r * 0.13
        slab(bm, -0.92, y0, z, -0.68, y1, z + 0.07, 0)
        slab(bm, -0.6, y0, z, 0.35 - 0.12 * (r % 3), y1, z + 0.07, 0)
        slab(bm, 0.72, y0, z, 0.9, y1, z + 0.07, 0)
k.add("lights", bm, [amber, white], smooth=False, group="lights")
k.text("DEPARTURES", 0.06, (0, -0.081, E + 0.79), (math.radians(90), 0, 0), housing, thicken=0.003, group="lights")
k.text("DEPARTURES", 0.06, (0, 0.081, E + 0.79), (math.radians(90), 0, math.pi), housing, thicken=0.003, group="lights")

k.finish(bake={"body": 256}, ao_distance=0.2)
