"""Ticket counter: a booking-office counter: two windows of glass with a speaking grille and a slot in each,
a laminate front, the booking clerks' desk behind (3 x 1 m; 1.1 m at the counter, the glass to 2 m).

Passengers stand at the front (-Y)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("ticketcounter", "Ticket counter", height=2.0)
P = k.palette()
laminate = k.textured("laminate", "#2F5E8C", "#3C6FA1", stretch=(0.4, 6, 6), scale=4, rough=0.35)
screen = k.mat("neon_ticket", "#1C2A36", rough=0.2, emit="#2A4A66", emit_strength=0.5)
M = [laminate, P["stone"], P["black"], P["steel"], P["white"]]

bm = bmesh.new()
slab(bm, -1.5, -0.3, 0.1, 1.5, 0.0, 1.06, 0)                              # front
slab(bm, -1.47, -0.27, 0.0, 1.47, 0.0, 0.1, 2)
slab(bm, -1.5, -0.5, 1.06, 1.5, 0.05, 1.1, 1, bevel=0.005)                # counter top
slab(bm, -1.5, 0.05, 0.0, 1.5, 0.5, 0.75, 4)                              # clerks' desk
slab(bm, -1.52, 0.05, 0.75, 1.52, 0.5, 0.78, 1)
for x in (-1.5, 0.0, 1.5):                                                # glazing frames
    slab(bm, max(-1.5, x - 0.03), -0.04, 1.1, min(1.5, x + 0.03), 0.02, 2.0, 2)
slab(bm, -1.5, -0.04, 1.94, 1.5, 0.02, 2.0, 2)
for x in (-0.75, 0.75):
    slab(bm, x - 0.15, -0.05, 1.1, x + 0.15, 0.03, 1.16, 3)               # ticket slot
    tube(bm, (x, -0.035, 1.45), (x, 0.015, 1.45), 0.07, 20, 3)           # speaking grille
    slab(bm, x - 0.2, -0.065, 1.72, x + 0.2, -0.04, 1.86, 4)              # window number
k.add("body", bm, M, smooth=False)
for i, x in enumerate((-0.75, 0.75)):
    k.text(str(i + 1), 0.11, (x, -0.067, 1.79), (1.5708, 0, 0), P["black"], thicken=0.004)

bm = bmesh.new()
for x0, x1 in ((-1.47, -0.03), (0.03, 1.47)):
    slab(bm, x0, -0.012, 1.16, x1, 0.0, 1.94, 0)
k.add("glass", bm, [P["glass"]], smooth=False, group="glass")
bm = bmesh.new()
for x in (-0.75, 0.75):
    slab(bm, x - 0.22, 0.3, 0.78, x + 0.22, 0.32, 1.06, 0)                # clerks' screens
k.add("lights", bm, [screen], smooth=False, group="lights")

k.finish(bake={"body": 512}, ao_distance=0.3)
