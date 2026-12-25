"""Sets text as SVG outlines, so the art looks the same everywhere without embedding fonts."""
from pathlib import Path

import uharfbuzz as hb

FONTS = Path(__file__).parent / "fonts"

FACES = {
    "display": ("Fraunces.ttf", {"opsz": 144, "wght": 400, "SOFT": 0, "WONK": 0}),
    "italic": ("Fraunces-Italic.ttf", {"opsz": 144, "wght": 400, "SOFT": 0, "WONK": 0}),
    "body": ("Inter.ttf", {"opsz": 14, "wght": 400}),
    "medium": ("Inter.ttf", {"opsz": 14, "wght": 560}),
    "mono": ("JetBrainsMono.ttf", {"wght": 450}),
    "monobold": ("JetBrainsMono.ttf", {"wght": 700}),
}

_cache: dict[str, hb.Font] = {}


def _font(name: str) -> hb.Font:
    if name not in _cache:
        file, axes = FACES[name]
        font = hb.Font(hb.Face(hb.Blob.from_file_path(str(FONTS / file))))
        font.set_variations(axes)
        _cache[name] = font
    return _cache[name]


class _Pen:
    """Collects glyph outlines as SVG path data at a given position and scale."""

    def __init__(self, scale: float):
        self.scale, self.x, self.y, self.out = scale, 0.0, 0.0, []

    def _p(self, *pts):
        return " ".join(f"{self.x + px * self.scale:.2f} {self.y - py * self.scale:.2f}" for px, py in pts)

    def moveTo(self, p):
        self.out.append("M" + self._p(p))

    def lineTo(self, p):
        self.out.append("L" + self._p(p))

    def qCurveTo(self, c, p):
        self.out.append("Q" + self._p(c, p))

    def curveTo(self, a, b, p):
        self.out.append("C" + self._p(a, b, p))

    def closePath(self):
        self.out.append("Z")

    endPath = closePath


def _shape(text, face):
    font = _font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    missing = [c for c, i in zip(text, buf.glyph_infos) if i.codepoint == 0]
    if missing:
        raise ValueError(f"{face} has no glyph for {missing} in {text!r}")
    return font, buf


def width(text, size, face="body", track=0.0):
    font, buf = _shape(text, face)
    advance = sum(p.x_advance for p in buf.glyph_positions) * size / font.face.upem
    return advance + track * size * max(len(buf.glyph_infos) - 1, 0)


def text(s, x, y, size, fill, face="body", track=0.0, anchor="start", extra=""):
    """One line of text with its baseline at y. track is letter spacing in em."""
    font, buf = _shape(s, face)
    scale = size / font.face.upem
    if anchor != "start":
        w = width(s, size, face, track)
        x -= w if anchor == "end" else w / 2
    pen = _Pen(scale)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen.x, pen.y = x + pos.x_offset * scale, y - pos.y_offset * scale
        font.draw_glyph_with_pen(info.codepoint, pen)
        x += pos.x_advance * scale + track * size
    return f'<path d="{"".join(pen.out)}" fill="{fill}"{" " + extra if extra else ""}/>'
