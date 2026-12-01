"""Railing, glass: a frameless-look glass balustrade for a mall's upper-floor edge: toughened glass panels in a
steel base shoe, a round steel handrail on top (4 m, 1.1 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("railing", "Railing (glass)")
P = k.palette()

bm = bmesh.new()
slab(bm, -2.0, -0.05, 0.0, 2.0, 0.05, 0.12, 0, bevel=0.006)            # base shoe
tube(bm, (-2.0, 0, 1.075), (2.0, 0, 1.075), 0.025, 16, 1)              # handrail
for i in range(5):                                                      # handrail standoffs on the glass
    x = -1.8 + i * 0.9
    slab(bm, x - 0.015, -0.012, 0.98, x + 0.015, 0.012, 1.06, 1)
k.add("body", bm, [P["steel"], P["chrome"]], smooth=False)

bm = bmesh.new()
for i in range(4):
    x0 = -2.0 + i * 1.0 + 0.005
    slab(bm, x0, -0.006, 0.1, x0 + 0.99, 0.006, 1.04, 0)
k.add("glass", bm, [P["glass"]], smooth=False, group="glass")

k.finish(bake={"body": 256}, ao_distance=0.2)
