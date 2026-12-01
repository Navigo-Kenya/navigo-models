"""Fence, chain-link: galvanised chain-link mesh on steel posts with a top rail, and three strands of barbed wire
on angled arms, as round Nairobi's yards and depots (4 m, 1.8 m with the wire)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, beam  # noqa: E402

k = Component("fence", "Fence (chain-link)")
P = k.palette()
galv = k.textured("galvanised", "#8E9499", "#B4B9BE", scale=8, rough=0.4, metal=0.85)

H = 1.5                     # top of the mesh
bm = bmesh.new()
for x in (-1.96, 0.0, 1.96):
    tube(bm, (x, 0, 0.0), (x, 0, H + 0.02), 0.03, 10, 0)                       # posts
    beam(bm, (x, 0, H), (x, -0.045, H + 0.29), 0.02, 0.02, 0)                  # barbed-wire arms, leaning out
tube(bm, (-2.0, 0, H), (2.0, 0, H), 0.02, 8, 0)                                # top rail
tube(bm, (-2.0, 0, 0.05), (2.0, 0, 0.05), 0.006, 4, 0)                         # tension wire
for i in range(3):                                                             # barbed wire strands
    t = (i + 1) / 3
    tube(bm, (-2.0, -0.045 * t, H + 0.29 * t), (2.0, -0.045 * t, H + 0.29 * t), 0.003, 4, 0)
# The mesh: wires on both diagonals, 6 cm diamonds.
P_ = 0.085
n = int((4.0 + H) / P_)
for i in range(n + 1):
    for sgn in (1, -1):
        c = -2.0 - H + i * P_ if sgn == 1 else -2.0 + i * P_
        # x = c + sgn * z, clipped to the panel
        z0, z1 = 0.05, H
        xa, xb = c + sgn * z0, c + sgn * z1
        za, zb = z0, z1
        if sgn == 1:
            if xa < -2.0: za, xa = za + (-2.0 - xa), -2.0
            if xb > 2.0: zb, xb = zb - (xb - 2.0), 2.0
        else:
            if xa > 2.0: za, xa = za + (xa - 2.0), 2.0
            if xb < -2.0: zb, xb = zb - (-2.0 - xb), -2.0
        if zb - za > 0.02:
            beam(bm, (xa, 0.0, za), (xb, 0.0, zb), 0.004, 0.004, 0, up=(0, 1, 0))
k.add("body", bm, [galv], smooth=False)

k.finish(bake={"body": 512}, ao_distance=0.15)
