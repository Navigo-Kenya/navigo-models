"""Counter, wood: a service counter with a fluted oak front, a stone top and cupboards on the staff side (3 x 0.8 m, 1.1 m).

The customer side is the front (-Y); the staff stand behind it (+Y)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("counter", "Counter (wood)")
P = k.palette()
M = [P["wood"], P["oak"], P["black"], P["stone"], P["chrome"]]

bm = bmesh.new()
slab(bm, -1.47, -0.33, 0.1, 1.47, 0.35, 1.06, 0)                  # carcass
slab(bm, -1.43, -0.28, 0.0, 1.43, 0.31, 0.1, 2)                   # recessed kick plinth
# Fluted front: oak staves with shadow gaps between them.
n = 24
pitch = 2.88 / n
for i in range(n):
    x = -1.44 + pitch * (i + 0.5)
    slab(bm, x - pitch * 0.4, -0.36, 0.12, x + pitch * 0.4, -0.33, 1.02, 1, bevel=0.006)
# Staff side: three cupboard doors, slightly proud, each with a pull.
for i in range(3):
    x0 = -1.42 + i * 0.96
    slab(bm, x0, 0.35, 0.16, x0 + 0.9, 0.365, 1.0, 1, bevel=0.004)
    tube(bm, (x0 + 0.45 - 0.12, 0.385, 0.9), (x0 + 0.45 + 0.12, 0.385, 0.9), 0.008, 8, 4)
k.add("body", bm, M, smooth=False)

bm = bmesh.new()
slab(bm, -1.5, -0.4, 1.06, 1.5, 0.4, 1.1, 0, bevel=0.008)        # stone top, overhanging the customer side
k.add("top", bm, [P["stone"]], smooth=False, group="body")

# A card terminal on its stand, near the right end.
bm = bmesh.new()
slab(bm, 1.05, -0.12, 1.1, 1.13, 0.0, 1.115, 0)
slab(bm, 1.06, -0.1, 1.115, 1.12, -0.02, 1.15, 0, bevel=0.004)
k.add("terminal", bm, [P["black"]], smooth=False, group="body")

k.finish(bake={"body": 512}, ao_distance=0.25)
