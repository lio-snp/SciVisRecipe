"""Project a rectangular scalar field and its registered probes onto a Page."""
from dataclasses import dataclass

import numpy as np
from matplotlib.tri import Triangulation


@dataclass(frozen=True)
class Relief:
    """Orthographic camera. The image origin is at the upper left, in points."""

    origin: tuple[float, float]
    pitch: float
    height_pt: float
    azimuth: float
    elevation: float

    def __call__(self, x, y, z=0):
        """Project x right and y down before camera rotation. Height rises on paper."""
        angle, tilt = np.deg2rad([self.azimuth, self.elevation])
        c, s = np.cos(angle), np.sin(angle)
        return (self.origin[0] + self.pitch * (x*s - y*c),
                self.origin[1] + self.pitch * np.sin(tilt) * (x*c + y*s) - self.height_pt*z)

    def surface(self, page, x, y, z, *, ramp, limits, stride, levels):
        """Interpolate colors only inside the projected triangles. Keep lines editable."""
        z = np.asarray(z)
        xx, yy = np.meshgrid(x, y)
        if xx.shape != z.shape or min(z.shape) < 2 or not np.isfinite(z).all():
            raise ValueError("Supply one finite height per grid intersection")
        if (not np.all(np.diff(x) > 0) or not np.all(np.diff(y) > 0)
                or self.pitch <= 0 or self.height_pt <= 0 or not 0 < self.elevation < 90):
            raise ValueError("Use increasing axes, positive scales and an elevated view")
        if stride < 1 or not limits[0] <= z.min() <= z.max() <= limits[1] or limits[0] == limits[1]:
            raise ValueError("Use a positive mesh stride and a scale spanning the heights")
        u, v = self(xx, yy, z)
        # Split every cell on the same diagonal. A reversed face would require
        # hidden-surface removal and could hide a probe on the far slope.
        a = np.arange(z.size).reshape(z.shape)[:-1, :-1].ravel()
        b, d = a + 1, a + z.shape[1]
        triangles = np.vstack([np.column_stack((a, b, d)), np.column_stack((b, d+1, d))])
        du, dv = [np.diff(coord.ravel()[triangles], axis=1) for coord in (u, v)]
        area = du[:, 0]*dv[:, 1] - dv[:, 0]*du[:, 1]
        if not np.isfinite(area).all() or np.any(area <= 0):
            raise ValueError("Surface folds in this view. Raise the camera or reduce height.")
        mesh = Triangulation(u.ravel(), v.ravel(), triangles)
        page.ax.tripcolor(mesh, z.ravel(), cmap=ramp, vmin=limits[0], vmax=limits[1],
                          shading="gouraud", rasterized=True, zorder=1)
        grid = page.spec["strokes"]["grid"]["width_pt"]
        for axis in (0, 1):
            page.ax.plot(np.moveaxis(u, axis, 1)[:, ::stride],
                         np.moveaxis(v, axis, 1)[:, ::stride],
                         color=page.colors["ink"], lw=grid, alpha=.27, zorder=2)
        page.ax.tricontour(mesh, z.ravel(), levels=levels, colors=page.colors["white"],
                           linewidths=grid, alpha=.8, zorder=2)
        page.spec["relief"] = dict(camera=vars(self), points=z.size, triangles=len(triangles),
                                  min_twice_area_pt2=float(area.min()), levels=levels,
                                  limits=limits, colors=ramp.name, stride=stride)
