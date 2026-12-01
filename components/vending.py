"""Vending machine, snacks: a red cabinet with a glass front over six rows of snacks on spirals, a keypad and
display on the right, and the pick-up flap at the bottom (1 x 0.8 m, 1.9 m)."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("vending", "Vending machine (snacks)")
P = k.palette()
red = k.mat("vending_red", "#B3202A", rough=0.35, coat=0.4)
inside = k.mat("vending_inside", "#2A2C30", rough=0.7)
M = [red, inside, P["black"], P["steel"]]

bm = bmesh.new()
slab(bm, -0.5, -0.36, 0.06, 0.5, 0.4, 1.9, 0, bevel=0.01)              # cabinet
for x in (-0.44, 0.44):                                                # feet
    slab(bm, x - 0.04, -0.3, 0.0, x + 0.04, 0.34, 0.06, 2)
slab(bm, -0.44, -0.366, 0.42, 0.24, -0.361, 1.82, 1)                   # the dark inside, behind the glass
for i in range(6):                                                     # shelves
    z = 0.48 + i * 0.22
    slab(bm, -0.44, -0.395, z, 0.24, -0.366, z + 0.015, 3)
slab(bm, -0.42, -0.4, 0.14, 0.22, -0.36, 0.34, 2, bevel=0.008)          # pick-up flap
slab(bm, 0.28, -0.39, 1.2, 0.46, -0.36, 1.55, 2)                       # keypad panel
for r in range(4):
    for c in range(3):
        slab(bm, 0.31 + c * 0.05, -0.4, 1.24 + r * 0.05, 0.35 + c * 0.05, -0.39, 1.28 + r * 0.05, 3)
slab(bm, 0.3, -0.395, 1.0, 0.44, -0.385, 1.1, 3)                       # coin and note slots
k.add("body", bm, M, smooth=False)

goods = [k.mat(f"snack_{i}", c, rough=0.35) for i, c in enumerate(["#F2C12E", "#D7263D", "#2A9D8F", "#F4A261", "#1D4E89", "#7B2D26"])]
goods.append(P["chrome"])
rnd = random.Random(5)
bm = bmesh.new()
for i in range(6):
    z = 0.495 + i * 0.22
    for j in range(5):
        x = -0.42 + j * 0.13
        g = rnd.randrange(6)
        h = rnd.uniform(0.12, 0.17)
        slab(bm, x + 0.01, -0.39, z, x + 0.11, -0.366, z + h, g, bevel=0.004)  # the front pack on each spiral
        tube(bm, (x + 0.06, -0.393, z + 0.03), (x + 0.06, -0.366, z + 0.03), 0.045, 8, 6)    # the spiral's end
k.add("goods", bm, goods, smooth=False, group="goods")

bm = bmesh.new()
slab(bm, -0.45, -0.405, 0.4, 0.25, -0.4, 1.84, 0)
k.add("glass", bm, [P["glass_clear"]], smooth=False, group="glass")
bm = bmesh.new()
slab(bm, 0.3, -0.395, 1.6, 0.44, -0.385, 1.68, 0)
k.add("lights", bm, [k.mat("neon_display", "#3FE08A", rough=0.3, emit="#3FE08A", emit_strength=1.0)], smooth=False, group="lights")

k.finish(bake={"body": 512, "goods": 256}, ao_distance=0.25)
