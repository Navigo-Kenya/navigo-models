"""Checkout lane: a supermarket till: a belt the shopper unloads onto, the cashier's till with its screen and
card terminal, a bagging well, and a lane light on a pole (2.5 x 1 m; 1 m at the belt).

The shopper walks along the front (-Y); the cashier sits behind (+Y)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("checkout", "Checkout lane", height=1.9)       # the lane light's pole rises above the belt
P = k.palette()
belt = k.mat("belt", "#202224", rough=0.85)
body = k.mat("till_grey", "#D9DBDD", rough=0.45)
screen = k.mat("neon_till", "#1C2A36", rough=0.2, emit="#2A4A66", emit_strength=0.5)
lamp = k.mat("neon_lane", "#2FBF71", rough=0.3, emit="#2FBF71", emit_strength=1.5)
M = [body, belt, P["black"], P["steel"], P["stone"]]

bm = bmesh.new()
slab(bm, -1.25, -0.45, 0.1, 0.55, 0.15, 0.82, 0)                        # belt cabinet
slab(bm, -1.22, -0.42, 0.0, 0.52, 0.12, 0.1, 2)
slab(bm, -1.23, -0.43, 0.82, 0.53, 0.13, 0.86, 1)                       # the belt
for x in (-1.23, 0.53):
    tube(bm, (x, -0.43, 0.84), (x, 0.13, 0.84), 0.022, 10, 3)           # rollers at its ends
slab(bm, -1.25, 0.13, 0.86, 0.55, 0.17, 0.95, 0)                        # divider rail
slab(bm, 0.55, -0.45, 0.1, 1.25, 0.15, 0.7, 0)                          # bagging well
slab(bm, 0.58, -0.42, 0.7, 1.22, 0.12, 0.72, 3)
slab(bm, 0.55, 0.12, 0.7, 1.25, 0.15, 0.95, 0)
slab(bm, 0.6, 0.2, 0.0, 1.2, 0.5, 0.75, 0)                              # cashier's desk and the till
slab(bm, 0.58, 0.18, 0.75, 1.22, 0.52, 0.78, 4)
slab(bm, 0.75, 0.28, 0.78, 1.05, 0.48, 0.88, 2, bevel=0.01)             # cash drawer and till
tube(bm, (0.9, 0.45, 0.88), (0.9, 0.45, 1.05), 0.015, 8, 3)             # screen post
slab(bm, 0.66, -0.3, 0.95, 0.74, -0.2, 0.99, 2)                         # card terminal on its stand
tube(bm, (-1.2, 0.15, 0.95), (-1.2, 0.15, 1.85), 0.025, 10, 3)          # lane light pole
k.add("body", bm, M, smooth=False)

bm = bmesh.new()
slab(bm, 0.74, 0.43, 1.02, 1.06, 0.46, 1.22, 0)                         # till screen, facing the cashier
slab(bm, -1.32, 0.1, 1.78, -1.08, 0.2, 1.9, 1)                          # the lane's light (open: green)
k.add("lights", bm, [screen, lamp], smooth=False, group="lights")
k.text("4", 0.1, (-1.2, 0.098, 1.84), (1.5708, 0, 0), P["white"], thicken=0.004, group="lights")

k.finish(bake={"body": 512}, ao_distance=0.25)
