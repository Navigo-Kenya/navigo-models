"""
Venue components: the things placed inside and around a venue in the
console's builder (counters, shelving, trees, a matatu stage's shelter…),
one model per entry of the api's VenueCatalog::FIXTURES.

Conventions, on top of kit.py's:
  - the catalogue's size is the footprint: its width along X, its depth
    along Y, as the console draws it at angle 0 (width east, depth north);
  - the front (the side people use: a counter's customer side, a booth's
    window) faces -Y, like the vehicles;
  - origin on the floor, at the footprint's centre; a hanging component is
    modelled at its catalogue elevation, so it hangs where it's placed;
  - small textures and few triangles: a venue can hold hundreds of these.

Each script builds one component's default variant into components/<key>.glb;
other variants come later as <key>-<variant>.glb.
"""
import math

import bmesh
import bpy

from mathutils import Vector

from kit import Kit, box, lin

# What each component must measure (VenueCatalog::FIXTURES): [width, depth], height.
CATALOG = {
    "column": ((0.6, 0.6), 4.0),
    "planter": ((1.0, 1.0), 0.8),
    "kiosk": ((2.5, 2.5), 2.6),
    "mobilemoney": ((1.5, 1.5), 2.4),
    "counter": ((3.0, 0.8), 1.1),
    "shelving": ((4.0, 0.6), 1.8),
    "cafetable": ((1.6, 1.6), 0.75),
    "bench": ((1.8, 0.6), 0.45),
    "shelter": ((6.0, 2.5), 2.8),
    "tree": ((4.0, 4.0), 7.0),
    "lamppost": ((0.3, 0.3), 6.0),
    "totem": ((0.8, 0.4), 2.2),
    "wall": ((4.0, 0.2), 3.0),
    "glassfront": ((4.0, 0.15), 3.0),
    "railing": ((4.0, 0.1), 1.1),
    "checkout": ((2.5, 1.0), 1.0),
    "infodesk": ((2.5, 1.2), 1.1),
    "vending": ((1.0, 0.8), 1.9),
    "bin": ((0.5, 0.5), 0.9),
    "securityarch": ((1.2, 0.8), 2.2),
    "foodcounter": ((4.0, 1.0), 1.1),
    "seatrow": ((3.0, 0.6), 0.45),
    "ticketcounter": ((3.0, 1.0), 1.1),
    "faregate": ((3.0, 0.4), 1.1),
    "departureboard": ((2.0, 0.2), 1.0),
    "baymarker": ((1.0, 1.0), 0.05),
    "shrub": ((1.5, 1.5), 1.2),
    "fence": ((4.0, 0.1), 1.8),
    "picnictable": ((2.0, 1.6), 0.75),
    "stall": ((2.5, 2.0), 2.4),
    "tablestall": ((2.0, 1.0), 0.9),
    "hangingsign": ((2.0, 0.1), 0.5),
}


class Component(Kit):
    def __init__(self, key, title, variant=None, height=None, elevation=0.0):
        """height: what the model really measures, when the catalogue's height is a
        working height (a seat, a counter top) and the model has more above it.
        elevation: a hanging component's height above the floor (the catalogue's)."""
        super().__init__(key if variant is None else f"{key}-{variant}", title)
        (self.w, self.d), self.h = CATALOG[key]
        self.expect_h = height or self.h
        self.elevation = elevation
        self.meta.update({"component": key, "variant": variant, "footprint_m": [self.w, self.d], "catalog_height_m": self.h,
                          "elevation_m": elevation})

    def palette(self):
        """Materials most components share."""
        m = self.mat
        t = self.textured
        return {
            "steel": t("steel", "#7F858A", "#9CA1A6", stretch=(1, 1, 8), scale=6, rough=0.45, metal=0.9),
            "chrome": m("chrome", "#D5D8DB", rough=0.15, metal=1.0),
            "black": m("black_metal", "#26282B", rough=0.55, metal=0.6),
            "rubber": m("rubber", "#1A1A1A", rough=0.9),
            "plaster": t("plaster", "#DCD7CC", "#F0ECE4", scale=2.5, rough=0.85),
            "concrete": t("concrete", "#97918A", "#BEB9AF", scale=5, rough=0.92),
            "wood": t("wood", "#7A4E2E", "#B07B4C", stretch=(0.5, 14, 14), scale=3, rough=0.6),
            "oak": t("oak", "#A47A4E", "#D6AC7A", stretch=(0.5, 14, 14), scale=3, rough=0.55),
            "stone": t("stone", "#C4BDB1", "#E6E2DA", scale=1.6, detail=12, rough=0.3),
            "white": m("white", "#F3F3F0", rough=0.4),
            "orange": m("navigo_orange", "#FF6F00", rough=0.45),
            "glass": m("glass", "#A9C8D8", rough=0.04, alpha=0.32),
            # Display glass (cases, a vending machine's front): clear enough to see what's behind it.
            "glass_clear": m("glass_clear", "#DDEBF2", rough=0.02, alpha=0.12),
            "soil": t("soil", "#33241A", "#5C4532", scale=12, rough=1.0),
            "leaf": t("leaf", "#2F4A1A", "#577A2E", kind="cells", scale=22, rough=0.85),
            "leaf_light": t("leaf_light", "#46642A", "#74924A", kind="cells", scale=22, rough=0.85),
            "bark": t("bark", "#3E3127", "#7A6550", stretch=(10, 10, 0.6), scale=3, rough=0.95),
        }

    def textured(self, name, dark, light, kind="noise", stretch=(1, 1, 1), scale=4.0, detail=6.0, rough=0.6, metal=0.0):
        """A material whose colour varies between dark and light: grain (stretch it along
        the grain), mottling, or leaves (cells). It's baked into the component's texture
        with the ambient occlusion, so it costs nothing at run time."""
        if name in self.materials:
            return self.materials[name]
        m = self.mat(name, light, rough=rough, metal=metal)
        N, L = m.node_tree.nodes, m.node_tree.links
        co = N.new("ShaderNodeTexCoord")
        mp = N.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = tuple(scale * c for c in stretch)
        L.new(co.outputs["Object"], mp.inputs["Vector"])
        if kind == "cells":
            tex = N.new("ShaderNodeTexVoronoi")
            tex.feature = "F1"
            fac = tex.outputs["Distance"]
        else:
            tex = N.new("ShaderNodeTexNoise")
            tex.inputs["Detail"].default_value = detail
            tex.inputs["Roughness"].default_value = 0.6
            fac = tex.outputs["Fac"]
        L.new(mp.outputs["Vector"], tex.inputs["Vector"])
        ramp = N.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.3
        ramp.color_ramp.elements[0].color = lin(dark)
        ramp.color_ramp.elements[1].position = 0.72
        ramp.color_ramp.elements[1].color = lin(light)
        L.new(fac, ramp.inputs["Fac"])
        L.new(ramp.outputs["Color"], N["Principled BSDF"].inputs["Base Color"])
        return m

    def finish(self, bake=None, dust=(0.0, 0.0, 0.0), ao_distance=0.3, shots=None):
        # Each shot frames the whole component: the camera stands back far enough for the
        # sphere around it to fit the frame's height (45 mm lens, 560 x 380: about 30 degrees).
        h = self.h
        radius = 0.5 * math.sqrt(self.w ** 2 + self.d ** 2 + h ** 2)
        dist = radius / math.sin(math.radians(14.5)) * 1.05

        def shot(name, direction, lens=45):
            n = math.sqrt(sum(c * c for c in direction))
            at = (0.0, 0.0, self.elevation + 0.5 * h)
            return (name, tuple(at[i] + direction[i] / n * dist * 45 / lens for i in range(3)), at, lens)

        shots = shots or [shot("front", (0.55, -0.85, 0.45)), shot("back", (-0.6, 0.8, 0.5)), shot("plan", (0.12, -0.3, 1.0))]
        super().finish(bake=bake or {"body": 512}, dust=dust, ao_distance=ao_distance, shots=shots)
        # Built to the catalogue: the console places it on that footprint.
        w, d, hh = self.meta["width_m"], self.meta["length_m"], self.meta["height_m"]
        for what, got, want in (("width", w, self.w), ("depth", d, self.d), ("height", hh, self.expect_h)):
            if abs(got - want) > max(0.12 * want, 0.05):
                print(f"[{self.name}] WARNING: {what} {got} m, the catalogue says {want} m")


# ── Shared parts ─────────────────────────────────────────────────────────


def slab(bm, x0, y0, z0, x1, y1, z1, mat=0, bevel=0.0):
    """A box from its two corners (easier to read than centre and size)."""
    return box(bm, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (x1 - x0, y1 - y0, z1 - z0), mat, bevel=bevel, segments=2)


def foliage(k, name, blobs, mats, seed=1, detail=0.18, group="foliage", segs=14, rings=9):
    """A canopy from overlapping blobs [(centre, radii, mat index)], roughened
    by a cloud texture so it reads as leaves, not as balls."""
    from kit import ellipsoid
    bm = bmesh.new()
    for c, radii, mi in blobs:
        ellipsoid(bm, c, radii, mi, segs=segs, rings=rings)
    ob = k.add(name, bm, mats, smooth=True, group=group)
    return roughen(ob, detail, seed=seed)


def roughen(ob, strength, scale=0.35, seed=1, depth=2):
    """Displace a surface by a cloud texture: leaves, not balls."""
    tex = bpy.data.textures.new(f"{ob.name}_clouds", "CLOUDS")
    tex.noise_scale = scale
    tex.noise_depth = depth
    tex.noise_basis = ["BLENDER_ORIGINAL", "ORIGINAL_PERLIN", "IMPROVED_PERLIN"][seed % 3]
    d = ob.modifiers.new("leaves", "DISPLACE")
    d.texture = tex
    d.strength = strength
    d.mid_level = 0.5
    d.texture_coords = "GLOBAL"
    return ob


def corrugated(bm, x0, x1, y0, y1, z_front, z_back, pitch=0.076, depth=0.018, mat=0, thickness=0.004):
    """A mabati sheet: corrugations running front to back (along Y), sloping
    from z_front at y0 to z_back at y1."""
    n = max(4, int(round((x1 - x0) / pitch * 4)))
    rings = []
    for y, z in ((y0, z_front), (y1, z_back)):
        top, under = [], []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            dz = depth * 0.5 * math.sin(2 * math.pi * (x - x0) / pitch)
            top.append(bm.verts.new((x, y, z + dz + thickness)))
            under.append(bm.verts.new((x, y, z + dz)))
        rings.append((top, under))
    (t0, u0), (t1, u1) = rings
    for i in range(n):
        f = bm.faces.new((t0[i], t0[i + 1], t1[i + 1], t1[i]))
        f.material_index = mat
        f = bm.faces.new((u0[i + 1], u0[i], u1[i], u1[i + 1]))
        f.material_index = mat
    for t, u in ((t0, u0), (t1, u1)):
        for i in range(n):
            bm.faces.new((t[i], u[i], u[i + 1], t[i + 1])).material_index = mat
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])


def beam(bm, p0, p1, w, h, mat=0, up=(0, 0, 1)):
    """A rectangular member from p0 to p1 (a leaning leg, a rafter): w across, h along up."""
    p0, p1 = Vector(p0), Vector(p1)
    d = (p1 - p0).normalized()
    u = d.cross(Vector(up))
    if u.length < 1e-6:
        u = d.cross(Vector((1, 0, 0)))
    u.normalize()
    v = u.cross(d).normalized()
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    rings = [[bm.verts.new(p + u * (a * w / 2) + v * (b * h / 2)) for a, b in corners] for p in (p0, p1)]
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((rings[0][i], rings[0][j], rings[1][j], rings[1][i])).material_index = mat
    bm.faces.new(list(reversed(rings[0]))).material_index = mat
    bm.faces.new(rings[1]).material_index = mat


def prism(bm, outline, z0, z1, mat=0):
    """A 2D outline [(x, y)] (counter-clockwise) extruded from z0 to z1."""
    lo = [bm.verts.new((x, y, z0)) for x, y in outline]
    hi = [bm.verts.new((x, y, z1)) for x, y in outline]
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((lo[i], lo[j], hi[j], hi[i])).material_index = mat
    bm.faces.new(list(reversed(lo))).material_index = mat
    bm.faces.new(hi).material_index = mat
