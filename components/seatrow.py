"""Row of seats: beam seating for a station's or an airport's waiting area: four perforated steel seats on a
beam carried by two legs, armrests between them (3 x 0.6 m; 0.45 m to the seat, the backs higher)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, beam, slab  # noqa: E402

k = Component("seatrow", "Row of seats", height=0.82)
P = k.palette()
seat = k.textured("perforated", "#4B5560", "#6B7682", kind="cells", scale=60, rough=0.45, metal=0.6)
M = [seat, P["steel"], P["black"]]

bm = bmesh.new()
slab(bm, -1.45, -0.04, 0.33, 1.45, 0.04, 0.39, 1)                        # the beam
for x in (-1.05, 1.05):                                                  # legs
    slab(bm, x - 0.03, -0.03, 0.0, x + 0.03, 0.03, 0.33, 1)
    slab(bm, x - 0.04, -0.28, 0.0, x + 0.04, 0.28, 0.025, 2)
for i in range(4):
    x = -1.11 + i * 0.74
    slab(bm, x - 0.3, -0.28, 0.42, x + 0.3, 0.2, 0.45, 0, bevel=0.01)     # seat pan
    beam(bm, (x, 0.22, 0.47), (x, 0.3, 0.82), 0.6, 0.03, 0, up=(0, -1, 0))  # back, leaning
    slab(bm, x - 0.04, -0.05, 0.39, x + 0.04, 0.05, 0.42, 1)              # bracket onto the beam
for i in range(5):                                                       # armrests
    x = -1.48 + i * 0.74
    slab(bm, x - 0.025, -0.18, 0.39, x + 0.025, 0.12, 0.62, 2)
k.add("body", bm, M, smooth=False)

k.finish(bake={"body": 512}, ao_distance=0.25)
