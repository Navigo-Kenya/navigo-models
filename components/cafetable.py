"""Table and chairs, four seats: a round marble-topped bistro table on a pedestal, four rattan bistro chairs
drawn up to it (1.6 x 1.6 m; the table is 0.75 m, the chairs' backs a little higher)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("cafetable", "Table and chairs (four seats)", height=0.84)   # the chairs' backs rise above the table
P = k.palette()
marble = k.mat("marble", "#EEEBE6", rough=0.2)
rattan = k.mat("rattan", "#B58B57", rough=0.7)

bm = bmesh.new()
tube(bm, (0, 0, 0.72), (0, 0, 0.75), 0.4, 40, 0)                  # top
tube(bm, (0, 0, 0.69), (0, 0, 0.72), 0.12, 20, 1)                  # top's mount
tube(bm, (0, 0, 0.05), (0, 0, 0.69), 0.035, 14, 1)                 # pedestal
tube(bm, (0, 0, 0.0), (0, 0, 0.05), 0.26, 32, 1, r1=0.05)          # foot
k.add("table", bm, [marble, P["black"]], smooth=False, group="body")


def chair(angle):
    """A bistro chair at the table, facing it (built facing +Y, then turned and moved)."""
    bm = bmesh.new()
    for sx in (-1, 1):                                             # front legs, splayed a little
        tube(bm, (sx * 0.19, 0.19, 0.0), (sx * 0.17, 0.17, 0.44), 0.012, 8, 1)
    for sx in (-1, 1):                                             # back legs, carrying on as the back posts
        tube(bm, (sx * 0.19, -0.21, 0.0), (sx * 0.17, -0.17, 0.44), 0.012, 8, 1)
        tube(bm, (sx * 0.17, -0.17, 0.44), (sx * 0.17, -0.22, 0.84), 0.012, 8, 1)
    slab(bm, -0.2, -0.19, 0.44, 0.2, 0.2, 0.47, 0, bevel=0.01)     # woven seat
    for z in (0.62, 0.74):                                          # woven back bands
        slab(bm, -0.18, -0.215, z, 0.18, -0.195, z + 0.09, 0, bevel=0.005)
    tube(bm, (-0.17, 0.17, 0.2), (0.17, 0.17, 0.2), 0.008, 6, 1)   # stretchers
    tube(bm, (-0.17, -0.17, 0.2), (0.17, -0.17, 0.2), 0.008, 6, 1)
    r = 0.585
    rot = Matrix.Rotation(angle + math.pi / 2, 3, "Z")
    at = Vector((r * math.cos(angle), r * math.sin(angle), 0))
    for v in bm.verts:
        v.co = rot @ v.co + at
    return bm


for i in range(4):
    k.add(f"chair_{i}", chair(math.pi / 4 + i * math.pi / 2), [rattan, P["black"]], smooth=False, group="body")

k.finish(bake={"body": 512}, ao_distance=0.25)
