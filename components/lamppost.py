"""Lamp post: a post-top LED lantern on a tapered steel pole, as in malls' car parks, plazas and parks
(0.3 x 0.3 m at its base, 6 m). The lantern is lit at night (its "neon" material)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import lathe, tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("lamppost", "Lamp post")
P = k.palette()
pole = k.mat("pole_grey", "#3B4045", rough=0.45, metal=0.7)

bm = bmesh.new()
slab(bm, -0.15, -0.15, 0.0, 0.15, 0.15, 0.025, 1)                     # base plate
for sx in (-1, 1):                                                     # its bolts
    for sy in (-1, 1):
        tube(bm, (sx * 0.11, sy * 0.11, 0.025), (sx * 0.11, sy * 0.11, 0.05), 0.012, 6, 1)
# Base cover, pole, and the lantern's housing and cap (axial z, radius).
lathe(bm, [(0.025, 0.13), (0.45, 0.1), (0.5, 0.075), (5.55, 0.05), (5.6, 0.06), (5.66, 0.13), (5.69, 0.145)], (0, 0, 0), "z", 24, closed=False)
lathe(bm, [(5.9, 0.15), (5.93, 0.15), (5.98, 0.08), (6.0, 0.02)], (0, 0, 0), "z", 24, closed=False)
k.add("body", bm, [pole, P["steel"]], smooth=True)

bm = bmesh.new()
tube(bm, (0, 0, 5.69), (0, 0, 5.9), 0.14, 24, 0)                       # the lit diffuser
k.add("lights", bm, [k.mat("neon_lamp", "#FFF8EC", rough=0.2, emit="#FFF1D6", emit_strength=2.0)], smooth=True, group="lights")

k.finish(bake={"body": 256}, ao_distance=0.2,
         shots=[("front", (2.4, -3.4, 3.4), (0, 0, 2.8), 40), ("lantern", (0.9, -1.2, 6.3), (0, 0, 5.8), 45), ("plan", (0.5, -1.2, 9.0), (0, 0, 2.0), 40)])
