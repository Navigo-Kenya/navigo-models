"""Table stall: a trader's table of fruit on a pavement or in a market: a timber table with a kikoi cloth over
it, piled with mangoes, oranges and avocados in their pyramids (2 x 1 m, 0.9 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import ellipsoid  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("tablestall", "Table stall")
P = k.palette()
timber = k.textured("rough_timber", "#6E5238", "#9C7A56", stretch=(0.4, 12, 12), scale=3, rough=0.9)
kikoi = k.textured("kikoi", "#C2462E", "#E07A3A", stretch=(30, 1, 1), scale=1, rough=0.9)
fruit = [k.mat("mango", "#D9A21B", rough=0.4), k.mat("orange", "#E8871E", rough=0.5), k.mat("avocado", "#3E4F24", rough=0.6)]
M = [timber, kikoi] + fruit

bm = bmesh.new()
for x in (-0.92, 0.92):
    for y in (-0.42, 0.42):
        slab(bm, x - 0.03, y - 0.03, 0.0, x + 0.03, y + 0.03, 0.7, 0)          # legs
slab(bm, -1.0, -0.5, 0.7, 1.0, 0.5, 0.73, 0)                                   # top
slab(bm, -1.0, -0.5, 0.73, 1.0, 0.5, 0.735, 1)                                 # the kikoi over it
slab(bm, -1.0, -0.505, 0.55, 1.0, -0.5, 0.735, 1)                              # hanging over the front
k.add("body", bm, M[:2], smooth=False)

# The fruit: its own part, not baked (packed small fruit would go black under the occlusion bake).
bm = bmesh.new()


def pile(cx, n, r, mat, squash=0.9):
    for layer in range(3):
        m = n - layer
        for i in range(m):
            for j in range(max(1, m - 1)):
                x = cx + (i - (m - 1) / 2) * r * 1.9
                y = (j - (max(1, m - 1) - 1) / 2) * r * 1.9
                ellipsoid(bm, (x, y, 0.735 + r * squash + layer * r * 1.45), (r, r * 0.9, r * squash), mat, segs=8, rings=5)


for i, cx in enumerate((-0.7, -0.35)):
    pile(cx, 3, 0.05, 0)                                                       # mangoes
for cx in (0.0, 0.32):
    pile(cx, 3, 0.04, 1, squash=1.0)                                           # oranges
pile(0.68, 3, 0.045, 2)                                                        # avocados
k.add("fruit", bm, fruit, smooth=True, group="fruit")

k.finish(bake={"body": 512}, dust=(0.0, 0.3, 0.3), ao_distance=0.2)
