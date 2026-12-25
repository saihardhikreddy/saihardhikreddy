#!/usr/bin/env python3
"""Draws every SVG in art/, light and dark.

    pip install uharfbuzz
    python3 build/make.py                  # art/*.svg for this README
    python3 build/make.py --covers DIR     # the drawings alone, for the portfolio site

Edit PROJECTS (or the lists below it) and run again.
"""
import sys
from html import escape
from pathlib import Path

import objects
from iso import Iso
from lettering import text, width

OUT = Path(__file__).parent.parent / "art"
SITE = "saihardhikreddy.vercel.app"
NAME = "Sai Hardhik Reddy"

LIGHT = dict(
    paper="#f5f1e9", panel="#eae3d5", line="#d8cfbd", ink="#191b20", soft="#5b5f68", accent="#9a4c24", tile="#191b20", mark="#f5f1e9",
    solid=("#fbf8f1", "#e6dfd0", "#d3c9b6"), wood=("#dcb98d", "#c39a69", "#a97f50"), wall=("#efe9dd", "#e5ddcd"), floor="#dccfb7", plank="#c9b999",
    screen="#1c1e24", glow="#f0a070", ghost="#6d7079", glass="#dfe3e0", shine="#ffffff", shine2="#f6d6bf", steel="#8f949c", leaf="#7c8c65",
    copper="#dc9468", cork="#dfc39b", rug="#26282f", rugline="#6a6d76", sky="#f3dcc0", sun="#e09a5f", tag="#f5f1e9",
)
DARK = dict(
    paper="#17181c", panel="#1f2026", line="#2f3038", ink="#efe9dd", soft="#a2a3ac", accent="#e08e5c", tile="#efe9dd", mark="#17181c",
    solid=("#3a3c45", "#2b2d34", "#212228"), wood=("#8a6744", "#6c4e32", "#533b25"), wall=("#1d1e24", "#191a1f"), floor="#25262c", plank="#34353d",
    screen="#0c0d10", glow="#f0a070", ghost="#6d7079", glass="#222a33", shine="#56616d", shine2="#ffe3d0", steel="#8f949c", leaf="#8fa274",
    copper="#b5693f", cork="#5b442d", rug="#0f1013", rugline="#4b4d56", sky="#1b2438", sun="#efe9dd", tag="#17181c",
)

# number, object, drawing, title, subtitle, stat, stat label, stack, status
PROJECTS = [
    ("The robot arm", "arm", "Strata Cobot", "Autonomous ore sorting in ROS 2", "16/16", "ores sorted in simulation", "ROS 2 · Python · OpenCV", "Robotics"),
    ("The radio", "radio", "SentinelSpread", "A radio link that hides itself", "−15 dB", "decoded under the noise, simulated", "GNU Radio · PyTorch · DSP", "Radio"),
    ("The radar", "turret", "Sky_Forge", "Mini air defence system", "Winner", "Anokha Tech Fair", "Arduino · C++ · Processing", "Hardware"),
    ("The mirror", "mirror", "Deferral Twin", "A digital twin that admits doubt", "9,564", "questions evaluated", "RAG · FAISS · MLX", "Mac app"),
    ("The crystal", "lattice", "LAMMPS AI", "One sentence in, molecules out", "390+", "tests, and proofs in Lean 4", "Python · LAMMPS · WebGL2", "Released"),
    ("The phones", "mesh", "Predictive Edge", "Learning routes for offline mesh", "4.8×", "less energy than flooding, simulated", "Python · Kotlin · BLE", "Android"),
    ("The bending shelf", "beam", "FD-PINN Beam", "Finding stiffness from vibration", "41", "sensor readings, one unknown", "DeepXDE · TensorFlow", "Research"),
    ("The parcel", "parcel", "UniGenome", "Signed identities that expose fakes", "900 km/h", "any faster and it is a copy", "TypeScript · Hono · PostgreSQL", "Full-stack"),
    ("The laptop", "laptop", "GhostText", "Offline autocomplete for Windows", "0.2 s", "a suggestion, on a laptop GPU", "llama.cpp · Python · Win32", "Released"),
    ("The room", "room", "This portfolio", "The room itself, in the browser", "9", "objects to click", "Three.js · React · TypeScript", "Live"),
]

HEADS = {
    "about": ("01", "About", "Who built", "the room"),
    "work": ("02", "Selected work", "Nine objects,", "nine projects"),
    "toolkit": ("03", "Toolkit", "What I", "reach for"),
    "beyond": ("04", "Off the bench", "Wins, teams &", "volunteering"),
}

TOOLKIT = [
    ("Languages", ["Python", "C / C++", "TypeScript", "JavaScript", "Java", "Kotlin", "SQL", "MATLAB"]),
    ("Machine learning", ["PyTorch", "TensorFlow", "scikit-learn", "DeepXDE", "OpenCV", "YOLO", "FAISS", "RAG"]),
    ("Robots & radio", ["ROS 2", "Gazebo", "Arduino", "GNU Radio", "ADALM-Pluto", "BLE"]),
    ("Science & tools", ["LAMMPS", "OVITO", "SciPy", "React", "Three.js", "Node.js", "Docker", "Git"]),
]

MOTION = """
.sweep{animation:turn 7s linear infinite}
.packet{animation:hop 4.5s cubic-bezier(.6,0,.3,1) infinite}
.ecg{stroke-dasharray:100;animation:trace 3s linear infinite}
.caret{animation:blink 1.1s steps(2) infinite}
.ghost{animation:fade 5s ease-in-out infinite}
.beat,.blip{animation:blink 1.5s ease-in-out infinite}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes hop{from{offset-distance:0%}85%,to{offset-distance:100%}}
@keyframes trace{from{stroke-dashoffset:100}70%,to{stroke-dashoffset:0}}
@keyframes blink{50%{opacity:.15}}
@keyframes fade{0%,30%{opacity:0}45%,90%{opacity:1}to{opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def document(w, h, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, quote=True)}">'
        f"<style>{''.join(line.strip() for line in MOTION.splitlines())}</style>{body}</svg>"
    )


def arrow(x, y, size, colour, w=1.6):
    return (
        f'<path d="M{x} {y}h{size}m{-size * 0.36:.1f} {-size * 0.32:.1f}l{size * 0.36:.1f} {size * 0.32:.1f}l{-size * 0.36:.1f} {size * 0.32:.1f}" '
        f'fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def monogram(x, y, size, t):
    r = size * 0.24
    return (
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r:.1f}" fill="{t["tile"]}"/>'
        + text("sh", x + size * 0.45, y + size * 0.66, size * 0.52, t["mark"], "italic", anchor="middle")
        + f'<circle cx="{x + size * 0.77:.1f}" cy="{y + size * 0.63:.1f}" r="{size * 0.05:.1f}" fill="{t["accent"]}"/>'
    )


# --- the room ----------------------------------------------------------------


def plant(g: Iso, x, y, z, k=1.0):
    t = g.t
    px, py = g.p(x, y + 0.5 * k, z)
    u = g.k * k
    for dx, dy, turn in ((-0.62, -0.9, -40), (0.6, -0.95, 38), (-0.25, -1.45, -12), (0.28, -1.4, 14), (0, -0.85, 0)):
        lx, ly = px + dx * u, py + dy * u
        g.raw(f'<path d="M{px:.1f} {py:.1f}Q{px + dx * u * 0.2:.1f} {py + dy * u * 0.7:.1f} {lx:.1f} {ly:.1f}" fill="none" stroke="{t["ink"]}" stroke-width="1.3"/>')
        g.raw(
            f'<path transform="translate({lx:.1f} {ly:.1f}) rotate({turn})" d="M0 {0.3 * u:.1f}C{-0.34 * u:.1f} {0.12 * u:.1f} {-0.2 * u:.1f} {-0.34 * u:.1f} 0 {-0.46 * u:.1f}'
            f'C{0.2 * u:.1f} {-0.34 * u:.1f} {0.34 * u:.1f} {0.12 * u:.1f} 0 {0.3 * u:.1f}ZM0 {0.24 * u:.1f}V{-0.3 * u:.1f}" fill="{t["leaf"]}" stroke="{t["ink"]}" stroke-width="1.3" stroke-linejoin="round"/>'
        )
    g.cyl(x, y, z, 0.3 * k, 0.55 * k, (t["copper"], t["accent"], t["accent"]))


def ebot(g: Iso, x, y, z, k=1.0):
    """The little haulage robot from Strata Cobot."""
    t = g.t
    for dx in (0.12, 0.72):
        g.cyl(x + dx * k, y, z + 0.62 * k, 0.1 * k, 0.12 * k, (t["rug"],) * 3, w=1.2)
    g.box(x, y + 0.1 * k, z, 0.9 * k, 0.3 * k, 0.62 * k)
    g.box(x + 0.1 * k, y + 0.4 * k, z + 0.08 * k, 0.42 * k, 0.22 * k, 0.46 * k, t["wood"], w=1.2)
    for i, c in enumerate((t["accent"], t["leaf"])):
        g.ball(x + (0.22 + 0.18 * i) * k, y + 0.68 * k, z + 0.3 * k, 0.1 * k, c, w=1.1)
    g.cyl(x + 0.72 * k, y + 0.4 * k, z + 0.31 * k, 0.11 * k, 0.12 * k, w=1.1)
    for dz in (0.18, 0.42):
        g.ball(x + 0.9 * k, y + 0.27 * k, z + dz * k, 0.05 * k, t["accent"], stroke="none", extra='class="beat"')


def room(ox, oy, scale, t, tags=True):
    """The room as a cutaway corner. Object positions match the 3D scene."""
    g = Iso(ox, oy, scale, t)
    S, H = 8.4, 4.7
    g.poly([(0, 0, 0), (0, 0, S), (0, H, S), (0, H, 0)], t["wall"][1])
    g.poly([(0, 0, 0), (S, 0, 0), (S, H, 0), (0, H, 0)], t["wall"][0])
    g.poly([(0, 0, 0), (S, 0, 0), (S, 0, S), (0, 0, S)], t["floor"])
    for i in range(1, 10):
        g.line([(0, 0, S * i / 10), (S, 0, S * i / 10)], t["plank"], 1)
    th = 0.22
    g.poly([(0, 0, S), (S, 0, S), (S, -th, S), (0, -th, S)], t["wood"][1])
    g.poly([(S, 0, 0), (S, 0, S), (S, -th, S), (S, -th, 0)], t["wood"][2])

    # Window on the side wall.
    y0, y1, z0, z1 = 1.55, 3.95, 5.85, 7.75
    g.poly([(0, y0, z0), (0, y0, z1), (0, y1, z1), (0, y1, z0)], t["sky"])
    sx, sy = g.p(0, 3.05, 6.9)
    g.raw(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{0.34 * scale:.1f}" fill="{t["sun"]}"/>')
    if t is DARK:
        g.raw(f'<circle cx="{sx + 0.15 * scale:.1f}" cy="{sy - 0.09 * scale:.1f}" r="{0.28 * scale:.1f}" fill="{t["sky"]}"/>')
    g.line([(0, y0, (z0 + z1) / 2), (0, y1, (z0 + z1) / 2)])
    g.line([(0, (y0 + y1) / 2, z0), (0, (y0 + y1) / 2, z1)])
    g.box(0, y0 - 0.12, z0 - 0.12, 0.26, 0.12, z1 - z0 + 0.24)

    objects.mirror(g, 0.75, 0, 0.02, 1.08)
    objects.beam(g, 3.1, 3.35, 0, 1.0, 3.7)
    objects.mesh(g, 0, 2.15, 2.35, 1.0)

    # Sideboard: radio and parcel on top, trophy between them.
    g.box(0.05, 0, 1.75, 1.15, 1.2, 3.7, t["wood"])
    for i in (1, 2):
        g.line([(1.2, 0.12, 1.75 + 3.7 * i / 3), (1.2, 1.08, 1.75 + 3.7 * i / 3)], w=1.2)
    objects.parcel(g, 0.3, 1.2, 1.95, 0.9)
    objects.radio(g, 0.35, 1.2, 3.95, 0.95)

    # Workbench.
    for lx, lz in ((2.75, 0.45), (7.45, 0.45), (2.75, 1.75), (7.45, 1.75)):
        g.box(lx, 0, lz, 0.13, 1.45, 0.13, w=1.2)
    g.box(2.65, 1.45, 0.3, 5.05, 0.13, 1.7, t["wood"])
    objects.arm(g, 3.2, 1.58, 0.75, 0.88)
    objects.laptop(g, 5.05, 1.58, 0.75, 0.98)
    objects.lattice(g, 6.75, 1.58, 0.75, 0.95)

    objects.turret(g, 5.35, 0, 5.35, 1.12)
    ebot(g, 1.85, 0, 6.35, 1.15)
    plant(g, 0.8, 0, 7.55, 0.85)

    if tags:
        spots = [(3.15, 2.95, 0.75), (0.2, 3.02, 5.05), (5.35, 1.7, 5.35), (0.75, 3.45, 0.02), (7.75, 2.75, 0.75), (0, 3.95, 4.72), (6.85, 3.95, 0), (0.2, 2.35, 1.75), (6.05, 2.75, 0.6), (8.4, 4.35, 0)]
        for i, q in enumerate(spots, 1):
            cx, cy = g.p(*q)
            g.raw(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="{t["tag"]}" stroke="{t["accent"]}" stroke-width="1.6"/>')
            g.raw(text(f"{i:02d}", cx, cy + 3.6, 10, t["accent"], "monobold", anchor="middle"))
    return g.svg()


# --- pieces of the page ------------------------------------------------------


def hero(t):
    x = 40
    b = monogram(x, 40, 60, t)
    b += text(NAME.upper(), x + 80, 65, 13, t["ink"], "monobold", 0.2)
    b += text("AI · ROBOTICS · RADIO", x + 80, 87, 13, t["accent"], "mono", 0.2)
    for i, line in enumerate(("I fill this", "room with")):
        b += text(line, x - 3, 208 + i * 84, 84, t["ink"], "display", -0.025)
    b += text("things that work.", x - 3, 376, 84, t["accent"], "italic", -0.03)
    b += text("AI & Data Science student at Amrita. I build robots,", x, 432, 19, t["soft"])
    b += text("radios and learning systems, and measure what they do.", x, 460, 19, t["soft"])
    b += text("COME IN", x, 528, 13, t["ink"], "monobold", 0.2)
    b += arrow(x + 92, 523.5, 24, t["accent"])
    b += text(SITE.upper(), x + 132, 528, 13, t["accent"], "monobold", 0.14)
    b += f'<path d="M{x + 132} 541h{width(SITE.upper(), 13, "monobold", 0.14):.0f}" stroke="{t["accent"]}" opacity=".5"/>'
    b += room(872, 212, 40, t)
    b += text("FIG. 01 — THE ROOM. EACH NUMBER IS A PROJECT BELOW.", 872, 588, 11, t["soft"], "mono", 0.12, "middle")
    return document(1200, 604, f"{NAME}. I fill this room with things that work. AI and Data Science student at Amrita, building robots, radios and learning systems.", b)


def illustration(kind, t):
    """An object on its own, centred in the card's 210 x 330 side panel."""
    cx = 495
    if kind == "room":
        return room(cx, 150, 13.5, t, tags=False).replace('stroke-width="1.6"', 'stroke-width="0.9"')
    spec = {
        "arm": (442, 172, 72, (0, 0, 0), 1.0), "radio": (505, 158, 82, (0, 0, 0), 1.0), "turret": (cx, 190, 48, (0, 0, 0), 1.0),
        "mirror": (450, 238, 60, (0, 0, 0), 1.0), "mesh": (565, 210, 62, (0, 0, 0), 1.0), "beam": (416, 124, 60, (0, 0, 0), 1.0),
        "parcel": (505, 168, 98, (0, 0, 0), 1.0), "lattice": (cx, 190, 118, (0, 0, 0), 1.0), "laptop": (478, 168, 88, (0, 0, 0), 1.0),
    }[kind]
    ox, oy, scale, at, k = spec
    g = Iso(ox, oy, scale, t, 1.8)
    objects.OBJECTS[kind](g, *at, k, **({"length": 2.9} if kind == "beam" else {}))
    return g.svg()


def card(i, p, t):
    obj, kind, title, sub, stat, label, stack, status = p
    b = f'<defs><clipPath id="c"><rect width="600" height="330" rx="20"/></clipPath></defs><g clip-path="url(#c)">'
    b += f'<rect width="600" height="330" fill="{t["paper"]}"/><rect x="390" width="210" height="330" fill="{t["panel"]}"/>'
    b += illustration(kind, t) + "</g>"
    b += f'<rect x=".75" y=".75" width="598.5" height="328.5" rx="19.25" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>'
    b += text(f"{i:02d}", 30, 45, 13, t["accent"], "monobold", 0.12) + text(obj.upper(), 62, 45, 12, t["soft"], "mono", 0.16)
    b += text(status.upper(), 578, 306, 11, t["soft"], "mono", 0.14, "end")
    b += text(title, 29, 98, 37, t["ink"], "display", -0.015)
    b += text(sub, 30, 126, 15.5, t["soft"])
    b += text(stat, 28, 212, 54, t["accent"], "italic", -0.02)
    b += text(label.upper(), 30, 238, 10.5, t["soft"], "mono", 0.1)
    b += f'<path d="M30 272h332" stroke="{t["line"]}" stroke-width="1.5"/>'
    b += text(stack, 30, 303, 12, t["soft"], "mono")
    b += arrow(338, 299, 22, t["accent"])
    return document(600, 330, f"{i:02d}. {obj}: {title}. {sub}. {stat} {label}.", b)


def head(key, t):
    n, label, first, second = HEADS[key]
    b = f'<path d="M0 1h1200" stroke="{t["line"]}" stroke-width="1.5"/>'
    b += text(n, 0, 58, 14, t["accent"], "monobold", 0.12) + text(label.upper(), 36, 58, 14, t["soft"], "mono", 0.2)
    b += text(first, 330, 72, 58, t["ink"], "display", -0.02)
    b += text(second, 330 + width(first + " ", 58, "display", -0.02), 72, 58, t["accent"], "italic", -0.02)
    return document(1200, 104, f"{n}. {label}: {first} {second}", b)


def toolkit(t):
    b, y = "", 0
    for group, items in TOOLKIT:
        b += text(group.upper(), 0, y + 38, 13, t["soft"], "mono", 0.16)
        x = 330
        for item in items:
            w = width(item, 17, "medium") + 34
            if x + w > 1199:
                x, y = 330, y + 54
            b += f'<rect x="{x:.1f}" y="{y + 12}" width="{w:.1f}" height="42" rx="21" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            b += text(item, x + 17, y + 39, 17, t["ink"], "medium")
            x += w + 10
        y += 76
        b += f'<path d="M0 {y - 5}h1200" stroke="{t["line"]}" stroke-width="1.5"/>' if group != TOOLKIT[-1][0] else ""
    label = ". ".join(f"{g}: {', '.join(i)}" for g, i in TOOLKIT)
    return document(1200, y, label, b)


def signoff(t):
    b = f'<rect width="1200" height="250" rx="24" fill="{t["tile"]}"/>'
    inv = LIGHT if t is DARK else DARK
    b += text("The door", 60, 118, 76, inv["ink"], "display", -0.025)
    b += text("is open.", 60 + width("The door ", 76, "display", -0.025), 118, 76, inv["accent"], "italic", -0.025)
    b += text(SITE.upper(), 62, 184, 15, inv["ink"], "monobold", 0.14)
    b += arrow(62 + width(SITE.upper(), 15, "monobold", 0.14) + 18, 179, 28, inv["accent"], 1.8)
    g = Iso(1010, 128, 92, inv, 2)
    ebot(g, 0, 0, 0, 1.0)
    return document(1200, 250, f"The door is open: {SITE}", b + g.svg())


def covers(folder):
    """The object drawings on their own, coloured by CSS variables, for the portfolio site."""
    names = [k for k in LIGHT if k not in ("solid", "wood", "wall")]
    var = {k: f"var(--a-{k})" for k in names}
    var |= {k: tuple(f"var(--a-{k}{i})" for i in range(len(LIGHT[k]))) for k in ("solid", "wood", "wall")}
    folder.mkdir(parents=True, exist_ok=True)
    for *_, kind in ((p[0], p[1]) for p in PROJECTS):
        body, box = (room(330, 160, 38, var, tags=False), "0 0 660 540") if kind == "room" else (illustration(kind, var), "385 30 220 260")
        (folder / f"{kind}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="none" aria-hidden="true">{body}</svg>', encoding="utf-8")
    for name, t in (("light", LIGHT), ("dark", DARK)):
        flat = {f"--a-{k}{i if isinstance(v, tuple) else ''}": c for k, v in t.items() for i, c in enumerate(v if isinstance(v, tuple) else (v,))}
        print(name, "; ".join(f"{k}: {c}" for k, c in flat.items()))


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--covers":
        return covers(Path(sys.argv[2]))
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for name, t in (("light", LIGHT), ("dark", DARK)):
        files = {"hero": hero(t), "toolkit": toolkit(t), "signoff": signoff(t)}
        files |= {f"head-{k}": head(k, t) for k in HEADS}
        files |= {f"card-{i:02d}": card(i, p, t) for i, p in enumerate(PROJECTS, 1)}
        for stem, svg in files.items():
            (OUT / f"{stem}-{name}.svg").write_text(svg, encoding="utf-8")
    total = sum(f.stat().st_size for f in OUT.glob("*.svg"))
    print(f"{len(list(OUT.glob('*.svg')))} files, {total / 1024:.0f} KB")


if __name__ == "__main__":
    main()
