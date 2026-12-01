"""Column, round: a plastered shaft on a square plinth, with a moulded base and a square capital (0.6 m, 4 m to the ceiling)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import lathe  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("column", "Column (round)")
P = k.palette()

bm = bmesh.new()
# Shaft: base moulding, a slight swell, the capital's echinus (axial z, radius).
profile = [(0.09, 0.27), (0.13, 0.26), (0.17, 0.235), (0.22, 0.215), (0.28, 0.205), (2.0, 0.205), (3.62, 0.2),
           (3.7, 0.21), (3.77, 0.235), (3.83, 0.265), (3.86, 0.28)]
lathe(bm, profile, (0, 0, 0), "z", 40, closed=False)
shaft = k.add("shaft", bm, [P["plaster"]], smooth=True)

bm = bmesh.new()
slab(bm, -0.3, -0.3, 0.0, 0.3, 0.3, 0.1, 0, bevel=0.012)        # plinth
slab(bm, -0.3, -0.3, 3.86, 0.3, 0.3, 3.94, 0, bevel=0.01)       # capital (abacus)
slab(bm, -0.285, -0.285, 3.94, 0.285, 0.285, 4.0, 0)             # where it meets the ceiling
k.add("blocks", bm, [P["plaster"]], smooth=False)

k.finish(bake={"body": 512}, ao_distance=0.25)
