"""Fare gates: a bank of four gate cabinets with three lanes between, glass flaps closed across each lane, a
card reader and a green arrow on each cabinet's top (3 x 0.4 m, 1.1 m). People pass through along Y."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, slab  # noqa: E402

k = Component("faregate", "Fare gates")
P = k.palette()
cab = k.textured("gate_steel", "#9AA0A6", "#C3C8CD", stretch=(1, 8, 1), scale=5, rough=0.3, metal=0.9)
top = k.mat("gate_top", "#202326", rough=0.3)
M = [cab, top, P["black"]]

W, LANE = 0.2, (3.0 - 4 * 0.2) / 3
xs = [-1.5 + W / 2 + i * (W + LANE) for i in range(4)]
bm = bmesh.new()
for x in xs:
    slab(bm, x - W / 2, -0.2, 0.0, x + W / 2, 0.2, 1.0, 0, bevel=0.015)   # cabinet
    slab(bm, x - W / 2, -0.2, 1.0, x + W / 2, 0.2, 1.06, 1, bevel=0.01)   # glass-black top
    slab(bm, x - 0.06, -0.15, 1.06, x + 0.06, -0.05, 1.08, 2)             # card reader
k.add("body", bm, M, smooth=False)

bm = bmesh.new()
for i in range(3):                                                        # flaps, closed across each lane
    x0 = xs[i] + W / 2
    for side in (0, 1):
        a = x0 + side * LANE / 2
        slab(bm, a + 0.01, -0.008, 0.45, a + LANE / 2 - 0.01, 0.008, 1.05, 0)
k.add("glass", bm, [P["glass"]], smooth=False, group="glass")

bm = bmesh.new()
for x in xs:
    slab(bm, x - 0.04, 0.04, 1.06, x + 0.04, 0.12, 1.07, 0)               # green arrow (go)
k.add("lights", bm, [k.mat("neon_go", "#2FBF71", rough=0.3, emit="#2FBF71", emit_strength=1.5)], smooth=False, group="lights")

k.finish(bake={"body": 512}, ao_distance=0.25)
