"""Information desk: a mall's information desk: a curved white front with an orange "i" panel, a stone top with
a raised transaction ledge, and two staff screens behind (2.5 x 1.2 m, 1.1 m).

Visitors come to the curved front (-Y)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, prism, slab  # noqa: E402

k = Component("infodesk", "Information desk", height=1.3)    # the staff screens rise a little above the ledge
P = k.palette()
gloss = k.mat("gloss_white", "#F2F2EF", rough=0.2, coat=0.5)
screen = k.mat("neon_desk", "#1C2A36", rough=0.2, emit="#2A4A66", emit_strength=0.5)


def front(inset, n=24):
    """The desk's plan: straight at the back (+Y), a shallow curve at the front (-Y)."""
    hw, back, bulge = 1.25 - inset, 0.6 - inset, 0.6 - inset
    pts = []
    for i in range(n + 1):
        t = -1 + 2 * i / n
        pts.append((hw * t, -0.3 - bulge * math.cos(t * math.pi / 2) * 0.5 - 0.0))
    return pts + [(hw, back), (-hw, back)]


bm = bmesh.new()
prism(bm, front(0.05), 0.1, 1.0, 0)                                    # body
prism(bm, front(0.1), 0.0, 0.1, 1)                                     # recessed plinth
prism(bm, front(0.0), 1.0, 1.04, 2)                                    # stone top
prism(bm, [(x, y) for x, y in front(0.0)[:25]] + [(1.25, -0.2), (-1.25, -0.2)], 1.04, 1.1, 2)   # transaction ledge
slab(bm, -0.25, -0.64, 0.3, 0.25, -0.58, 0.8, 3)                       # the orange panel, with its "i"
k.add("body", bm, [gloss, P["black"], P["stone"], P["orange"]], smooth=False)
k.text("i", 0.38, (0, -0.645, 0.55), (math.radians(90), 0, 0), P["white"], thicken=0.008)

bm = bmesh.new()
for x in (-0.55, 0.55):
    slab(bm, x - 0.27, 0.2, 1.04, x + 0.27, 0.23, 1.3, 0)              # screens, facing the staff
k.add("lights", bm, [screen], smooth=False, group="lights")

k.finish(bake={"body": 512}, ao_distance=0.3)
