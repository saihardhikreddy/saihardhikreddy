"""Tiny isometric drawing kit. x runs right along the back wall, z runs left along the side wall, y is up."""
from math import cos, pi, sin, sqrt

C30 = cos(pi / 6)


class Iso:
    def __init__(self, ox, oy, scale, theme, stroke=1.6):
        self.ox, self.oy, self.k, self.t, self.w = ox, oy, scale, theme, stroke
        self.out: list[str] = []

    # --- projection -------------------------------------------------------
    def p(self, x, y, z):
        return self.ox + (x - z) * C30 * self.k, self.oy + (x + z) * 0.5 * self.k - y * self.k

    def _pts(self, pts):
        return " ".join(f"{a:.1f},{b:.1f}" for a, b in (self.p(*q) for q in pts))

    def plane(self, kind, x=0.0, y=0.0, z=0.0):
        """Matrix that maps flat unit coordinates onto the floor, the back wall or the side wall."""
        e, f = self.p(x, y, z)
        k, c = self.k, C30 * self.k
        m = {"floor": (c, k / 2, -c, k / 2), "back": (c, k / 2, 0, k), "side": (-c, k / 2, 0, k)}[kind]
        return "matrix(" + " ".join(f"{v:.3f}" for v in (*m, e, f)) + ")"

    # --- primitives -------------------------------------------------------
    def raw(self, s):
        self.out.append(s)

    def poly(self, pts, fill, stroke=None, w=None, extra=""):
        s = self.t["ink"] if stroke is None else stroke
        self.raw(f'<polygon points="{self._pts(pts)}" fill="{fill}" stroke="{s}" stroke-width="{self.w if w is None else w}" stroke-linejoin="round" {extra}/>')

    def line(self, pts, stroke=None, w=None, extra=""):
        self.raw(
            f'<polyline points="{self._pts(pts)}" fill="none" stroke="{stroke or self.t["ink"]}" '
            f'stroke-width="{self.w if w is None else w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
        )

    def box(self, x, y, z, dx, dy, dz, fill=None, w=None):
        """Box with its low corner at x, y, z. fill = (top, left, right)."""
        top, left, right = fill or self.t["solid"]
        X, Y, Z = x + dx, y + dy, z + dz
        self.poly([(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], left, w=w)
        self.poly([(X, y, z), (X, y, Z), (X, Y, Z), (X, Y, z)], right, w=w)
        self.poly([(x, Y, z), (X, Y, z), (X, Y, Z), (x, Y, Z)], top, w=w)

    def disc(self, x, y, z, r, fill="none", stroke=None, w=None, extra=""):
        cx, cy = self.p(x, y, z)
        k = r * self.k
        self.raw(
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{k * sqrt(1.5):.1f}" ry="{k * sqrt(0.5):.1f}" fill="{fill}" '
            f'stroke="{self.t["ink"] if stroke is None else stroke}" stroke-width="{self.w if w is None else w}" {extra}/>'
        )

    def cyl(self, x, y, z, r, h, fill=None, w=None):
        top, side, _ = fill or self.t["solid"]
        cx, cy = self.p(x, y, z)
        rx, ry, up = r * self.k * sqrt(1.5), r * self.k * sqrt(0.5), h * self.k
        self.raw(
            f'<path d="M{cx - rx:.1f} {cy - up:.1f}V{cy:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {cx + rx:.1f} {cy:.1f}V{cy - up:.1f}Z" '
            f'fill="{side}" stroke="{self.t["ink"]}" stroke-width="{self.w if w is None else w}" stroke-linejoin="round"/>'
        )
        self.disc(x, y + h, z, r, top, w=w)

    def ball(self, x, y, z, r, fill, stroke=None, w=None, extra=""):
        cx, cy = self.p(x, y, z)
        self.raw(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * self.k:.1f}" fill="{fill}" stroke="{self.t["ink"] if stroke is None else stroke}" '
            f'stroke-width="{self.w if w is None else w}" {extra}/>'
        )

    def limb(self, a, b, width, fill, w=None):
        """Rounded arm segment between two points."""
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        d = f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"
        sw = self.w if w is None else w
        self.raw(f'<path d="{d}" stroke="{self.t["ink"]}" stroke-width="{width * self.k + 2 * sw:.1f}" stroke-linecap="round"/>')
        self.raw(f'<path d="{d}" stroke="{fill}" stroke-width="{width * self.k:.1f}" stroke-linecap="round"/>')

    def svg(self):
        return "".join(self.out)


def circle_points(r, n, start=0.0):
    return [(r * cos(start + 2 * pi * i / n), r * sin(start + 2 * pi * i / n)) for i in range(n)]
