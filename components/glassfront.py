"""Glass shopfront, black frame: a mall shop's glazed front: fixed panes in slim black mullions, double glass
doors in the middle with steel pull bars, and a fascia band above for the shop's sign (4 m, 3 m).

The mall side is the front (-Y)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("glassfront", "Glass shopfront (black frame)")
P = k.palette()
frame = k.mat("frame_black", "#1E1F21", rough=0.4, metal=0.7)
fascia = k.mat("fascia", "#2B2D31", rough=0.5)
M = [frame, fascia, P["chrome"], P["stone"]]

T = 0.06                    # the frame's depth
bm = bmesh.new()
slab(bm, -2.0, -0.075, 0.0, 2.0, 0.075, 0.04, 3)                        # stone threshold
slab(bm, -2.0, -T / 2, 0.04, 2.0, T / 2, 0.1, 0)                        # bottom rail
slab(bm, -2.0, -T / 2, 2.3, 2.0, T / 2, 2.36, 0)                        # transom
slab(bm, -2.0, -0.075, 2.36, 2.0, 0.075, 3.0, 1, bevel=0.006)           # fascia (the sign goes here)
for x in (-2.0, -1.0, -0.9, 0.9, 1.0, 2.0):                             # mullions; the doors' jambs at +-0.9/1.0
    slab(bm, max(-2.0, x - 0.03), -T / 2, 0.04, min(2.0, x + 0.03), T / 2, 2.3, 0)
slab(bm, -0.9, -T / 2, 0.04, 0.9, T / 2, 0.08, 0)
for x0, x1 in ((-0.87, -0.01), (0.01, 0.87)):                           # door leaves' frames
    for x in (x0, x1):
        slab(bm, x - 0.02, -0.02, 0.08, x + 0.02, 0.02, 2.28, 0)
    slab(bm, x0, -0.02, 0.08, x1, 0.02, 0.18, 0)
    slab(bm, x0, -0.02, 2.2, x1, 0.02, 2.28, 0)
for x in (-0.12, 0.12):                                                 # pull bars, both sides of the glass
    for y in (-0.06, 0.06):
        tube(bm, (x, y, 0.85), (x, y, 1.65), 0.016, 10, 2)
        for z in (0.9, 1.6):
            tube(bm, (x, 0.0, z), (x, y, z), 0.01, 8, 2)
k.add("body", bm, M, smooth=False)

bm = bmesh.new()
for x0, x1 in ((-1.97, -1.03), (-0.97, -0.93), (0.93, 0.97), (1.03, 1.97), (-0.85, -0.03), (0.03, 0.85)):
    z0, z1 = (0.1, 2.3) if abs(x0) > 0.9 else (0.18, 2.2)
    slab(bm, x0, -0.006, z0, x1, 0.006, z1, 0)
k.add("glass", bm, [P["glass"]], smooth=False, group="glass")

k.finish(bake={"body": 512}, ao_distance=0.25)
