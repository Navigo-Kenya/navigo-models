"""Stage shelter, mabati: a matatu stage's shelter: four steel posts, a corrugated galvanised (mabati) roof
sloping to the back, a steel bench along the back, a stage sign on the front post (6 x 2.5 m, 2.8 m).

The road is in front (-Y)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, corrugated, slab  # noqa: E402

k = Component("shelter", "Stage shelter (mabati)")
P = k.palette()
mabati = k.mat("mabati", "#A9AFB4", rough=0.38, metal=0.85)
paint = k.mat("post_green", "#2F5D46", rough=0.5, metal=0.4)
yellow = k.mat("kerb_yellow", "#E8C33A", rough=0.6)


def roof_z(y):
    """Underside of the roof at y: 2.76 m at the front edge, 2.46 m at the back."""
    return 2.76 - (y + 1.25) / 2.5 * 0.3


bm = bmesh.new()
for x in (-2.8, 2.8):
    for y in (-1.0, 1.0):
        slab(bm, x - 0.04, y - 0.04, 0.0, x + 0.04, y + 0.04, roof_z(y) - 0.1, 0)      # posts
        slab(bm, x - 0.1, y - 0.1, 0.0, x + 0.1, y + 0.1, 0.012, 1)                     # base plates
for y in (-1.0, 1.0):                                                                   # purlins
    slab(bm, -3.0, y - 0.04, roof_z(y) - 0.1, 3.0, y + 0.04, roof_z(y) - 0.005, 0)
for x in (-2.8, 0.0, 2.8):                                                              # rafters, along the slope
    n = 6
    for i in range(n):
        y0 = -1.22 + 2.44 * i / n
        y1 = -1.22 + 2.44 * (i + 1) / n
        z = roof_z((y0 + y1) / 2)
        slab(bm, x - 0.025, y0, z - 0.09, x + 0.025, y1, z - 0.01, 0)
# Bench along the back: steel slats on three legs.
for x in (-2.2, 0.0, 2.2):
    slab(bm, x - 0.025, 0.62, 0.0, x + 0.025, 0.88, 0.42, 0)
for i in range(4):
    y = 0.6 + i * 0.075
    slab(bm, -2.4, y, 0.42, 2.4, y + 0.06, 0.45, 1)
slab(bm, -2.4, 0.92, 0.45, 2.4, 0.97, 0.9, 1)                                           # its backrest
for x in (-2.2, 0.0, 2.2):
    slab(bm, x - 0.025, 0.92, 0.42, x + 0.025, 0.97, 0.9, 0)
# Stage sign on the front-left post.
slab(bm, -2.76, -1.045, 1.9, -2.16, -1.035, 2.3, 2)
slab(bm, -2.76, -1.05, 2.26, -2.16, -1.045, 2.3, 3)
k.add("body", bm, [paint, P["steel"], P["white"], yellow], smooth=False)
k.text("STAGE", 0.14, (-2.46, -1.051, 2.08), (math.radians(90), 0, 0), P["black"], thicken=0.004)

bm = bmesh.new()
corrugated(bm, -3.0, 3.0, -1.25, 1.25, roof_z(-1.25), roof_z(1.25), mat=0)
k.add("roof", bm, [mabati], smooth=True, group="roof")

k.finish(bake={"body": 1024, "roof": 512}, dust=(0.0, 0.5, 0.3), ao_distance=0.5)
