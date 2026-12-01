"""Tree, acacia: an umbrella thorn acacia, the flat-topped tree of Nairobi's parks and roadsides (4 x 4 m, 7 m).

A short trunk forks low into leaning limbs that fork again and fan out under a wide, thin canopy: many small
clusters of leaves in a layer, flat underneath and gently domed on top, with sky between the clusters at the
edge. The limbs reach into the canopy, so it sits on them."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import capsule, tube  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

from venue import Component, roughen  # noqa: E402

k = Component("tree", "Tree (acacia)")
P = k.palette()
rnd = random.Random(11)

R = 1.82            # canopy radius (the clusters' centres; leaves reach a little further)
BASE, DOME = 5.75, 0.45

bm = bmesh.new()
tube(bm, (0, 0, 0.0), (0, 0, 0.3), 0.3, 14, 0, r1=0.19)                       # root flare
capsule(bm, (0, 0, 0.15), (0.08, 0.04, 1.9), 0.19, 0.15, 0, segs=12)          # trunk
fork = (0.08, 0.04, 1.85)
tips = []
for i, deg in enumerate((-25, 85, 200)):
    a = math.radians(deg + rnd.uniform(-10, 10))
    lean = 0.75 + 0.15 * i % 2
    mid = (fork[0] + lean * math.cos(a), fork[1] + lean * math.sin(a), 3.6 + 0.2 * (i % 2))
    capsule(bm, fork, mid, 0.13, 0.095, 0, segs=10)
    for turn in (-38, 0, 38):                                                  # the limb forks again
        b = a + math.radians(turn + rnd.uniform(-8, 8))
        reach = rnd.uniform(0.9, 1.2)
        end = (mid[0] + reach * math.cos(b), mid[1] + reach * math.sin(b), BASE + 0.15)
        knee = ((mid[0] + end[0]) / 2 + 0.1 * math.cos(b), (mid[1] + end[1]) / 2 + 0.1 * math.sin(b), (mid[2] + end[2]) / 2 + 0.25)
        capsule(bm, mid, knee, 0.07, 0.05, 0, segs=8)
        capsule(bm, knee, end, 0.05, 0.025, 0, segs=6)
        tips.append(end)
k.add("trunk", bm, [P["bark"]], smooth=True, group="trunk")

# The canopy: about a hundred leaf clumps (icospheres: no poles to pinch), packed in two layers over a
# shallow dome, flattened, each turned at random, the upper layer lighter (sunlit) than the lower.
def dome(r):
    return BASE + DOME * max(0.0, 1 - (r / R) ** 2)


bm = bmesh.new()
for layer, (count, lift, mat) in enumerate(((60, -0.08, 0), (46, 0.14, 1))):
    for j in range(count):
        r = R * math.sqrt(rnd.uniform(0.0, 1.0)) * (1.0 if layer == 0 else 0.9)
        a = rnd.uniform(0, 2 * math.pi)
        size = rnd.uniform(0.3, 0.44) * (1.0 - 0.18 * r / R)
        made = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=size)
        rot = Matrix.Rotation(rnd.uniform(0, math.pi), 3, Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 1)).normalized())
        at = Vector((r * math.cos(a), r * math.sin(a), dome(r) + lift + rnd.uniform(-0.05, 0.05)))
        for v in made["verts"]:
            c = rot @ v.co
            v.co = Vector((c.x, c.y, c.z * 0.55)) + at
        for f in {f for v in made["verts"] for f in v.link_faces}:
            f.material_index = mat
canopy = k.add("canopy", bm, [P["leaf"], P["leaf_light"]], smooth=True, group="foliage")
roughen(canopy, 0.13, scale=0.12, seed=2, depth=2)

k.finish(bake={"trunk": 512, "foliage": 1024}, dust=(0.0, 0.6, 0.35), ao_distance=0.35)
