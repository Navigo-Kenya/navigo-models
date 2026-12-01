"""Directory totem: a freestanding wayfinding totem, white with a Navigo-orange head carrying an "i", and a lit
floor directory on both faces with a you-are-here dot (0.8 x 0.4 m, 2.2 m)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("totem", "Directory totem")
P = k.palette()

bm = bmesh.new()
slab(bm, -0.4, -0.2, 0.0, 0.4, 0.2, 0.06, 1, bevel=0.01)              # plinth
slab(bm, -0.36, -0.11, 0.06, 0.36, 0.11, 1.86, 0, bevel=0.02)          # body
slab(bm, -0.365, -0.115, 1.86, 0.365, 0.115, 2.2, 2, bevel=0.02)       # head
k.add("body", bm, [P["white"], P["concrete"], P["orange"]], smooth=False)
for side in (-1, 1):
    rot = (math.radians(90), 0, 0 if side < 0 else math.pi)
    k.text("i", 0.24, (0, side * 0.117, 2.0), rot, P["white"], thicken=0.006)

# The directory: a dark screen with the floor drawn on it, on both faces.
screen = k.mat("neon_screen", "#18222E", rough=0.15, emit="#0F1720", emit_strength=0.4)
units = [k.mat(f"neon_unit_{i}", c, rough=0.4, emit=c, emit_strength=0.55) for i, c in enumerate(["#9FC3E7", "#F3C98B", "#B7DFA8", "#E8A9A0", "#D2C1EA"])]
here = k.mat("neon_here", "#FF6F00", rough=0.4, emit="#FF6F00", emit_strength=1.5)
bm = bmesh.new()
plan = [(-0.26, 1.48, -0.06, 1.7, 0), (-0.02, 1.48, 0.26, 1.7, 1), (-0.26, 1.2, -0.12, 1.42, 2), (0.1, 1.2, 0.26, 1.42, 3),
        (-0.26, 0.86, 0.0, 1.1, 4), (0.06, 0.86, 0.26, 1.1, 0), (-0.26, 0.62, 0.26, 0.78, 2)]
for side in (-1, 1):
    y0, y1 = sorted((side * 0.111, side * 0.116))
    slab(bm, -0.3, y0, 0.56, 0.3, y1, 1.76, 0)
    ya, yb = sorted((side * 0.116, side * 0.118))
    for x0, z0, x1, z1, c in plan:
        slab(bm, x0, ya, z0, x1, yb, z1, 1 + c)
    tube(bm, (0.0, side * 0.116, 1.15), (0.0, side * 0.12, 1.15), 0.025, 12, 6)
k.add("lights", bm, [screen] + units + [here], smooth=False, group="lights")

k.finish(bake={"body": 256}, ao_distance=0.2)
