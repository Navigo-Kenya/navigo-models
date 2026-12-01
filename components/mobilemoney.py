"""M-Pesa agent booth: the green steel booth on Kenyan pavements and in malls: a window with a grille, a ledge to
write on, a white sign panel over the window, a roof with an overhang (1.5 x 1.5 m, 2.4 m).

No operator's logo: the sign says AGENT. The window is the front (-Y)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("mobilemoney", "M-Pesa agent booth")
P = k.palette()
green = k.mat("booth_green", "#2E8B3A", rough=0.45, metal=0.3)
dark = k.mat("interior", "#2B2F2C", rough=0.9)
M = [green, P["concrete"], dark, P["white"], P["black"], P["oak"]]

bm = bmesh.new()
slab(bm, -0.74, -0.74, 0.0, 0.74, 0.74, 0.1, 1)                   # concrete base
for sx in (-1, 1):                                                 # side walls
    x0, x1 = sorted((sx * 0.68, sx * 0.72))
    slab(bm, x0, -0.72, 0.1, x1, 0.72, 2.24, 0)
slab(bm, -0.68, 0.68, 0.1, 0.68, 0.72, 2.24, 0)                    # back wall
slab(bm, -0.68, -0.72, 0.1, 0.68, -0.68, 0.96, 0)                  # front, under the window
slab(bm, -0.68, -0.72, 1.84, 0.68, -0.68, 2.24, 0)                 # front, over the window
for sx in (-1, 1):                                                 # front, beside the window
    x0, x1 = sorted((sx * 0.55, sx * 0.68))
    slab(bm, x0, -0.72, 0.96, x1, -0.68, 1.84, 0)
slab(bm, -0.66, 0.6, 0.1, 0.66, 0.68, 2.24, 2)                     # the dark inside, seen through the window
slab(bm, -0.66, -0.66, 0.1, 0.66, 0.66, 0.12, 2)
slab(bm, -0.6, -0.66, 0.78, 0.6, -0.36, 0.82, 5)                   # the agent's desk inside
slab(bm, -0.6, -0.84, 0.94, 0.6, -0.68, 0.98, 5, bevel=0.004)      # ledge outside
for x in (-0.45, 0.45):                                            # ledge brackets
    slab(bm, x - 0.01, -0.8, 0.86, x + 0.01, -0.72, 0.94, 4)
# Window grille: vertical bars and a top and bottom rail.
for i in range(11):
    x = -0.5 + i * 0.1
    tube(bm, (x, -0.7, 0.98), (x, -0.7, 1.84), 0.007, 6, 4)
for z in (0.99, 1.83):
    tube(bm, (-0.55, -0.7, z), (0.55, -0.7, z), 0.009, 6, 4)
slab(bm, -0.62, -0.735, 1.9, 0.62, -0.72, 2.18, 3)                 # sign panel
slab(bm, -0.62, -0.738, 1.9, 0.62, -0.735, 1.95, 0)                # its green stripe
slab(bm, -0.8, -0.82, 2.24, 0.8, 0.78, 2.3, 0, bevel=0.006)        # roof, overhanging the front
slab(bm, -0.76, -0.78, 2.3, 0.76, 0.74, 2.36, 0)
k.add("body", bm, M, smooth=False)
k.text("AGENT", 0.15, (0, -0.739, 2.07), (math.radians(90), 0, 0), green, thicken=0.004)

k.finish(bake={"body": 512}, ao_distance=0.3)
