"""The nine project objects. Each draws itself on an Iso at x, y, z, with k as its size."""
from math import cos, pi, sin

from iso import Iso


def arm(g: Iso, x, y, z, k=1.0):
    """Strata Cobot: a UR-style arm dropping ore into bins."""
    t = g.t
    for i, c in enumerate((t["accent"], t["steel"], t["leaf"])):
        bx = x + (0.62 + 0.42 * i) * k
        g.box(bx, y, z + 0.55 * k, 0.34 * k, 0.16 * k, 0.4 * k)
        g.ball(bx + 0.17 * k, y + 0.2 * k, z + 0.75 * k, 0.085 * k, c, w=1.1)
    g.cyl(x, y, z, 0.26 * k, 0.14 * k)
    a, b, c, d = (x, y + 0.2 * k, z), (x - 0.12 * k, y + 1.0 * k, z), (x + 0.72 * k, y + 1.28 * k, z + 0.1 * k), (x + 0.92 * k, y + 0.74 * k, z + 0.24 * k)
    g.limb(a, b, 0.19 * k, t["solid"][0])
    g.limb(b, c, 0.15 * k, t["solid"][0])
    g.limb(c, d, 0.11 * k, t["solid"][0])
    for q, r in ((a, 0.15), (b, 0.14), (c, 0.11)):
        g.ball(*q, r * k, t["accent"])
    g.ball(d[0], d[1] - 0.1 * k, d[2], 0.1 * k, t["steel"], w=1.2)


def radio(g: Iso, x, y, z, k=1.0):
    """SentinelSpread: a software-defined radio whose signal sits under the noise."""
    t = g.t
    g.line([(x + 0.12 * k, y + 0.62 * k, z + 0.2 * k), (x + 0.02 * k, y + 1.65 * k, z - 0.02 * k)], w=g.w * 1.3)
    g.ball(x + 0.02 * k, y + 1.65 * k, z - 0.02 * k, 0.05 * k, t["accent"], w=1)
    g.box(x, y, z, 0.55 * k, 0.72 * k, 1.35 * k)
    # Front panel, on the face that looks into the room.
    fx = x + 0.55 * k
    g.poly([(fx, y + 0.24 * k, z + 0.1 * k), (fx, y + 0.24 * k, z + 0.92 * k), (fx, y + 0.62 * k, z + 0.92 * k), (fx, y + 0.62 * k, z + 0.1 * k)], t["screen"], w=1.1)
    noise = [0.05, 0.12, 0.04, 0.1, 0.06, 0.14, 0.05, 0.11, 0.07, 0.13, 0.05, 0.1, 0.04]
    g.line([(fx, y + (0.3 + n) * k, z + (0.86 - i * 0.058) * k) for i, n in enumerate(noise)], t["glow"], 1.3, 'class="noise"')
    g.ball(fx, y + 0.42 * k, z + 1.13 * k, 0.12 * k, t["accent"], w=1.1)
    for i in range(3):
        g.ball(fx, y + 0.12 * k, z + (0.2 + i * 0.2) * k, 0.035 * k, t["ink"], stroke="none")


def turret(g: Iso, x, y, z, k=1.0, rug=True):
    """Sky_Forge: an ultrasonic radar turret. The rug is its radar screen."""
    t = g.t
    if rug:
        r = 1.72 * k
        g.disc(x, y, z, r, t["rug"])
        for f in (0.36, 0.68):
            g.disc(x, y, z, r * f, stroke=t["rugline"], w=1)
        g.line([(x - r, y, z), (x + r, y, z)], t["rugline"], 1)
        g.line([(x, y, z - r), (x, y, z + r)], t["rugline"], 1)
        a = 0.62
        wedge = " ".join(f"{r * cos(-a * i / 8):.3f},{r * sin(-a * i / 8):.3f}" for i in range(9))
        g.raw(
            f'<g transform="{g.plane("floor", x, y, z)}"><g class="sweep"><polygon points="0,0 {wedge}" fill="{t["accent"]}" opacity=".34"/>'
            f'<line x2="{r:.3f}" stroke="{t["accent"]}" stroke-width="2" vector-effect="non-scaling-stroke"/></g></g>'
        )
        g.ball(x + 0.95 * k, y + 0.02, z - 0.72 * k, 0.07 * k, t["accent"], stroke="none", extra='class="blip"')
    g.cyl(x, y, z, 0.34 * k, 0.16 * k)
    g.cyl(x, y + 0.16 * k, z, 0.16 * k, 0.34 * k)
    g.box(x - 0.26 * k, y + 0.5 * k, z - 0.2 * k, 0.52 * k, 0.32 * k, 0.4 * k)
    for dz in (-0.1, 0.1):
        cx, cy = g.p(x + 0.26 * k, y + 0.66 * k, z + dz * k)
        g.raw(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.065 * k * g.k:.1f}" ry="{0.09 * k * g.k:.1f}" fill="{t["accent"]}" stroke="{t["ink"]}" stroke-width="1.1"/>')
    g.limb((x, y + 0.9 * k, z), (x + 0.62 * k, y + 1.02 * k, z), 0.07 * k, t["steel"], w=1.1)


def mirror(g: Iso, x, y, z, k=1.0):
    """Deferral Twin: a mirror whose reflection may say it doesn't know. Stands against the back wall."""
    t = g.t
    w, h = 1.25 * k, 3.0 * k
    g.box(x, y, z, w, h, 0.12 * k)
    m = 0.1 * k
    f = z + 0.12 * k
    g.poly([(x + m, y + m, f), (x + w - m, y + m, f), (x + w - m, y + h - m, f), (x + m, y + h - m, f)], t["glass"], w=1.1)
    cx, cy = x + w / 2, y + h * 0.6
    g.raw(
        f'<g transform="{g.plane("back", cx, cy, f)}" fill="none" stroke="{t["glow"]}" stroke-width="1.5" stroke-linecap="round">'
        + "".join(
            f'<path vector-effect="non-scaling-stroke" d="{d}" {e}/>'
            for d, e in (
                (f"M0 {-0.52 * k:.3f}a{0.26 * k:.3f} {0.32 * k:.3f} 0 1 0 .001 0", 'stroke-dasharray="3 3"'),
                (f"M{-0.42 * k:.3f} {0.86 * k:.3f}V{0.62 * k:.3f}C{-0.42 * k:.3f} {0.28 * k:.3f} {0.42 * k:.3f} {0.28 * k:.3f} {0.42 * k:.3f} {0.62 * k:.3f}V{0.86 * k:.3f}", 'stroke-dasharray="3 3"'),
            )
        )
        + "</g>"
    )
    g.line([(x + 0.24 * k, y + 0.5 * k, f), (x + 0.62 * k, y + 1.05 * k, f)], t["shine"], 1.4)
    g.line([(x + 0.24 * k, y + 0.28 * k, f), (x + 0.86 * k, y + 1.15 * k, f)], t["shine"], 1.4)


def mesh(g: Iso, x, y, z, k=1.0):
    """Predictive Edge: phones passing a message across a board on the side wall."""
    t = g.t
    w, h = 2.3 * k, 1.7 * k
    g.poly([(x, y, z), (x, y, z + w), (x, y + h, z + w), (x, y + h, z)], t["cork"])
    nodes = [(0.3, 0.42), (0.78, 1.18), (1.16, 0.56), (1.62, 1.26), (1.98, 0.5)]
    at = [(x + 0.01, y + b * k, z + (2.3 - a) * k) for a, b in nodes]
    for a, b in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (2, 3)):
        g.line([at[a], at[b]], t["ink"], 1, 'stroke-dasharray="2 3" opacity=".6"')
    route = [at[i] for i in (0, 2, 3, 4)]
    g.line(route, t["accent"], 2)
    pts = [g.p(*q) for q in route]
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    for i, (px, py, pz) in enumerate(at):
        s = 0.11 * k
        q = [(px, py - 1.7 * s, pz - s), (px, py - 1.7 * s, pz + s), (px, py + 1.7 * s, pz + s), (px, py + 1.7 * s, pz - s)]
        g.poly(q, t["accent"] if i in (0, 4) else t["solid"][0], w=1.2)
    g.raw(f'<circle r="{0.07 * k * g.k:.1f}" fill="{t["glow"]}" stroke="{t["ink"]}" stroke-width="1" class="packet" style="offset-path:path(\'{d}\')"/>')


def beam(g: Iso, x, y, z, k=1.0, length=3.2):
    """FD-PINN: a shelf that bends under a moving load, read by one sensor."""
    t = g.t
    L, depth, sag = length * k, 0.42 * k, 0.17 * k
    n = 16
    curve = [(x + L * i / n, y - sag * sin(pi * i / n)) for i in range(n + 1)]
    for bx in (x + 0.02 * k, x + L - 0.1 * k):
        g.box(bx, y - 0.34 * k, z, 0.08 * k, 0.34 * k, depth * 0.85, w=1.1)
    th = 0.09 * k
    g.poly([(a, b + th, z) for a, b in curve] + [(a, b + th, z + depth) for a, b in reversed(curve)], t["wood"][0])
    g.poly([(a, b, z + depth) for a, b in curve] + [(a, b + th, z + depth) for a, b in reversed(curve)], t["wood"][1])
    g.poly([(x + L, y, z), (x + L, y, z + depth), (x + L, y + th, z + depth), (x + L, y + th, z)], t["wood"][2])
    i = 10
    r = 0.25 * k
    g.ball(curve[i][0], curve[i][1] + th + r, z + depth / 2, r, t["accent"])
    bx, by = g.p(curve[i][0], curve[i][1] + th + r, z + depth / 2)
    g.raw(f'<path d="M{bx - r * g.k * 0.45:.1f} {by - r * g.k * 0.4:.1f}a{r * g.k * 0.6:.1f} {r * g.k * 0.6:.1f} 0 0 1 {r * g.k * 0.42:.1f} {-r * g.k * 0.22:.1f}" fill="none" stroke="{t["shine2"]}" stroke-width="1.6" stroke-linecap="round"/>')
    mid = curve[n // 2]
    g.line([(mid[0], mid[1], z + depth), (mid[0], mid[1] - 0.3 * k, z + depth)], t["accent"], 1.4)
    g.ball(mid[0], mid[1] - 0.34 * k, z + depth, 0.05 * k, t["accent"], stroke="none")


def parcel(g: Iso, x, y, z, k=1.0):
    """UniGenome: a sealed parcel with its signed code, mid-scan."""
    t = g.t
    d, h, w = 0.8 * k, 0.74 * k, 1.0 * k
    g.box(x, y, z, d, h, w, t["wood"])
    # Tape over the top and down the front.
    m, half = z + w / 2, 0.09 * k
    g.poly([(x, y + h, m - half), (x + d, y + h, m - half), (x + d, y + h, m + half), (x, y + h, m + half)], t["solid"][0], w=1.1)
    fx = x + d
    g.poly([(fx, y + h, m - half), (fx, y + h - 0.16 * k, m - half), (fx, y + h - 0.16 * k, m + half), (fx, y + h, m + half)], t["solid"][1], w=1.1)
    s, bottom, right = 0.44 * k, y + 0.08 * k, z + 0.08 * k
    face = lambda a0, a1, b0, b1: [(fx, bottom + b0 * s, right + a0 * s), (fx, bottom + b0 * s, right + a1 * s), (fx, bottom + b1 * s, right + a1 * s), (fx, bottom + b1 * s, right + a0 * s)]
    g.poly(face(0, 1, 0, 1), "#f4f1ea", w=1.1)
    dark = "#191b20"
    for i, row in enumerate(("1110111", "1010101", "1110111", "0101100", "1110110", "1010011", "1110101")):
        for j, on in enumerate(row):
            if on == "1":
                c = 0.88 / 7
                g.poly(face(0.94 - (j + 1) * c, 0.94 - j * c, 0.94 - (i + 1) * c, 0.94 - i * c), dark, w=0, stroke="none")
    g.line([(fx, bottom + s * 0.5, right - 0.05 * k), (fx, bottom + s * 0.5, right + s + 0.05 * k)], t["accent"], 2.2, 'class="beat"')


def lattice(g: Iso, x, y, z, k=1.0):
    """Copper MD: one face-centred cubic cell, pulled along its tall axis."""
    t = g.t
    s, h = 0.62 * k, 0.86 * k
    g.box(x - 0.08 * k, y, z - 0.08 * k, s + 0.16 * k, 0.1 * k, s + 0.16 * k)
    y += 0.2 * k
    corners = [(i, j, m) for i in (0, 1) for j in (0, 1) for m in (0, 1)]
    faces = [(0.5, 0.5, 0), (0.5, 0.5, 1), (0, 0.5, 0.5), (1, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 1, 0.5)]
    at = lambda q: (x + q[0] * s, y + q[1] * h, z + q[2] * s)
    for a in corners:
        for b in corners:
            if a < b and sum(abs(i - j) for i, j in zip(a, b)) == 1:
                g.line([at(a), at(b)], t["ink"], 1.1)
    for q in sorted(corners + faces, key=lambda q: q[0] + q[1] + q[2]):
        g.ball(*at(q), 0.1 * k, t["accent"] if q in corners else t["copper"], w=1.1)


def laptop(g: Iso, x, y, z, k=1.0):
    """GhostText: a laptop finishing the sentence in grey."""
    t = g.t
    w, d, h = 1.35 * k, 0.86 * k, 0.86 * k
    g.box(x, y, z, w, 0.06 * k, d)
    g.poly([(x + 0.12 * k, y + 0.061 * k, z + 0.16 * k), (x + w - 0.12 * k, y + 0.061 * k, z + 0.16 * k), (x + w - 0.12 * k, y + 0.061 * k, z + 0.52 * k), (x + 0.12 * k, y + 0.061 * k, z + 0.52 * k)], t["screen"], w=1)
    top, back = y + 0.06 * k + h, z - 0.16 * k
    g.poly([(x, y + 0.06 * k, z), (x + w, y + 0.06 * k, z), (x + w, top, back), (x, top, back)], t["solid"][1])
    m = 0.07 * k
    lerp = lambda u, v: (x + m + u * (w - 2 * m), y + 0.06 * k + m + v * (h - 2 * m), z - 0.16 * k * (m + v * (h - 2 * m)) / h + 0.005)
    g.poly([lerp(0, 0), lerp(1, 0), lerp(1, 1), lerp(0, 1)], t["screen"], w=1)
    for v, u, col in ((0.78, 0.62, t["glow"]), (0.56, 0.8, t["glow"]), (0.34, 0.36, t["glow"])):
        g.line([lerp(0.09, v), lerp(u, v)], col, 0.075 * k * g.k * 0.8)
    g.line([lerp(0.5, 0.34), lerp(0.88, 0.34)], t["ghost"], 0.075 * k * g.k * 0.8, 'class="ghost"')
    g.line([lerp(0.43, 0.27), lerp(0.43, 0.42)], t["accent"], 1.8, 'class="caret"')


OBJECTS = {
    "arm": arm,
    "radio": radio,
    "turret": turret,
    "mirror": mirror,
    "mesh": mesh,
    "beam": beam,
    "parcel": parcel,
    "lattice": lattice,
    "laptop": laptop,
}
