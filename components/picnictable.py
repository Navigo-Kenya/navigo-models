"""Picnic table: the timber A-frame picnic table of Nairobi's parks (Uhuru Park, the Arboretum): a slatted top
and a bench either side, joined by leaning legs and cross-braces (2 x 1.6 m, 0.75 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, beam, slab  # noqa: E402

k = Component("picnictable", "Picnic table")
P = k.palette()
timber = k.textured("weathered_timber", "#7D6450", "#A88C70", stretch=(0.4, 14, 14), scale=3, rough=0.8)

bm = bmesh.new()
for i in range(5):                                                       # top: five planks along X
    y = -0.38 + i * 0.155
    slab(bm, -1.0, y, 0.71, 1.0, y + 0.14, 0.75, 0, bevel=0.006)
for sy in (-1, 1):                                                       # benches: two planks each
    for j in range(2):
        y0 = sy * (0.55 + j * 0.13)
        slab(bm, -1.0, min(y0, y0 + sy * 0.12), 0.42, 1.0, max(y0, y0 + sy * 0.12), 0.45, 0, bevel=0.006)
for x in (-0.75, 0.75):                                                  # A-frames
    for sy in (-1, 1):
        beam(bm, (x, sy * 0.66, 0.0), (x, sy * 0.22, 0.71), 0.07, 0.04, 0, up=(1, 0, 0))   # legs, leaning in
    slab(bm, x - 0.035, -0.8, 0.375, x + 0.035, 0.8, 0.42, 0)            # bench bearer
    slab(bm, x - 0.035, -0.42, 0.66, x + 0.035, 0.42, 0.71, 0)           # top bearer
beam(bm, (-0.72, 0.0, 0.4), (0.0, 0.0, 0.69), 0.06, 0.04, 0)             # braces under the top
beam(bm, (0.72, 0.0, 0.4), (0.0, 0.0, 0.69), 0.06, 0.04, 0)
k.add("body", bm, [timber], smooth=False)

k.finish(bake={"body": 512}, dust=(0.0, 0.3, 0.3), ao_distance=0.25)
