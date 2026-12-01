"""Security arch: the walk-through metal detector at a mall's or station's door: two grey side panels with
zone lights, a header with a status light, on base plates (1.2 x 0.8 m, 2.2 m). People walk through along Y."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from venue import Component, slab  # noqa: E402

k = Component("securityarch", "Security arch")
P = k.palette()
grey = k.mat("arch_grey", "#B9BDC1", rough=0.4)
trim = k.mat("arch_trim", "#3A3D42", rough=0.5)

bm = bmesh.new()
for sx in (-1, 1):
    x0, x1 = sorted((sx * 0.45, sx * 0.6))
    slab(bm, x0, -0.3, 0.04, x1, 0.3, 2.04, 0, bevel=0.02)                 # side panels
    slab(bm, x0 - 0.02, -0.4, 0.0, x1 + 0.02, 0.4, 0.04, 1)               # base plates
slab(bm, -0.6, -0.3, 2.04, 0.6, 0.3, 2.2, 0, bevel=0.02)                  # header
slab(bm, -0.25, -0.31, 2.08, 0.25, -0.3, 2.16, 1)                         # its display strip
k.add("body", bm, [grey, trim], smooth=False)

bm = bmesh.new()
for sx in (-1, 1):                                                        # zone lights on the inner faces
    x = sx * 0.445
    for i in range(6):
        z = 0.3 + i * 0.28
        slab(bm, min(x, x + sx * -0.005), -0.02, z, max(x, x + sx * -0.005), 0.02, z + 0.16, 0)
slab(bm, 0.12, -0.315, 2.1, 0.22, -0.31, 2.14, 1)
k.add("lights", bm, [k.mat("neon_zone", "#FFB347", rough=0.3, emit="#FFB347", emit_strength=0.8),
                     k.mat("neon_ok", "#2FBF71", rough=0.3, emit="#2FBF71", emit_strength=1.5)], smooth=False, group="lights")

k.finish(bake={"body": 512}, ao_distance=0.3)
