"""Boarding bay marker: the yellow box and number painted at a stage where a matatu pulls in, with reflective
road studs at its corners (1 x 1 m; paint and studs, 5 cm at most)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import lathe  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("baymarker", "Boarding bay marker")
paint = k.textured("road_paint", "#D9B22A", "#F2CD3A", scale=14, rough=0.7)
stud = k.mat("stud", "#E9E9E2", rough=0.3)

bm = bmesh.new()
T, Z = 0.08, 0.006                                                        # line width; thermoplastic thickness
slab(bm, -0.5, -0.5, 0.0, 0.5, -0.5 + T, Z, 0)
slab(bm, -0.5, 0.5 - T, 0.0, 0.5, 0.5, Z, 0)
slab(bm, -0.5, -0.5 + T, 0.0, -0.5 + T, 0.5 - T, Z, 0)
slab(bm, 0.5 - T, -0.5 + T, 0.0, 0.5, 0.5 - T, Z, 0)
for sx in (-1, 1):
    for sy in (-1, 1):
        lathe(bm, [(0.0, 0.05), (0.02, 0.045), (0.035, 0.02), (0.04, 0.0)], (sx * 0.42, sy * 0.42, 0), "z", 12, mats=[1] * 4, closed=False)
k.add("body", bm, [paint, stud], smooth=False)
k.text("3", 0.55, (0, 0.0, 0.0), (0, 0, 0), paint, extrude=Z / 2, group="body").location.z = Z / 2

k.finish(bake={"body": 256}, ao_distance=0.1,
         shots=[("front", (1.2, -1.8, 1.6), (0, 0, 0), 45), ("back", (-1.3, 1.6, 1.8), (0, 0, 0), 45), ("plan", (0.2, -0.4, 2.4), (0, 0, 0), 45)])
