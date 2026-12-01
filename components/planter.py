"""Planter, square: a tapered concrete trough with a lip, soil, and a mound of leafy plants (1 x 1 m, 0.8 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import loft  # noqa: E402
from venue import Component, foliage, slab  # noqa: E402

k = Component("planter", "Planter (square)")
P = k.palette()


def square(h, z):
    return [(-h, -h, z), (h, -h, z), (h, h, z), (-h, h, z)]


bm = bmesh.new()
# Outside tapering out to the lip, over the lip, down the inside to the soil.
loft(bm, [square(0.44, 0.0), square(0.47, 0.46), square(0.5, 0.48), square(0.5, 0.52), square(0.455, 0.52), square(0.455, 0.47)],
     cap_start=True, cap_end=True)
slab(bm, -0.42, -0.42, -0.003, 0.42, 0.42, 0.02, 1)            # dark foot
trough = k.add("trough", bm, [P["concrete"], P["rubber"]], smooth=False)
k.bevel(trough, 0.008, segments=2, angle=30)

bm = bmesh.new()
slab(bm, -0.455, -0.455, 0.46, 0.455, 0.455, 0.475, 0)
k.add("soil", bm, [P["soil"]], smooth=False)

blobs = [((-0.2, -0.18, 0.6), (0.24, 0.22, 0.18), 0), ((0.19, -0.2, 0.58), (0.23, 0.22, 0.16), 1),
         ((0.2, 0.2, 0.61), (0.24, 0.23, 0.18), 0), ((-0.19, 0.2, 0.58), (0.22, 0.22, 0.16), 1),
         ((0.0, 0.0, 0.64), (0.22, 0.22, 0.15), 0)]
foliage(k, "plants", blobs, [P["leaf"], P["leaf_light"]], seed=2, detail=0.06, segs=12, rings=8)

k.finish(bake={"body": 512, "foliage": 256}, ao_distance=0.2)
