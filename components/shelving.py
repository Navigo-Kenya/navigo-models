"""Shelving, metal: a supermarket gondola, double-sided, four bays, stocked (4 x 0.6 m, 1.8 m).

Both long sides face shoppers; the front is -Y."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, slab  # noqa: E402

k = Component("shelving", "Shelving (metal)")
P = k.palette()
frame = k.mat("powder_white", "#E2E3E0", rough=0.5, metal=0.2)
strip = k.mat("price_strip", "#F4F1E6", rough=0.4)
M = [frame, P["black"], strip, P["steel"]]

bm = bmesh.new()
slab(bm, -2.0, -0.03, 0.1, 2.0, 0.03, 1.72, 0)                    # back panel (pegboard spine)
for x in (-2.0, -1.0, 0.0, 1.0, 2.0):                              # uprights
    x0, x1 = max(-2.0, x - 0.025), min(2.0, x + 0.025)
    slab(bm, x0, -0.04, 0.0, x1, 0.04, 1.8, 3)
slab(bm, -2.0, -0.05, 1.72, 2.0, 0.05, 1.8, 0)                    # top rail
for s in (-1, 1):
    y0, y1 = sorted((s * 0.03, s * 0.29))
    slab(bm, -1.99, y0, 0.0, 1.99, y1, 0.1, 1)                     # base plinth (kick plate)
    for z in (0.1, 0.5, 0.88, 1.26):                               # shelves, each with a price strip
        slab(bm, -1.99, y0, z, 1.99, y1, z + 0.022, 0)
        e0, e1 = sorted((s * 0.29, s * 0.3))
        slab(bm, -1.99, e0, z - 0.02, 1.99, e1, z + 0.035, 2)
k.add("body", bm, M, smooth=False)

# Stock: packs of different sizes and colours, faced up to the shelf edge.
goods = [k.mat(f"goods_{i}", c, rough=0.45) for i, c in enumerate(
    ["#D7263D", "#F4A261", "#2A9D8F", "#264653", "#E9C46A", "#F1FAEE", "#6A4C93", "#1D7A46"])]
rnd = random.Random(7)
bm = bmesh.new()
for s in (-1, 1):
    for z in (0.122, 0.522, 0.902, 1.282):
        room = 0.36 if z < 1.2 else 0.34
        for bay in range(4):
            x = -2.0 + bay + 0.04
            end = -2.0 + bay + 1 - 0.04
            kind = rnd.randrange(len(goods))
            while x < end - 0.06:
                w = min(rnd.uniform(0.07, 0.19), end - x)
                h = rnd.uniform(0.12, room)
                d = rnd.uniform(0.17, 0.24)
                if rnd.random() < 0.25:
                    kind = rnd.randrange(len(goods))
                y0 = s * 0.285
                y1 = s * (0.285 - d)
                slab(bm, x, min(y0, y1), z, x + w - 0.006, max(y0, y1), z + h, kind)
                x += w
k.add("goods", bm, goods, smooth=False, group="goods")

k.finish(bake={"body": 512, "goods": 512}, ao_distance=0.25)
