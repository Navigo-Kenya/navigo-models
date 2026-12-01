"""Shrub or hedge: a clipped, leafy shrub (a bougainvillea- or duranta-type bush as planted in Nairobi's malls
and roundabouts) on a ring of bark mulch (1.5 x 1.5 m, 1.2 m)."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, roughen  # noqa: E402

k = Component("shrub", "Shrub or hedge")
P = k.palette()
mulch = k.textured("mulch", "#3B2A1C", "#6A4B30", kind="cells", scale=30, rough=1.0)
rnd = random.Random(4)

bm = bmesh.new()
tube(bm, (0, 0, 0.0), (0, 0, 0.03), 0.74, 32, 0)
k.add("mulch", bm, [mulch], smooth=False, group="body")

# Clumps packed into a rounded mound: low and wide at the base, crowned above.
bm = bmesh.new()
for j in range(44):
    a = rnd.uniform(0, 2 * math.pi)
    u = rnd.uniform(0, 1)
    z = 0.2 + 0.75 * u
    r = 0.5 * math.sqrt(max(0.0, 1 - ((z - 0.45) / 0.65) ** 2)) * rnd.uniform(0.55, 1.0)
    size = rnd.uniform(0.2, 0.3)
    made = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=size)
    rot = Matrix.Rotation(rnd.uniform(0, math.pi), 3, Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 1)).normalized())
    at = Vector((r * math.cos(a), r * math.sin(a), z))
    for v in made["verts"]:
        v.co = rot @ v.co * Vector((1, 1, 0.85)) + at
    for f in {f for v in made["verts"] for f in v.link_faces}:
        f.material_index = 1 if z > 0.6 else 0
bush = k.add("bush", bm, [P["leaf"], P["leaf_light"]], smooth=True, group="foliage")
roughen(bush, 0.08, scale=0.08, seed=3)

k.finish(bake={"body": 256, "foliage": 512}, dust=(0.0, 0.3, 0.3), ao_distance=0.25)
