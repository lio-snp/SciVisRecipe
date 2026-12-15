"""Compose a posed sample set, its acquisition geometry and two requested views.

The cameras and every image use one model. This is a synthetic illustration of
an inverse problem. Forward rendering is deterministic and makes no prediction.
"""

from pathlib import Path
from math import isqrt
import argparse
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from PIL import Image

if __package__:
    from .mesh import build, render, basis
else:
    from mesh import build, render, basis

W, H = 349, 91
DEFAULT = dict(object_id="biplane", count=100, targets=[[31, 12], [-132, 28]])


def sample_poses(n):
    """Equal-area locations on the upper hemisphere in degrees."""
    return [
        (
            (i * 137.507764 + 180) % 360 - 180 - 41,
            float(np.degrees(np.arcsin((i + 0.5) / n))),
        )
        for i in range(n)
    ]


def coordinates(poses, targets):
    # Compare unit directions so wrapped angles and the pole are treated correctly.
    a = np.asarray(poses + targets, dtype=float)
    if (
        a.shape != (len(poses) + 2, 2)
        or not np.all(np.isfinite(a))
        or np.any((a[:, 1] < 0) | (a[:, 1] > 90))
    ):
        raise ValueError(
            "Supply two target azimuth/elevation pairs on the upper hemisphere."
        )
    xyz = np.array([basis(*angle)[2] for angle in a])
    distances = np.linalg.norm(xyz[:, None] - xyz[None, :], axis=2)
    if np.any(distances[np.triu_indices(len(a), 1)] < 1.0e-6):
        raise ValueError("All observation and target poses must be distinct.")
    return xyz


def sample_images(object_id, poses, targets):
    geometry = build(object_id)
    n = isqrt(len(poses))
    cell = 56
    mosaic = Image.new("RGB", (n * cell, n * cell), "white")
    for i, pose in enumerate(poses):
        im = render(geometry, *pose, 64)
        im.thumbnail((cell - 1, cell - 1), Image.Resampling.LANCZOS)
        mosaic.paste(
            im,
            (
                cell * (i % n) + (cell - im.width) // 2,
                cell * (i // n) + (cell - im.height) // 2,
            ),
            im,
        )
    return (
        mosaic,
        render(geometry, -41, 19, 440),
        [render(geometry, *pose, 690) for pose in targets],
    )


def draw(out, object_id, count, targets, draft=False, reviewed=False):
    if type(count) is not int or isqrt(count) ** 2 != count or not 9 <= count <= 144:
        raise ValueError("A square sample array of 3 to 12 views per side is required.")
    poses = sample_poses(count)
    coordinates(poses, targets)
    montage, center, requests = sample_images(object_id, poses, targets)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with mpl.rc_context(
        {
            "pdf.fonttype": 42,
            "font.family": "cmr10",
            "svg.fonttype": "path",
            "svg.hashsalt": "posed-sample",
            "axes.formatter.use_mathtext": True,
            "image.composite_image": False,
        }
    ):
        fig = plt.figure(figsize=(W / 72, H / 72))
        ax = fig.add_axes((0, 0, 1, 1), xlim=(0, W), ylim=(0, H))
        ax.axis("off")

        def place(img, x, y, w, h, alpha=1.0, z=3):
            a = min(w / img.width, h / img.height) / 2
            u, v = a * img.width, a * img.height
            ax.imshow(
                img,
                extent=(x - u, x + u, y - v, y + v),
                interpolation="lanczos",
                alpha=alpha,
                zorder=z,
            )

        for x, label in [
            (35, "Input Images"),
            (132, "Optimize NeRF" if draft or reviewed else "Shared scene"),
            (269, "Render new views" if draft or reviewed else "Requested views"),
        ]:
            ax.text(x, 84, label, ha="center", va="center", size=7.8, color="#201d1e")
        place(montage, 35, 40, 68, 68)
        for x in [74, 179]:
            ax.add_patch(
                Polygon(
                    [
                        (x, 39.3),
                        (x + 9, 39.3),
                        (x + 9, 37.1),
                        (x + 14, 40),
                        (x + 9, 42.9),
                        (x + 9, 40.7),
                        (x, 40.7),
                    ],
                    fc="#343434",
                    lw=0,
                )
            )
        camera = basis(-41, 19)
        for az, el in poses:
            u, v, d = basis(az, el)
            depth = (1 - (camera @ d)[2]) / 2
            color = 0.36 + 0.48 * depth if draft else 0.38 + 0.55 * depth**0.62
            origin = d * 40
            vertices = [
                origin - 3.7 * d + sx * u * 2.05 + sy * v * 1.64
                for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ]
            path = [
                vertices[0],
                vertices[1],
                vertices[2],
                vertices[3],
                vertices[0],
                origin,
                vertices[1],
                origin,
                vertices[2],
                origin,
                vertices[3],
            ]
            points = np.array(path) @ camera.T
            ax.plot(
                132 + points[:, 0],
                (26 if draft else 30) + points[:, 1],
                color=str(color),
                lw=0.25,
                zorder=4 if camera[2] @ d > 0 else 1,
            )
        place(center, 132, 28 if draft else 32, 48, 43, 0.93 if draft else 0.58)
        for x, im in zip([232, 310], requests):
            place(im, x, 39, 76, 73)
        for ext, meta in [
            ("pdf", {"CreationDate": None}),
            ("svg", {"Date": None}),
            ("png", {}),
        ]:
            fig.savefig(out / f"figure.{ext}", dpi=360, metadata=meta)
        plt.close(fig)
        svg = out / "figure.svg"
        svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--draft", action="store_true")
    stage.add_argument("--reviewed", action="store_true")
    args = parser.parse_args()
    draw(args.out, **DEFAULT, draft=args.draft, reviewed=args.reviewed)
