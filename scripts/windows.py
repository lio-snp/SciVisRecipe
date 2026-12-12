"""Place an unwarped array window and map its source pixels to page points."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Window:
    # Left/top refer to the first included pixel. Page coordinates start at its outer edge.
    left: int
    top: int
    width: int
    height: int
    x: float
    y: float
    pitch: float

    def center(self, u, v):
        return self.x + (u-self.left+.5)*self.pitch, self.y + (v-self.top+.5)*self.pitch

    def show(self, p, image, *, clip=None, **kwargs):
        u, v, w, h = self.left, self.top, self.width, self.height
        if (min(u, v) < 0 or min(w, h, self.pitch) <= 0
                or u+w > image.shape[1] or v+h > image.shape[0]):
            raise ValueError("Window exceeds source or has nonpositive dimensions")
        extent = (self.x, self.x + w*self.pitch, self.y + h*self.pitch, self.y)
        art = p.ax.imshow(image[v:v+h, u:u+w], extent=extent, origin="upper",
                          interpolation="nearest", **kwargs)
        if clip is not None:
            art.set_clip_path(clip)
        p.used.setdefault("windows", []).append(dict(source_xywh=[u, v, w, h],
                                                       extent_pt=extent, clipped=clip is not None))
        return art

def stabilize_clips(svg):
    """Give Matplotlib clip paths local IDs in definition order.

    Nonrectangular clipping can include a process-specific object address in
    the SVG ID. Keep path geometry and every embedded image byte unchanged.
    """
    text = svg.read_text(encoding="utf-8")
    for i, name in enumerate(re.findall(r'<clipPath id="(p[0-9a-f]+)">', text)):
        stable = f"window-clip-{i}"
        text = text.replace(f'<clipPath id="{name}">', f'<clipPath id="{stable}">')
        text = text.replace(f'url(#{name})', f'url(#{stable})')
    svg.write_text(text, encoding="utf-8")
