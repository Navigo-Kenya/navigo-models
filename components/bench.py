"""Bench, wood: a backless bench of four hardwood slats on two black steel frames (1.8 x 0.6 m, 0.45 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, slab  # noqa: E402

k = Component("bench", "Bench (wood)")
P = k.palette()
teak = k.mat("teak", "#9A6A3F", rough=0.6)

bm = bmesh.new()
for x in (-0.68, 0.68):                                            # end frames: two legs, a top bar, a foot
    for y in (-0.22, 0.22):
        slab(bm, x - 0.03, y - 0.03, 0.03, x + 0.03, y + 0.03, 0.39, 1)
    slab(bm, x - 0.03, -0.26, 0.37, x + 0.03, 0.26, 0.415, 1)
    slab(bm, x - 0.04, -0.3, 0.0, x + 0.04, 0.3, 0.03, 1)
slab(bm, -0.68, -0.015, 0.34, 0.68, 0.015, 0.37, 1)                # stretcher under the seat
w, gap = 0.11, 0.025
y = -(4 * w + 3 * gap) / 2
for _ in range(4):                                                 # slats
    slab(bm, -0.9, y, 0.415, 0.9, y + w, 0.45, 0, bevel=0.007)
    y += w + gap
k.add("body", bm, [teak, P["black"]], smooth=False)

k.finish(bake={"body": 512}, ao_distance=0.2)
