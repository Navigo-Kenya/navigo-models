"""Wall, plaster: a free-standing partition wall, plastered, with a skirting board on both faces and a capping
(4 m long, 0.2 m thick, 3 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, slab  # noqa: E402

k = Component("wall", "Wall (plaster)")
P = k.palette()
skirting = k.mat("skirting", "#5B5853", rough=0.5)

bm = bmesh.new()
slab(bm, -2.0, -0.09, 0.0, 2.0, 0.09, 2.97, 0)                       # the wall, plastered
slab(bm, -2.0, -0.1, 0.0, 2.0, 0.1, 0.1, 1, bevel=0.004)             # skirting, both faces
slab(bm, -2.0, -0.1, 2.97, 2.0, 0.1, 3.0, 1, bevel=0.004)            # capping
k.add("body", bm, [P["plaster"], skirting], smooth=False)

k.finish(bake={"body": 512}, ao_distance=0.3)
