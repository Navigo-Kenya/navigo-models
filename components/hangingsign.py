"""Hanging sign: a wayfinding sign hung over a corridor: a dark panel with white words and an arrow on both
faces, in English and Swahili, on two rods (2 x 0.1 m; the panel 2.6 to 3.05 m above the floor, its rods to 3.1 m).

Modelled at its height above the floor (the catalogue's elevation, 2.6 m)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

E = 2.6
k = Component("hangingsign", "Hanging sign", elevation=E)
P = k.palette()
panel = k.mat("sign_panel", "#1F2A37", rough=0.4)

bm = bmesh.new()
slab(bm, -1.0, -0.03, E, 1.0, 0.03, E + 0.45, 0, bevel=0.008)
for x in (-0.75, 0.75):
    tube(bm, (x, 0, E + 0.45), (x, 0, E + 0.5), 0.012, 8, 1)
k.add("body", bm, [panel, P["steel"]], smooth=False)

for side in (-1, 1):
    rot = (math.radians(90), 0, 0 if side < 0 else math.pi)
    y = side * 0.032
    k.text("Exit", 0.15, (-0.15 * -side, y, E + 0.27), rot, P["white"], thicken=0.004)
    k.text("Kutoka", 0.09, (-0.15 * -side, y, E + 0.11), rot, P["white"], thicken=0.003)
    # The arrow, pointing to the sign's right as you face it.
    bm = bmesh.new()
    ax = 0.7 * -side
    d = -side
    y0, y1 = sorted((y, y + side * 0.004))
    xa, xb = sorted((ax - 0.13 * d, ax + 0.02 * d))
    slab(bm, xa, y0, E + 0.2, xb, y1, E + 0.25, 0)                         # its shaft
    tip = [bm.verts.new((ax + 0.14 * d, y + side * 0.002, E + 0.225)), bm.verts.new((ax + 0.02 * d, y + side * 0.002, E + 0.31)),
           bm.verts.new((ax + 0.02 * d, y + side * 0.002, E + 0.14))]
    f = bm.faces.new(tip)
    f.normal_update()
    if f.normal.y * side < 0:
        f.normal_flip()
    k.add(f"arrow_{side}", bm, [P["white"]], smooth=False, group="body")

k.finish(bake={"body": 256}, ao_distance=0.15)
