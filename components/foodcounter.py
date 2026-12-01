"""Food counter: a food court's serving counter: a tiled front, a stainless top with six pans of food in a
bain-marie, a glass sneeze guard, and the tray slide along the front (4 x 1 m; 1.1 m, the guard a little higher).

Customers queue along the front (-Y); staff serve from behind."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bmesh  # noqa: E402

from kit import tube  # noqa: E402
from venue import Component, slab  # noqa: E402

k = Component("foodcounter", "Food counter", height=1.25)
P = k.palette()
tile = k.textured("tile_front", "#C25B33", "#D97A4E", kind="cells", scale=7, rough=0.3)
inox = k.textured("stainless", "#A9AEB3", "#CDD1D5", stretch=(10, 0.6, 1), scale=6, rough=0.28, metal=0.95)
foods = [k.textured(f"food_{i}", a, b, kind="cells", scale=40, rough=0.6) for i, (a, b) in enumerate(
    [("#C9A227", "#EBD27A"), ("#7A3B1E", "#A65A2E"), ("#3F6E2A", "#6E9E45"), ("#E8E2D0", "#FFFDF4"), ("#B5451B", "#D9763D"), ("#8A5A2B", "#C08A4E")])]
M = [tile, inox, P["black"], P["steel"]] + foods

bm = bmesh.new()
slab(bm, -2.0, -0.28, 0.1, 2.0, 0.5, 0.88, 0)                             # tiled body
slab(bm, -1.96, -0.24, 0.0, 1.96, 0.46, 0.1, 2)                          # plinth
slab(bm, -2.0, -0.3, 0.88, 2.0, 0.5, 0.92, 1, bevel=0.004)              # stainless top
slab(bm, -2.0, -0.5, 0.84, 2.0, -0.3, 0.87, 1)                         # tray slide
for x in (-1.6, 0.0, 1.6):
    slab(bm, x - 0.02, -0.48, 0.6, x + 0.02, -0.28, 0.84, 3)              # its brackets
for i in range(6):                                                       # pans of food
    x0 = -1.8 + i * 0.6
    slab(bm, x0, -0.2, 0.86, x0 + 0.54, 0.25, 0.93, 1)
    slab(bm, x0 + 0.03, -0.17, 0.92, x0 + 0.51, 0.22, 0.945, 4 + i)
for x in (-1.95, -0.65, 0.65, 1.95):                                     # sneeze guard posts
    tube(bm, (x, -0.25, 0.92), (x, -0.25, 1.24), 0.012, 8, 3)
k.add("body", bm, M, smooth=False)

bm = bmesh.new()
slab(bm, -1.97, -0.32, 1.06, 1.97, -0.2, 1.08, 0)                         # the guard's sloping pane (as a shelf)
slab(bm, -1.97, -0.27, 0.95, 1.97, -0.255, 1.24, 0)                      # and its front pane
k.add("glass", bm, [P["glass_clear"]], smooth=False, group="glass")

k.finish(bake={"body": 1024}, ao_distance=0.3)
