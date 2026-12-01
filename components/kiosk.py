"""Kiosk, island: a mall island unit, cabinets on four sides with a way in at the back, glass display cases,
posts carrying a canopy with an orange fascia band, lit underneath (2.5 x 2.5 m, 2.6 m)."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("kiosk", "Kiosk (island)")
P = k.palette()
gloss = k.mat("gloss_white", "#F2F2EF", rough=0.2, coat=0.5)
M = [gloss, P["oak"], P["black"], P["stone"], P["chrome"], P["orange"]]

# Cabinets: front, two sides, and the back in two halves around the way in.
cabinets = [(-1.2, -1.2, 1.2, -0.7), (-1.2, -0.7, -0.7, 0.7), (0.7, -0.7, 1.2, 0.7), (-1.2, 0.7, -0.35, 1.2), (0.35, 0.7, 1.2, 1.2)]
bm = bmesh.new()
for x0, y0, x1, y1 in cabinets:
    slab(bm, x0, y0, 0.1, x1, y1, 1.0, 0)
    slab(bm, x0 + 0.04, y0 + 0.04, 0.0, x1 - 0.04, y1 - 0.04, 0.1, 2)
    slab(bm, x0 - 0.025, y0 - 0.025, 1.0, x1 + 0.025, y1 + 0.025, 1.04, 3, bevel=0.006)
# An oak band round the outside of the cabinets.
slab(bm, -1.205, -1.205, 0.55, 1.205, -1.19, 0.68, 1)
for sx in (-1, 1):
    x0, x1 = sorted((sx * 1.19, sx * 1.205))
    slab(bm, x0, -1.2, 0.55, x1, 1.2, 0.68, 1)
# Posts and the canopy, its fascia banded in Navigo orange.
for sx in (-1, 1):
    for sy in (-1, 1):
        tube(bm, (sx * 1.12, sy * 1.12, 1.04), (sx * 1.12, sy * 1.12, 2.32), 0.035, 12, 4)
slab(bm, -1.25, -1.25, 2.32, 1.25, 1.25, 2.6, 0, bevel=0.01)
for sy in (-1, 1):
    y0, y1 = sorted((sy * 1.25, sy * 1.262))
    slab(bm, -1.25, y0, 2.4, 1.25, y1, 2.52, 5)
for sx in (-1, 1):
    x0, x1 = sorted((sx * 1.25, sx * 1.262))
    slab(bm, x0, -1.25, 2.4, x1, 1.25, 2.52, 5)
k.add("body", bm, M, smooth=False)

# Glass display cases on the front and the sides, with goods inside.
bm = bmesh.new()
cases = [(-1.15, -1.15, 1.15, -0.9), (-1.15, -0.85, -0.9, 0.65), (0.9, -0.85, 1.15, 0.65)]
for x0, y0, x1, y1 in cases:
    slab(bm, x0, y0, 1.04, x1, y1, 1.32, 0)
k.add("glass", bm, [P["glass_clear"]], smooth=False, group="glass")
goods = [k.mat(f"goods_{i}", c, rough=0.35) for i, c in enumerate(["#1E2A38", "#D7263D", "#F1FAEE", "#2A9D8F", "#E9C46A"])]
rnd = random.Random(3)
bm = bmesh.new()
for x0, y0, x1, y1 in cases:
    along_x = (x1 - x0) > (y1 - y0)
    t, end = (x0 + 0.05, x1 - 0.05) if along_x else (y0 + 0.05, y1 - 0.05)
    while t < end - 0.08:
        w = rnd.uniform(0.07, 0.12)
        h = rnd.uniform(0.04, 0.16)
        c = (y0 + y1) / 2 if along_x else (x0 + x1) / 2
        if along_x:
            slab(bm, t, c - 0.05, 1.04, t + w, c + 0.05, 1.04 + h, rnd.randrange(5))
        else:
            slab(bm, c - 0.05, t, 1.04, c + 0.05, t + w, 1.04 + h, rnd.randrange(5))
        t += w + rnd.uniform(0.03, 0.08)
k.add("goods", bm, goods, smooth=False, group="goods")

# The canopy's light panel, underneath.
bm = bmesh.new()
slab(bm, -1.05, -1.05, 2.31, 1.05, 1.05, 2.32, 0)
k.add("lights", bm, [k.mat("neon_panel", "#FFF6E5", rough=0.3, emit="#FFF1D6", emit_strength=1.2)], smooth=False, group="lights")

k.finish(bake={"body": 1024, "goods": 256}, ao_distance=0.35)
