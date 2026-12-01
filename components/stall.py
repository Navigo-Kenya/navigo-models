"""Market stall, mabati roof: a mama mboga's stall: four timber poles, a mabati roof sloping to the back, a
timber counter at the front piled with tomatoes, onions, sukuma wiki and bananas, and sacks of potatoes on the
ground (2.5 x 2 m, 2.4 m). Shoppers come to the front (-Y)."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import ellipsoid  # noqa: E402
from venue import Component, beam, corrugated, slab  # noqa: E402

k = Component("stall", "Market stall (mabati roof)")
P = k.palette()
timber = k.textured("rough_timber", "#6E5238", "#9C7A56", stretch=(0.4, 12, 12), scale=3, rough=0.9)
mabati = k.textured("mabati", "#7F868C", "#B3B9BE", stretch=(12, 0.5, 1), scale=4, rough=0.38, metal=0.85)
sack = k.textured("sisal_sack", "#B49A6A", "#D3BC8C", kind="cells", scale=40, rough=1.0)
produce = {
    "tomato": k.mat("tomato", "#C8281E", rough=0.3),
    "onion": k.mat("onion", "#A8483C", rough=0.4),
    "sukuma": k.textured("sukuma", "#2D5A27", "#4F8A3A", kind="cells", scale=25, rough=0.6),
    "banana": k.mat("banana", "#E2C341", rough=0.5),
    "potato": k.mat("potato", "#B08A5A", rough=0.9),
}
rnd = random.Random(9)


def roof_z(y):
    return 2.4 - (y + 1.0) / 2.0 * 0.3


bm = bmesh.new()
for x in (-1.15, 1.15):
    for y in (-0.9, 0.9):
        beam(bm, (x, y, 0.0), (x, y, roof_z(y) - 0.02), 0.08, 0.08, 0)              # poles
slab(bm, -1.2, -0.95, 0.82, 1.2, -0.4, 0.86, 0)                                    # counter top
for x in (-1.1, 0.0, 1.1):
    slab(bm, x - 0.03, -0.92, 0.0, x + 0.03, -0.86, 0.82, 0)                        # its legs
slab(bm, -1.2, -0.95, 0.5, 1.2, -0.93, 0.82, 0)                                    # front boards
for y in (-0.9, 0.9):
    slab(bm, -1.25, y - 0.04, roof_z(y) - 0.08, 1.25, y + 0.04, roof_z(y) - 0.01, 0)   # roof bearers
for x in (-0.7, 0.1, 0.8):                                                          # sacks of potatoes behind
    ellipsoid(bm, (x, 0.35, 0.3), (0.24, 0.22, 0.3), 1, segs=12, rings=8)
k.add("body", bm, [timber, sack], smooth=True)
k.smooth_by_angle(k.parts[-1], 40)

# The produce: its own part, not baked (packed small produce would go black under the occlusion bake).
bm = bmesh.new()


def pile(cx, cy, kind, n, r, layers=3):
    """A pyramid of produce, as it's stacked on a stall (tomatoes in fours)."""
    mi = list(produce).index(kind)
    for layer in range(layers):
        m = n - layer
        for i in range(m):
            for j in range(m):
                x = cx + (i - (m - 1) / 2) * r * 1.9
                y = cy + (j - (m - 1) / 2) * r * 1.9
                ellipsoid(bm, (x, y, 0.86 + r + layer * r * 1.5), (r, r, r * 0.9), mi, segs=8, rings=5)


pile(-0.85, -0.68, "tomato", 3, 0.035)
pile(-0.45, -0.68, "tomato", 3, 0.035)
pile(-0.05, -0.68, "onion", 3, 0.033)
for i in range(4):                                                                  # sukuma wiki bunches
    ellipsoid(bm, (0.35 + i * 0.09, -0.6, 0.92), (0.05, 0.11, 0.05), 2, segs=10, rings=6)
for i in range(3):                                                                  # banana hands
    x = 0.8 + i * 0.11
    for j in range(5):
        a = math.radians(-30 + j * 15)
        ellipsoid(bm, (x + 0.05 * math.sin(a), -0.65 + 0.06 * math.cos(a), 0.9), (0.018, 0.075, 0.02), 3, segs=6, rings=4)
for x in (-0.7, 0.1, 0.8):                                                          # potatoes on top of the sacks
    for i in range(6):
        ellipsoid(bm, (x + rnd.uniform(-0.12, 0.12), 0.35 + rnd.uniform(-0.1, 0.1), 0.6), (0.045, 0.04, 0.035), 4, segs=6, rings=4)
k.add("produce", bm, list(produce.values()), smooth=True, group="produce")

bm = bmesh.new()
corrugated(bm, -1.3, 1.3, -1.0, 1.0, roof_z(-1.0), roof_z(1.0), mat=0)
k.add("roof", bm, [mabati], smooth=True, group="roof")

k.finish(bake={"body": 1024, "roof": 512}, dust=(0.0, 0.5, 0.35), ao_distance=0.35)
