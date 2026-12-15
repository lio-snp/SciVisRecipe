"""Synthetic geometry and z-buffer adapted from the locked independent airframe design.

All dimensions are in arbitrary model units. Objects are matte with a small
specular highlight. No learned representation or paper asset is used.
"""

from math import sin, cos, radians, pi
from matplotlib.colors import to_rgb
import numpy as np
from PIL import Image


def build(object_id):
    meshes: list[tuple] = []

    # --- Original toy mesh (x points towards propeller, y follows wings, z up).

    scarlet = "#d92a20"
    sun = "#ffd36a"
    cream = "#fff2c9"
    ink = "#213142"
    rubber = "#242733"
    metal = "#8d9a9c"

    def shell(P, col):
        # P indexed by moving cross-section, then periodic vertex around its rim
        v = np.asarray(P, float)
        u = np.roll(v, -1, axis=1) - np.roll(v, 1, axis=1)
        w = np.gradient(v, axis=0)
        normal = np.cross(u, w)
        normal /= np.maximum(1.0e-8, np.linalg.norm(normal, axis=-1, keepdims=True))
        idx = np.arange(v.shape[0] * v.shape[1]).reshape(v.shape[:2])
        a, b = idx[:-1], idx[1:]
        c, d = np.roll(b, -1, 1), np.roll(a, -1, 1)
        tris = np.vstack(
            [
                np.column_stack([t.ravel() for t in tri])
                for tri in [(a, b, c), (c, d, a)]
            ]
        )
        meshes.append(
            (v.reshape(-1, 3), normal.reshape(-1, 3), tris, np.array(to_rgb(col)))
        )

    def lathe(p, q, profile, col, segments=20, aspect=1):
        p, q = np.array(p), np.array(q)
        k = (q - p) / np.linalg.norm(q - p)
        i = np.cross(k, [0, 0, 1] if abs(k[2]) < 0.98 else [1, 0, 0])
        i /= np.linalg.norm(i)
        j = np.cross(k, i)
        ang = 2 * pi * np.arange(segments) / segments
        R = np.outer(np.cos(ang), i) + np.outer(np.sin(ang), j) * aspect
        shell([p + (q - p) * x + r * R for x, r in profile], col)

    def rod(p, q, r, col, segments=10):
        lathe(
            p,
            q,
            [(0, 0.001), (0, r * 0.93), (0.1, r), (0.9, r), (1, r * 0.93), (1, 0.001)],
            col,
            segments,
        )

    def oval(p, r, col, n=16):
        t = np.linspace(-pi * 0.499, pi * 0.499, 11)[:, None]
        a = 2 * pi * np.arange(n) / n
        v = np.stack(
            [
                np.broadcast_to(np.sin(t), (len(t), n)),
                np.cos(t) * np.cos(a),
                np.cos(t) * np.sin(a),
            ],
            -1,
        )
        shell(p + r * v, col)

    def airplane():
        lathe(
            (-1.88, 0, 0.06),
            (1.4, 0, 0.06),
            [
                (0, 0.01),
                (0.04, 0.095),
                (0.24, 0.18),
                (0.5, 0.334),
                (0.73, 0.399),
                (0.91, 0.39),
                (1, 0.31),
            ],
            scarlet,
            28,
            1.04,
        )
        lathe(
            (1.16, 0, 0.06),
            (1.49, 0, 0.06),
            [(0, 0.39), (0.5, 0.367), (0.89, 0.31), (1, 0.25), (1, 0.001)],
            cream,
            24,
        )
        lathe(
            (1.44, 0, 0.06),
            (1.57, 0, 0.06),
            [(0, 0.293), (0.7, 0.278), (1, 0.19), (1, 0.001)],
            ink,
            22,
        )
        oval((-0.22, 0, 0.34), (0.435, 0.254, 0.185), cream)
        oval((-0.22, 0, 0.38), (0.376, 0.222, 0.195), "#274054")
        oval((-0.14, -0.10, 0.534), (0.126, 0.049, 0.032), "#8ec8d9")
        oval((-1.53, 0, 0.16), (0.402, 0.86, 0.055), sun, 24)
        oval((-1.52, 0, 0.304), (0.313, 0.053, 0.45), scarlet)
        oval((-1.57, 0, 0.51), (0.182, 0.058, 0.060), cream)
        for z, x, L in [(-0.144, 0.254, 1.99), (0.775, 0.390, 2.19)]:
            a = 2 * pi * np.arange(18) / 18

            # Cross-sections have a cambered top surface.
            def section(y, scale):
                return np.column_stack(
                    [
                        x + 0.496 * scale * np.cos(a) - 0.09 * abs(y),
                        np.full_like(a, y * L),
                        z
                        + 0.064 * scale * np.sin(a)
                        + 0.016 * np.sin(a) ** 2
                        + 0.045 * y * y,
                    ]
                )

            shell(
                [
                    section(y, s)
                    for y, s in [
                        (-0.915, 0.91),
                        (-0.7, 0.974),
                        (0, 1),
                        (0.7, 0.974),
                        (0.915, 0.91),
                    ]
                ],
                sun,
            )
            for k in [-1, 1]:
                shell(
                    [
                        section(y * k, s)
                        for y, s in [
                            (0.915, 0.91),
                            (0.965, 0.75),
                            (0.991, 0.5),
                            (1, 0.01),
                        ]
                    ],
                    scarlet,
                )
        # One red roundel on the port upper wing makes orientation identifiable.
        oval((0.33, 1.38, 0.868), (0.216, 0.218, 0.018), scarlet)
        oval((0.33, 1.38, 0.883), (0.108, 0.109, 0.012), cream)
        for k in [-1, 1]:
            for x in [-0.08, 0.57]:
                rod((x, 1.48 * k, -0.126), (x + 0.08, 1.6 * k, 0.79), 0.031, ink)
                rod((x, 0.212 * k, 0.26), (x + 0.05, 0.55 * k, 0.758), 0.03, ink)
            for x in [0.01, 0.83]:
                rod((x, k * 0.168, -0.218), (0.605, k * 0.493, -0.615), 0.04, ink)
            lathe(
                (0.605, k * 0.411, -0.615),
                (0.605, k * 0.598, -0.615),
                [
                    (0, 0.02),
                    (0, 0.159),
                    (0.2, 0.204),
                    (0.5, 0.221),
                    (0.8, 0.204),
                    (1, 0.159),
                    (1, 0.02),
                ],
                rubber,
            )
            rod((0.605, k * 0.598, -0.615), (0.605, k * 0.61, -0.615), 0.106, metal, 16)
            rod(
                (0.605, k * 0.609, -0.615),
                (0.605, k * 0.63, -0.615),
                0.051,
                scarlet,
                14,
            )
            ang = 0.52
            lathe(
                (1.613, 0, 0.06),
                (1.613, k * sin(ang) * 0.838, 0.06 + k * cos(ang) * 0.838),
                [(0, 0.038), (0.5, 0.091), (0.8, 0.096), (0.962, 0.063), (1, 0.001)],
                "#503022",
                10,
                0.45,
            )
        rod((0.605, -0.49, -0.615), (0.605, 0.49, -0.615), 0.041, ink)
        oval((1.65, 0, 0.06), (0.173, 0.141, 0.141), scarlet)

    def telescope():
        brass, dark, oak = "#d19c43", "#1f3645", "#a6512a"
        for a in (0, 2 * pi / 3, 4 * pi / 3):
            leg = np.array([cos(a), sin(a), 0])
            high = np.array([0, 0, -0.05]) + 0.16 * leg
            foot = np.array([0, 0, -1.6]) + 1.01 * leg
            rod(high, foot, 0.081, oak)
            rod(0.80 * foot + 0.20 * high, 0.89 * foot + 0.11 * high, 0.089, brass)
            rod(0.96 * foot + 0.04 * high, foot, 0.090, dark)
            rod(0.59 * foot + 0.41 * high, np.array([0, 0, -0.79]), 0.026, brass)
        rod((0, 0, -0.24), (0, 0, 0.01), 0.24, dark, 24)
        rod((0, 0, -0.2), (0, 0, -0.12), 0.255, brass, 24)
        rod((0, 0, 0), (0, 0, 0.53), 0.12, brass, 22)
        rod((0, -0.34, 0.51), (0, 0.34, 0.51), 0.184, dark, 20)
        for s in [-1, 1]:
            rod((0, s * 0.335, 0.51), (0, s * 0.408, 0.51), 0.125, brass, 16)
        axis = np.array([cos(0.5), 0, sin(0.5)])
        center = np.array([0, 0, 0.56])

        def tube(a, b, r, col):
            rod(center + axis * a, center + axis * b, r, col, 36)

        tube(-1.06, 1.16, 0.25, brass)
        tube(-1.28, -1, 0.17, dark)
        tube(-1.56, -1.24, 0.104, brass)
        tube(-1.62, -1.52, 0.13, dark)
        for x in [-1.03, -0.21, 0.10, 0.88]:
            tube(x, x + 0.065, 0.27, dark)
        tube(0.99, 1.42, 0.302, dark)
        tube(1.39, 1.44, 0.313, brass)
        tube(1.44, 1.45, 0.275, "#164766")
        oval(center + axis * 1.46 + [0, -0.1, 0.076], (0.036, 0.064, 0.044), "#a4dde2")
        rod((-0.74, 0, 0.46), (-0.74, 0, 0.65), 0.046, dark)
        rod((-1.06, 0, 0.49), (-0.34, 0, 0.884), 0.07, dark, 16)

    {"biplane": airplane, "telescope": telescope}[object_id]()
    return tuple(meshes)


# --- Orthographic triangle rasterizer, with a depth buffer and smooth shading.
def basis(az, el):
    a, e = radians(az), radians(el)
    return np.array(
        [
            [-sin(a), cos(a), 0],
            [-cos(a) * sin(e), -sin(a) * sin(e), cos(e)],
            [cos(a) * cos(e), sin(a) * cos(e), sin(e)],
        ]
    )


def render(geometry, az, el, res):
    view = basis(az, el)
    pts = np.vstack([m[0] for m in geometry]) @ view.T
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    scale = res / max(hi - lo)
    W, H = np.ceil((hi - lo)[:2] * scale).astype(int) + 4
    buf = np.full((H, W), -99.0)
    rgba = np.zeros((H, W, 4), np.uint8)
    lamp = np.array([0.52, -0.28, 0.808])
    for v, n, tri, color in geometry:
        p = v @ view.T
        p[:, :2] = (p[:, :2] - lo[:2]) * scale + 1
        normals = n * np.where((n @ view[2])[:, None] < 0, -1, 1)
        light = normals @ lamp
        rgb = (
            0.69 + 0.31 * np.maximum(0, light[:, None]) + 0.11 * normals[:, 2:3]
        ) * color
        gloss = (
            np.maximum(normals @ ((lamp + view[2]) / np.linalg.norm(lamp + view[2])), 0)
            ** 20
        )
        rgb = np.clip(rgb + 0.19 * gloss[:, None], 0, 1) * 255
        for i, j, k in tri:
            x, y, z = p[i]
            u, v1, w = p[j] - p[i]
            s, t, h = p[k] - p[i]
            det = u * t - s * v1
            if abs(det) < 1e-6:
                continue
            left = int(min(x, x + u, x + s))
            right = int(max(x, x + u, x + s)) + 1
            bottom = int(min(y, y + v1, y + t))
            top = int(max(y, y + v1, y + t)) + 1
            dx = np.arange(left, right) - x
            dy = (np.arange(bottom, top) - y)[:, None]
            b = (dx * t - dy * s) / det
            c = (dy * u - dx * v1) / det
            depth = z + b * w + c * h
            rbuf = buf[bottom:top, left:right]
            mask = (b >= -1e-6) & (c >= -1e-6) & (b + c <= 1.000001) & (depth > rbuf)
            if not mask.any():
                continue
            rbuf[mask] = depth[mask]
            piece = rgba[bottom:top, left:right]
            piece[mask, :3] = (
                rgb[i]
                + b[mask, None] * (rgb[j] - rgb[i])
                + c[mask, None] * (rgb[k] - rgb[i])
            )
            piece[mask, 3] = 255
    return Image.fromarray(rgba[::-1])
