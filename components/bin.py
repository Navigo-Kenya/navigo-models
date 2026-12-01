"""Bin, single: a brushed-steel litter bin with a domed top, an opening at the front and a black base ring
(0.5 m across, 0.9 m)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import lathe  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("bin", "Bin")
P = k.palette()
dark = k.mat("bin_inside", "#141516", rough=0.9)

bm = bmesh.new()
lathe(bm, [(0.0, 0.0), (0.0, 0.24), (0.06, 0.24)], (0, 0, 0), "z", 32, mats=[1, 1, 1], closed=False)    # base ring
lathe(bm, [(0.06, 0.235), (0.7, 0.235), (0.74, 0.245), (0.8, 0.245), (0.86, 0.2), (0.89, 0.12), (0.9, 0.0)],
      (0, 0, 0), "z", 32, closed=False)                                     # body and domed top
slab(bm, -0.13, -0.25, 0.6, 0.13, -0.17, 0.72, 2, bevel=0.01)              # the opening (dark)
k.add("body", bm, [P["steel"], P["black"], dark], smooth=True)
k.smooth_by_angle(k.parts[-1], 35)

k.finish(bake={"body": 256}, ao_distance=0.2)
