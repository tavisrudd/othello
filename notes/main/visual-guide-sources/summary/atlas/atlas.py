# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab==5.1.0","pikepdf==10.18.1"]
# ///
"""A navigable, vector map of the public papers. See Makefile for reproduction."""

import argparse
import json
import re
import subprocess
import sys
import tempfile
import tomllib
from collections import Counter
from math import atan2, cos, degrees, hypot, pi, sin
from pathlib import Path
from random import Random

import pikepdf
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

here = Path(__file__).resolve().parent
repo = here.parents[4]
sys.path.insert(0, str(repo / "papers/scripts"))
import functools
import itertools
import operator

from check_summary import PDF, node_id

pub = repo / "papers/summary"
gh = "https://github.com/tavisrudd/"
home = gh + "math-papers-summary"
url = {"ERG": gh + "ergodis"}
name = {"ERG": "Ergodis"}
inventory = tomllib.loads((repo / "papers/repositories.toml").read_text())
repositories = {r["name"] for r in inventory["repository"]}
abstracts = (pub / "ABSTRACTS.md").read_text()
counts = Counter(r for r, f in PDF.findall(abstracts))
for section in re.split(r"(?m)^####? ", abstracts)[1:]:
    r, f = PDF.findall(section)[0]
    k = node_id(r, f, counts)
    # Both editions resolve manuscript IDs here, even when siblings share a repository.
    assert r in repositories, r
    url[k] = gh + r
    name[k] = section.splitlines()[0].removesuffix(" *(companion)*")
sites = {}
for line in (here / "sites.txt").read_text().splitlines():
    if line.startswith("#"):
        continue
    info, k = line.split(" | ")
    field, num, x, y, short = info.split(" ", 4)
    sites[k] = (field, num, int(x), int(y), short)
assert set(sites) == set(url), set(sites) ^ set(url)
nums = {v[1]: k for k, v in sites.items()}
assert sorted(map(int, nums)) == list(range(len(sites)))
name[nums["11"]] += " (Working Notes)"
headlines = json.loads((here / "headlines.json").read_text())
assert set(headlines) == set(nums)
questions = json.loads((here / "questions.json").read_text())
routes = json.loads((here / "routes.json").read_text())
for face, family in [
    ("T", "STIX Two Text"),
    ("I", "STIX Two Text"),
    ("B", "STIX Two Text"),
    ("F", "STIX Two Text"),
    ("M", "IBM Plex Mono"),
    ("D", "IBM Plex Mono"),
]:
    base = Path(subprocess.check_output(["fc-match", family, "-f", "%{file}"], text=True)).parents[1]
    style = {"F": "Bold", "B": "SemiBold", "D": "SemiBold", "I": "Italic"}.get(face, "Regular")
    fonts.registerFont(
        TTFont(face, str(base / "truetype" / (family.replace(" ", "") + "-" + style + ".ttf")))
    )
blue = "#254C87"
red = "#AD3D28"
ink = "#282820"
grey = "#514F45"
pale = "#DFE5E3"
water = "#EAF3F5"
land = "#FCF7E9"
white = "#FFFFFF"
teal = "#296769"
areas = {
    "AG": ("Algebraic geometry", blue, 364, 233),
    "AR": ("Arithmetic geometry", "#865032", 774, 183),
    "FG": ("Finite geometry", teal, 185, 493),
    "CL": ("Algebraic combinatorics", red, 491, 435),
    "QI": ("Quantum information", "#654F77", 429, 709),
    "ST": ("Statistics", "#805C18", 861, 419),
    "FI": ("Mathematical physics", "#395D83", 862, 749),
    "E": ("Optimization", teal, 167, 766),
}


def keys(a):
    return [k for k, v in sites.items() if v[0] == a]


def interval(items):
    numbers = [sites[k][1] for k in items]
    if numbers == ["00"]:
        return "E"
    ranges = []
    for _, group in itertools.groupby(enumerate(numbers), lambda pair: int(pair[1]) - pair[0]):
        run = [number for _, number in group]
        ranges.append("–".join((run[0], run[-1])) if len(run) > 1 else run[0])
    return ", ".join(ranges)


def xy(k):
    return sites[k][2:4]


def pt(n):
    return xy(nums[str(n).zfill(2)])


def width(t, f, z):
    return fonts.stringWidth(t, f, z)


def col(c):
    return HexColor(c)


def tx(x, y, t, z=20, f="T", c=ink, anchor="l", rot=0):
    if "ₙ" in t:
        # STIX Two Text lacks subscript n. Typeset the index in its own baseline.
        first, last = t.split("ₙ", 1)
        assert anchor == "l" and rot == 0
        tx(x, y, first, z, f, c)
        x += width(first, f, z)
        tx(x, y + z * 0.15, "n", z * 0.7, f, c)
        tx(x + width("n", f, z * 0.7), y, last, z, f, c)
        return
    assert all(ord(char) in fonts.getFont(f).face.charWidths for char in t), (t, f)
    g.saveState()
    g.translate(x, -y)
    g.rotate(rot)
    g.setFont(f, z)
    g.setFillColor(col(c))
    {"c": g.drawCentredString, "l": g.drawString, "r": g.drawRightString}[anchor](0, 0, t)
    g.restoreState()


def line(points, c=ink, w=1, fill=None, dash=None):
    p = g.beginPath()
    p.moveTo(points[0][0], -points[0][1])
    for x, y in points[1:]:
        p.lineTo(x, -y)
    if fill:
        p.close()
    paint(p, c, w, fill, dash)


def paint(p, c, w, fill, dash=None):
    g.saveState()
    if c:
        g.setStrokeColor(col(c))
        g.setLineWidth(w)
    if dash:
        g.setDash(dash)
    if fill:
        g.setFillColor(col(fill))
    g.drawPath(p, stroke=int(bool(c)), fill=int(bool(fill)))
    g.restoreState()


def rect(x, y, w, h, c=None, b=None, lw=1):
    line([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], b, lw, c)


def dot(x, y, r, c=ink, edge=None, w=1):
    p = g.beginPath()
    p.circle(x, -y, r)
    paint(p, edge, w, c)


def curve(a, b, c, d, color=ink, w=1, dash=None):
    p = g.beginPath()
    p.moveTo(a[0], -a[1])
    p.curveTo(b[0], -b[1], c[0], -c[1], d[0], -d[1])
    paint(p, color, w, None, dash)


def paragraph(x, y, s, length, z=22, lead=26, f="T", c=ink):
    for t in simpleSplit(s, f, z, length):
        assert width(t, f, z) <= length + 1, t
        tx(x, y, t, z, f, c)
        y += lead
    return y


# Preserve site identities up to the point where an external annotation is emitted.
hotspots = {}
paper_links = {}
viewport = None
# Origin and width of each regional detail, in coordinates of the whole map.
windows = {
    "AG": (131, 5, 465),
    "AR": (558, 14, 460),
    "FI": (647, 534, 422),
    "ST": (654, 307, 404),
    "CL": (237, 254, 497),
    "FG": (0, 233, 440),
    "QI": (226, 511, 423),
    "E": (10, 574, 335),
}


def link(to, x, y, w, h):
    if viewport:
        left, top, magnification, mw, mh = viewport
        x -= 42
        y -= 175
        assert 0 <= x < x + w <= 1100 and 0 <= y < y + h <= 854
        page = sequence[g.getPageNumber() - 1]
        hotspots.setdefault(page, []).append([to, round(x, 1), round(y, 1), round(w, 1), round(h, 1)])
        x, y = 42 + (x - left) * magnification, 175 + (y - top) * magnification
        w, h = w * magnification, h * magnification
        assert 41.99 <= x and x + w <= 42.01 + mw and 174.99 <= y and y + h <= 175.01 + mh, (page, to, x, y)
    box = (x * scale, (H - y - h) * scale, (x + w) * scale, (H - y) * scale)
    if to in sites:
        paper_links.setdefault(sequence[g.getPageNumber()-1], []).append(to)
        to = url[to]
    if to.startswith("https:"):
        g.linkURL(to, box, relative=0, thickness=0)
    else:
        g.linkRect("", to, box, relative=0, thickness=0)


def polar(x, y, r, a):
    return x + r * cos(a), y + r * sin(a)


def compass(x, y):
    tint = "#88A5A9"
    dot(x, y, 22, None, tint, 0.85)
    for j in range(8):
        angle = j * pi / 4
        radius = 30 if j % 2 == 0 else 17
        tip = polar(x, y, radius, angle)
        for side in (-1, 1):
            base = polar(x, y, 3.2, angle + side * pi / 2)
            line([(x, y), tip, base], tint, 0.65, water if side == 1 else tint)
    tx(x, y - 35, "N", 13, "T", tint, "c")


def coast(vertices, rough=0.285):
    def split(a, b):
        x, y = a
        u, v = b
        dx = u - x
        dy = v - y
        if hypot(dx, dy) < 6:
            return [a]
        j = R.uniform(-rough, rough)
        m = ((x + u) / 2 - j * dy, (y + v) / 2 + j * dx)
        return split(a, m) + split(m, b)

    return functools.reduce(
        operator.iadd, (split(a, b) for a, b in zip(vertices, vertices[1:] + vertices[:1])), []
    )


def isle(points, small=False):
    shape = coast(points)
    for c, w in [("#C4DCE0", 8), (water, 6), ("#719093", 1.45)]:
        if not small or w < 8:
            line(shape, c, w, land)
    return shape


def mountain(x, y, h):
    t = (x, y - h)
    line([(x - h * 0.79, y), t, (x + h * 0.87, y + 1)], None, 0, land)
    line(
        [
            (x - h * 0.79, y),
            (x - h * 0.38, y - h * 0.46),
            t,
            (x + h * 0.38, y - h * 0.43),
            (x + h * 0.49, y - h * 0.4),
            (x + h * 0.87, y + 1),
        ],
        "#827B69",
        1.38,
    )
    for i in range(2, 11):
        j = i * 0.097
        line([(x + h * j * 0.05, y - h + h * j * 0.77), (x + 0.66 * h * j, y - h + j * h)], "#9A8F76", 0.95)
    line(
        [
            (x - h * 0.22, y - h * 0.67),
            (x - h * 0.05, y - h * 0.75),
            (x + h * 0.04, y - h * 0.65),
            (x + h * 0.13, y - h * 0.79),
        ],
        "#827B69",
        0.9,
    )


def ridge(x, y, n, dx, dy, h):
    for i in range(n):
        mountain(x + dx * i, y + dy * i + R.uniform(-6, 5), h * R.uniform(0.72, 1.2))
    for i in range(n - 1):
        mountain(x + dx * (i + 0.5), y + dy * i + 7, h * R.uniform(0.35, 0.65))


def woods(x, y, n):
    for px, py in sorted(
        [(x + R.uniform(-26, 26), y + R.uniform(-9, 9)) for _ in range(n)], key=lambda p: p[1]
    ):
        line([(px, py), (px, py - 10)], "#799482", 1.1)
        for dy in [3, 6]:
            line([(px - 3, py - dy), (px, py - dy - 4), (px + 3, py - dy)], "#799482", 1)


def rivers(shore, basins):
    """Draw each catchment inside the same path used to ink its island."""
    clip = g.beginPath()
    clip.moveTo(shore[0][0], -shore[0][1])
    for x, y in shore[1:]:
        clip.lineTo(x, -y)
    clip.close()
    g.saveState()
    g.clipPath(clip, stroke=0, fill=0)

    def channel(points, upstream, downstream):
        # Interpolate the bends with common tangents, widening towards the sea.
        controls = [points[0], *points, points[-1]]
        for i, (a, b, c, d) in enumerate(zip(controls, controls[1:], controls[2:], controls[3:])):
            start = tuple(b[j] + (c[j] - a[j]) / 6 for j in [0, 1])
            end = tuple(c[j] - (d[j] - b[j]) / 6 for j in [0, 1])
            width = upstream + (downstream - upstream) * (i + 0.5) / (len(points) - 1)
            curve(b, start, end, c, "#C2D9D7", width)

    for course, creeks in basins:
        u, v = course[-1]
        mouth = min(shore, key=lambda pt: hypot(pt[0] - u, pt[1] - v))
        assert hypot(mouth[0] - u, mouth[1] - v) < 10
        channel([*course[:-1], mouth], 0.48, 1.34)
        for junction, brook in creeks:
            channel([*brook, course[junction]], 0.36, 0.86)
    g.restoreState()


def geography():
    rect(0, 0, 1100, 854, water)
    continent = isle(
        [
            (61, 308),
            (131, 313),
            (185, 270),
            (173, 222),
            (196, 145),
            (248, 95),
            (373, 39),
            (489, 58),
            (538, 91),
            (523, 134),
            (587, 162),
            (636, 80),
            (797, 44),
            (929, 89),
            (944, 151),
            (1017, 200),
            (970, 255),
            (985, 330),
            (906, 365),
            (841, 342),
            (820, 367),
            (936, 379),
            (992, 456),
            (967, 510),
            (863, 539),
            (784, 499),
            (723, 511),
            (690, 480),
            (650, 515),
            (562, 536),
            (538, 578),
            (490, 592),
            (535, 613),
            (604, 663),
            (573, 729),
            (433, 758),
            (321, 744),
            (256, 692),
            (288, 601),
            (176, 597),
            (101, 551),
            (43, 540),
            (55, 460),
            (23, 403),
            (75, 387),
            (34, 351),
        ]
    )
    physics = isle(
        [
            (645, 636),
            (707, 565),
            (766, 589),
            (841, 567),
            (940, 586),
            (983, 638),
            (1032, 656),
            (1043, 722),
            (1009, 783),
            (909, 800),
            (779, 778),
            (730, 734),
            (686, 724),
        ]
    )
    isle(
        [
            (55, 730),
            (76, 670),
            (166, 638),
            (231, 662),
            (238, 699),
            (273, 760),
            (231, 802),
            (157, 812),
            (101, 792),
        ]
    )
    for x, y, r in [(299, 784, 12), (590, 95, 9), (677, 746, 7), (1016, 347, 8)]:
        isle([polar(x, y, r * R.uniform(0.7, 1.25), j * pi / 5) for j in range(10)], True)
    # The high passes divide drainage basins. A brook ends at a specific bend
    # of the receiving stream. The last point of each main course picks an inlet.
    rivers(
        continent,
        [
            (
                [
                    (376, 94),
                    (388, 102),
                    (392, 112),
                    (405, 117),
                    (417, 113),
                    (425, 117),
                    (434, 116),
                    (454, 128),
                    (472, 127),
                    (477, 131),
                    (490, 129),
                    (502, 134),
                    (511, 131),
                    (523, 134),
                ],
                [(3, [(357, 99), (360, 109), (370, 111), (381, 119)]), (8, [(457, 117), (466, 119)])],
            ),
            (
                [
                    (277, 312),
                    (265, 317),
                    (259, 324),
                    (245, 321),
                    (233, 327),
                    (223, 322),
                    (215, 325),
                    (201, 315),
                    (187, 318),
                    (169, 311),
                    (162, 305),
                    (148, 303),
                ],
                [(4, [(254, 304), (242, 310), (241, 316)]), (8, [(219, 338), (207, 332), (196, 331)])],
            ),
            (
                [
                    (305, 322),
                    (308, 336),
                    (302, 343),
                    (306, 353),
                    (298, 369),
                    (306, 381),
                    (302, 398),
                    (306, 403),
                    (300, 418),
                    (306, 434),
                    (294, 439),
                    (290, 451),
                    (297, 460),
                    (286, 477),
                    (291, 487),
                    (286, 492),
                    (292, 505),
                    (286, 519),
                    (294, 538),
                    (287, 551),
                    (295, 561),
                    (297, 570),
                    (292, 578),
                    (292, 584),
                    (287, 589),
                    (288, 601),
                ],
                [
                    (4, [(282, 319), (278, 331), (286, 339), (286, 358)]),
                    (11, [(336, 410), (332, 422), (321, 439), (305, 446)]),
                ],
            ),
            (
                [
                    (671, 347),
                    (682, 351),
                    (696, 344),
                    (708, 346),
                    (717, 337),
                    (735, 342),
                    (747, 333),
                    (759, 334),
                    (768, 342),
                    (783, 340),
                    (795, 351),
                    (808, 351),
                    (820, 367),
                ],
                [(2, [(657, 357), (668, 363), (680, 360)]), (5, [(684, 329), (702, 327), (715, 332)])],
            ),
            (
                [
                    (626, 370),
                    (639, 378),
                    (655, 375),
                    (672, 388),
                    (685, 388),
                    (690, 398),
                    (704, 406),
                    (705, 419),
                    (717, 430),
                    (708, 444),
                    (713, 452),
                    (706, 460),
                    (698, 465),
                    (695, 473),
                    (690, 480),
                ],
                [(3, [(664, 357), (665, 368), (670, 372)]), (7, [(728, 390), (717, 394), (716, 410)])],
            ),
        ],
    )
    rivers(
        physics,
        [
            (
                [
                    (823, 701),
                    (813, 689),
                    (802, 688),
                    (794, 679),
                    (777, 680),
                    (771, 674),
                    (754, 672),
                    (739, 659),
                    (727, 661),
                    (712, 650),
                    (702, 654),
                    (683, 648),
                    (665, 644),
                ],
                [(4, [(805, 705), (791, 702), (788, 693)]), (9, [(733, 638), (719, 641)])],
            ),
        ],
    )
    ridge(255, 304, 4, 18, 6, 23)
    ridge(611, 366, 4, 20, -6, 28)
    ridge(346, 97, 3, 17, -2, 19)
    ridge(816, 722, 3, 17, -4, 22)
    woods(141, 522, 7)
    woods(748, 358, 5)
    woods(107, 688, 8)
    woods(325, 560, 4)
    compass(85, 95)


def roads(active=None):
    for seq in [
        [4, 5, 7, 1, 2],
        [7, 6, 10, 8, 11, 9, 3],
        [19, 20, 21, 17, 18, 23, 22, 15, 12, 14, 13, 19],
        [17, 16, 15],
        [17, 52],
        [17, 53],
        [40, 41, 43, 44, 42, 45, 46, 47, 39, 40],
        [42, 48, 39],
        [30, 31, 32, 36, 33, 35, 37],
        [30, 34, 38],
        [24, 25, 26],
        [28, 27, 29],
        [51, 50, 49],
    ]:
        for m, n in itertools.pairwise(seq):
            x, y = pt(m)
            u, v = pt(n)
            color = "#B59A77" if active is None or m in active and n in active else "#EBE4D5"
            curve(
                (x, y),
                (x * 0.74 + u * 0.26, y * 0.6 + v * 0.4 + 8),
                (x * 0.29 + u * 0.71, y * 0.4 + v * 0.6 - 7),
                (u, v),
                color,
                1.1,
                [2, 3.2],
            )


def base(title, subtitle, section, *, window=(0, 0, 1100), map_width=1100, map_height=854):
    global viewport
    g.saveState()
    g.scale(scale, scale)
    g.translate(0, H)
    g.setLineJoin(1)
    g.setLineCap(1)
    tx(42, 44, "TAVIS RUDD    /    A FIELD GUIDE TO THE PAPERS", 17, "M", blue)
    tx(40, 111, title, 55, "T")
    tx(43, 149, subtitle, 22, "I", grey)
    for i, (label, dest) in enumerate([("Papers", "papers"), ("Objects", "r0"), ("Questions", "q0")]):
        x = 913 + i * 216
        active = section == i
        rect(x, 50, 200, 56, blue if active else white, blue, 0.9)
        tx(x + 100, 87, label, 25, "B", white if active else blue, "c")
        link(dest, x, 50, 200, 56)
    g.saveState()
    g.translate(42, -175)
    left, top, span = window
    zoom = map_width / span
    viewport = left, top, zoom, map_width, map_height
    frame = g.beginPath()
    frame.rect(0, -map_height, map_width, map_height)
    g.clipPath(frame, stroke=0, fill=0)
    g.scale(zoom, zoom)
    g.translate(-left, top)
    g.doForm("world")
    g.addLiteral("% ATLAS OVERLAY")


def bottom(page):
    g.restoreState()
    line([(42, 1060), (1558, 1060)], pale, 1.4)
    tx(42, 1097, "github.com/tavisrudd/math-papers-summary", 18, "M", blue)
    link(home, 42, 1071, 435, 34)
    tx(803, 1097, "‹  Previous     /     Index     /     Next  ›", 19, "B", blue, "c")
    link(sequence[(page - 2) % len(sequence)], 596, 1065, 146, 55)
    link("papers", 754, 1065, 95, 55)
    link(sequence[page % len(sequence)], 872, 1065, 137, 55)
    tx(1558, 1097, "A map of mathematics    /    " + str(page).zfill(2), 18, "M", blue, "r")
    g.restoreState()
    g.showPage()


# Each field has its own skyline, cut in a common pen line.
def town(x, y, a, scale=1, quiet=False):
    c = areas[a][1] if not quiet else "#EDE6D7"
    stroke = "#343127" if not quiet else "#E2DCCB"
    g.saveState()
    g.translate(x, -y)
    g.scale(scale, scale)

    def draw(p, fill=None, w=1.15):
        line(p, stroke, w, fill)

    def wall(x, y, w, h):
        rect(x, y, w, h, land, stroke, 1.2)
        for v in range(2, int(h), 3):
            line([(x + w - 3, y + v + 1), (x + w, y + v - 1)], stroke, 0.68)
        rect(x + w * 0.36, y + h * 0.55, w * 0.23, h * 0.45, stroke)
        line([(x + 2.5, y + 2), (x + 2.5, y + 4)], stroke, 1)

    def spire(u, top, w):
        wall(u - w / 2, top, w, 9 - top)
        draw([(u - w * 0.69, top + 0.5), (u, top - 10), (u + w * 0.69, top + 0.5)], c)
        line([(u - w * 0.34, top - 1), (u, top - 7)], land, 0.74)

    for u, b in [(-15, 10), (-12, 12), (-6, 13)]:
        line([(u, b), (-u + 1, b - 0.8)], stroke, 0.65)
    if a == "AG":
        wall(-10, -2, 20, 11)
        draw([(-11, -2), (-8, -8), (7, -8), (11, -2)], c)
        spire(-7, -6, 7)
        spire(7, -6, 7)
    elif a == "AR":
        wall(-7, -7, 14, 16)
        draw(
            [
                (-9, -5),
                (-9, -11),
                (-5, -11),
                (-5, -8),
                (-2, -8),
                (-2, -11),
                (2, -11),
                (2, -8),
                (5, -8),
                (5, -11),
                (9, -11),
                (9, -5),
            ],
            c,
        )
        draw([(0, -11), (0, -20), (10, -18), (0, -15)], c)
    elif a == "CL":
        wall(-10, -1, 20, 10)
        draw([(-13, 0), (-9, -7), (6, -7), (12, 0)], c)
        spire(0, -6, 8)
    elif a == "FG":
        wall(-10, 0, 20, 9)
        draw([(-12, 0), (-1, -11), (12, 0)], c)
        draw([(-8, 0), (-1, -7), (7, 0)], land, 0.7)
        for u in [-8, -4, 4, 8]:
            line([(u, 1), (u, 9)], stroke, 1.2)
    elif a == "ST":
        wall(-10, -1, 20, 10)
        draw([(-10, -2), (-9, -7), (-5, -11), (0, -12), (6, -10), (9, -7), (10, -2)], c)
        draw([(-3, -8), (0, -14), (11, -20), (13, -16), (4, -10)], land)
        line([(-12, -2), (12, -2)], stroke, 1.8)
    elif a == "FI":
        draw([(-8, 9), (-5, -8), (5, -8), (8, 9)], land)
        draw([(-6, -5), (6, -5), (7, 0), (-7, 0)], c)
        draw([(-7, -8), (-7, -13), (7, -13), (7, -8)], land)
        draw([(-9, -13), (0, -19), (9, -13)], c)
        rect(-1.5, 4, 3, 5, stroke)
        for u in [-3, 3]:
            line([(u, -12), (u, -9)], stroke)
    elif a == "QI":
        wall(-11, -1, 22, 10)
        draw([(-12, 0), (-8, -8), (-3, -9), (1, 0)], c)
        draw([(-2, 0), (5, -13), (13, 0)], c)
        rect(3, 4, 3, 5, stroke)
    else:
        draw([(-9, 9), (-6, -7), (6, -7), (9, 9)], land)
        draw([(-9, -7), (0, -15), (9, -7)], c)
        for j in range(4):
            t = 0.62 + pi * j / 2
            draw(
                [(0, -6), polar(0, -6, 16, t), polar(0, -6, 16, t + 0.20), polar(0, -6, 6, t + 0.41)],
                land,
                0.95,
            )
        dot(0, -6, 2, stroke)
    g.restoreState()


def caption(x, y, t, z=16, c=ink, side="l", f="I"):
    x -= width(t, f, z) if side == "r" else 0
    g.saveState()
    obj = g.beginText(x, -y)
    obj.setFont(f, z)
    obj.setTextRenderMode(1)
    g.setStrokeColor(col(land))
    g.setLineWidth(3.4)
    obj.textOut(t)
    g.drawText(obj)
    g.restoreState()
    g.saveState()
    tx(x, y, t, z, f, c)
    g.restoreState()


placement = {
    1: (16, 6, "Stabilization"),
    2: (-15, 5, ""),
    3: (-14, 5, "Six Axes"),
    4: (-16, 5, "Atoms"),
    5: (-15, -3, "Flips"),
    6: (14, -2, ""),
    7: (-14, 5, ""),
    8: (14, 5, ""),
    9: (14, 7, ""),
    10: (15, 6, ""),
    11: (14, 4, "Theta"),
    12: (-15, 7, "176c2"),
    13: (-14, 3, ""),
    14: (-14, 7, ""),
    15: (14, 6, "Isogenies"),
    16: (-14, 1, "Density"),
    17: (14, 6, ""),
    18: (-15, 1, ""),
    19: (-14, -1, ""),
    20: (15, 5, ""),
    21: (14, 5, ""),
    22: (-15, 6, ""),
    23: (14, 5, ""),
    24: (14, 7, "Sunset"),
    25: (14, 4, ""),
    26: (14, 6, "Level 48"),
    27: (14, 7, "Skewness"),
    28: (-14, 4, "K3"),
    29: (14, 5, "Rare peaks"),
    30: (-15, 7, ""),
    31: (-15, 7, ""),
    32: (-14, 6, "Trades"),
    33: (-16, 1, ""),
    34: (15, -1, "Cubics"),
    35: (15, 4, "Cuts"),
    36: (15, 8, "Phase"),
    37: (-16, -3, "Noise"),
    38: (-16, -1, "Pencil"),
    39: (-14, 4, "Deep holes"),
    40: (14, 6, ""),
    41: (-14, 5, ""),
    42: (-15, 6, ""),
    43: (15, 6, "Arcs"),
    44: (14, 5, ""),
    45: (-15, 6, ""),
    46: (15, 6, ""),
    47: (15, 6, ""),
    48: (15, 6, "Cubes"),
    49: (15, 4, "Gates"),
    50: (-16, 5, ""),
    51: (14, 6, "Repair"),
    52: (14, 6, ""),
    53: (14, 6, ""),
    0: (14, 5, "Ergodis"),
}


def marker(k):
    a, n, x, y, _abbr = sites[k]
    town(x, y, a, 0.87)
    dx, dy, t = placement[int(n)]
    if n != "00":
        t = ""
    align = "l" if dx > 0 else "r"
    nx = x + dx
    caption(nx, y + dy, n if n != "00" else "E", 16, areas[a][1], align, "B")
    if t:
        caption(nx + (21 if dx > 0 else -21), y + dy, t, 16, ink, align)
    span = 34 + (width(t, "I", 16) + 3 if t else 0)
    link(k, 42 + x - (15 if dx > 0 else span), 175 + y - 16, span + 15, 30)


def overview():
    g.bookmarkPage("papers")
    g.addOutlineEntry("Papers", "papers")
    base(
        "Our map of mathematics",
        "Choose a numbered site for its GitHub repository, or follow a subject into its neighbourhood.",
        0,
    )
    roads()
    fieldnames()
    for k in sites:
        marker(k)
    fieldlinks()
    side()
    tx(1180, 207, "MAP KEY", 19, "D", blue)
    tx(1180, 252, "Where we’ve been", 35, "T")
    y = 305
    for a in order:
        label, c, _x0, _y0 = areas[a]
        numbers = interval(keys(a))
        line([(1180, y - 30), (1558, y - 30)], pale)
        town(1193, y - 2, a, 0.92)
        tx(1218, y, numbers, 16, "D", c)
        tx(max(1283, 1218 + width(numbers, "D", 16) + 12), y, label, 21, "B", c)
        tx(
            1218,
            y + 26,
            {
                "AG": "Cubics and Hodge theory",
                "AR": "Elliptic curves and division fields",
                "ST": "Sample skewness",
                "CL": "Clebsch and conference matrices",
                "QI": "Gates and data repair",
                "FG": "Arcs, graphs and codes",
                "FI": "Sunset integrals",
                "E": "Ergodis, our exact solver",
            }[a],
            20,
            "T",
            grey,
        )
        link("field" + a, 1176, y - 28, 384, 70)
        y += 78
    line([(1180, y - 30), (1558, y - 30)], pale)
    paragraph(
        1180,
        y + 5,
        "Dotted paths join neighbouring papers. Choose Objects to follow a trail across fields.",
        376,
        21,
        26,
        "I",
        grey,
    )
    bottom(1)


W = 1600
scale = landscape(A4)[0] / W
H = landscape(A4)[1] / scale


def lettering(x, y, t, z, arc=0, rot=0, f="B", c=red, tracking=1, halo=land):
    # Letter positions and tangents along a shallow parabolic baseline.
    size = width(t, f, z) + (len(t) - 1) * tracking
    assert all(ord(char) in fonts.getFont(f).face.charWidths for char in t), (t, f)
    g.saveState()
    g.translate(x, -y)
    g.rotate(rot)
    for under in [True, False]:
        u = -size / 2
        for letter in t:
            w = width(letter, f, z)
            v = (u + w / 2) / size
            g.saveState()
            g.translate(u + w / 2, -4 * arc * v * v)
            g.rotate(-degrees(atan2(8 * arc * v, size)))
            if under:
                obj = g.beginText(-w / 2, 0)
                obj.setFont(f, z)
                obj.setTextRenderMode(1)
                g.setStrokeColor(col(halo))
                g.setLineWidth(4)
                obj.textOut(letter)
                g.drawText(obj)
            else:
                tx(0, 0, letter, z, f, c, "c")
            g.restoreState()
            u += w + tracking
    g.restoreState()


def fieldnames(focus=None, *, local=False):
    labels = [
        ("AG", "Algebraic Geometry", 21, 8, 1),
        ("AR", "Arithmetic Geometry", 20, -7, 2),
        ("CL", "Algebraic Combinatorics", 18, -6, 5),
        ("ST", "Statistics", 21, 6, -5),
        ("FI", "Mathematical Physics", 19, -7, -3),
        ("QI", "Quantum Information", 19, 7, 0),
        ("FG", "Finite Geometry", 19, 6, -3),
        ("E", "Optimization", 19, -5, 6),
    ]
    for a, t, z, arc, theta in labels:
        if local and a != focus:
            continue
        _label, _c, x, y = areas[a]
        colour = "#933126" if focus is None or a == focus else "#AC8474"
        lettering(x, y, t.upper(), z, arc, theta, "F" if a == focus else "T", colour, 1.2)


order = ["AG", "AR", "FI", "ST", "CL", "FG", "QI", "E"]
views = (
    ["papers"]
    + ["field" + a for a in order]
    + ["r" + str(i) for i in range(len(routes))]
    + ["q" + str(i) for i in range(len(questions))]
)


def groups(a):
    items = keys(a)
    if len(items) <= 6:
        return [items]
    half = (len(items) + 1) // 2
    return [items[:half], items[half:]]


def chapter(a, i):
    return "field" + a + ("-continued" if i else "")


sequence = (
    ["papers"] + [chapter(a, i) for a in order for i in range(len(groups(a)))] + views[1 + len(order) :]
)


def fieldlinks():
    for a, (title, color, x, y) in areas.items():
        w = width(title.upper(), "T", 20) + len(title)
        link("field" + a, 42 + x - w / 2, 175 + y - 20, w, 26)


def muted(active=(), regional=False):
    roads({int(sites[k][1]) for k in active} if regional else set())
    for k, s in sites.items():
        if k not in active:
            x, y = xy(k)
            town(x, y, s[0], 0.57, True)


def side():
    global viewport
    viewport = None
    g.addLiteral("% END OVERLAY")
    g.restoreState()
    g.saveState()


def rail(items, idx, prefix, label, left, span, top):
    tx(left, top + 22, label, 18, "D", blue)
    step = span / len(items)
    for j in range(len(items)):
        x = left + j * step
        if j == idx:
            rect(x, top + 40, step - 5, 42, blue)
        tx(x + step / 2 - 2, top + 68, str(j + 1).zfill(2), 20, "D", white if j == idx else blue, "c")
        link(prefix + str(j), x, top + 40, step - 4, 42)
    line([(left, top + 104), (left + span, top + 104)], pale, 1)


# This series follows the same six points into several subjects.
subjects = {
    "29": "Coding theory",
    "30": "Finite geometry",
    "31": "Algebraic combinatorics",
    "32": "Algebraic geometry",
    "33": "Algebraic geometry",
    "34": "Spectral theory",
    "35": "Quantum coding",
    "36": "Stochastic dynamics",
    "37": "Algebraic geometry",
}


def entries(rows, start, *, left=798, bottom=1027, max_size=26, journey=False):
    """Fit complete titles and a short result, without truncation."""
    span = 1558 - left - 52
    for size in range(max_size, 18, -1):
        lead = size * 1.11
        detail = size - 2
        lengths = [
            (len(simpleSplit(name[k], "B", size, span)), len(simpleSplit(text, "T", detail, span)))
            for _, k, text in rows
        ]
        sizes = [nt * lead + nd * detail * 1.16 + 6 for nt, nd in lengths]
        gap = min(53, (bottom - start - sum(sizes)) / len(rows))
        if gap >= 16:
            break
    assert gap >= 16, (rows[0][0], gap)
    y = start
    for (label, k, text), height in zip(rows, sizes):
        line([(left, y), (1558, y)], pale, 1)
        baseline = y + size + gap * 0.38
        tx(
            left + 1,
            baseline,
            label,
            19,
            "D",
            red if journey else areas[sites[k][0]][1],
        )
        after = paragraph(left + 52, baseline, name[k], span, size, lead, "B", blue)
        paragraph(left + 52, after + 5, text, span, detail, detail * 1.16)
        indent = 52 if journey else 0
        if journey:
            area, n, *_ = sites[k]
            part = next(i for i, chunk in enumerate(groups(area)) if k in chunk)
            tx(left + 1, baseline + 27, "E" if k == "ERG" else n, 18, "D", blue)
            link(k, left, y, 47, baseline + 6 - y)
            link(chapter(area, part), left, baseline + 6, 47, 31)
        link(k, left + indent, y, 1558 - left - indent, height + gap - 1)
        y += height + gap
    assert y <= bottom + 0.1


def region(a, part, chunk):
    dest = chapter(a, part)
    title, c, *_ = areas[a]
    chunks = groups(a)

    g.bookmarkPage(dest)
    g.addOutlineEntry(title + ("  /  " + interval(chunk) if len(chunks) > 1 else ""), dest, 1)
    base(
        title,
        "Choose a landmark or a title to visit the paper’s GitHub repository."
        if a != "E"
        else "Open the windmill to visit the Ergodis repository.",
        0,
        window=windows[a],
        map_width=696,
        map_height=552,
    )
    muted(keys(a), regional=True)
    fieldnames(a, local=True)
    for k in keys(a):
        marker(k)
    side()
    tx(42, 779, "‹  All regions", 23, "B", blue)
    link("papers", 42, 750, 187, 42)
    for i, items in enumerate(chunks):
        tab = max(132, max(width(interval(row), "D", 20) for row in chunks) + 26)
        x = 738 - (tab + 10) * (len(chunks) - i)
        rect(x, 745, tab, 46, blue if part == i else white, blue, 1)
        tx(x + tab / 2, 775, interval(items), 20, "D", white if part == i else blue, "c")
        link(chapter(a, i), x, 745, tab, 46)
    q = next(i for i, item in enumerate(questions) if item["area"] == a)
    question = questions[q]
    if set(chunk).intersection(question["refs"]):
        cited = " & ".join(sites[k][1] if k != "ERG" else "E" for k in question["refs"])
        target = "q" + str(q)
        prompt = question["question"]
    else:
        cited, prompt = {
            "AG": ("09", "Why do five ways of gluing fall into a group of three and a group of two?"),
            "AR": ("23", "How small can a field extension be if we want it to fix r independent vectors?"),
            "CL": ("30", "Can we recognize six points from the places their fifteen chords miss?"),
            "FG": (
                "42",
                "If we only know which pairs of points cannot extend a frame together, can we recover the field?",
            ),
        }[a]
        assert nums[cited] in chunk
        target = nums[cited]
    line([(42, 830), (738, 830)], pale, 1)
    tx(42, 874, "A QUESTION FROM  /  " + cited, 18, "D", c)
    y = paragraph(42, 921, prompt, 692, 28, 33, "I", blue)
    assert y < 1059
    link(target, 42, 845, 696, y - 850)
    tx(798, 201, ("PAPERS  /  " + interval(chunk)) if a != "E" else "OPTIMIZATION SOFTWARE", 18, "D", c)
    entries([(sites[k][1] if k != "ERG" else "E", k, headlines[sites[k][1]]) for k in chunk], 223)
    bottom(1 + sequence.index(dest))


# The order is a reading path. Only the cited refs answer a regional question.
journeys = {
    prefix + str(i): item
    for prefix, items in (("r", routes), ("q", questions))
    for i, item in enumerate(items)
}
for item in journeys.values():
    ids = [stop["id"] for stop in item["stops"]]
    assert len(set(ids)) == len(ids) == len(item["legs"]) + 1 >= 2
    assert set(item.get("refs", [])) <= set(ids) <= sites.keys()


def itinerary(item):
    """One continuous cubic path through the actual sites, with tangent arrows."""
    active = [stop["id"] for stop in item["stops"]]
    zoom = viewport[2]
    # Leave the rivers legible. Omit the dotted roads on this reading scale.
    for k, s in sites.items():
        if k not in active:
            town(*xy(k), s[0], 0.56 / zoom, True)
    path = g.beginPath()
    x, y = xy(active[0])
    path.moveTo(x, -y)
    arrows = []
    for leg, next_id in zip(item["legs"], active[1:], strict=True):
        a, b, c, d = leg
        u, v = xy(next_id)
        path.curveTo(a, -b, c, -d, u, -v)
        # Cubic midpoint and tangent at t=1/2.
        mx, my = (x + 3 * a + 3 * c + u) / 8, (y + 3 * b + 3 * d + v) / 8
        dx, dy = c + u - x - a, d + v - y - b
        length = hypot(dx, dy) * zoom
        dx, dy = dx / length, dy / length
        arrows.append(
            [
                (mx + 13 * dx, my + 13 * dy),
                (mx - 10 * dx - 10 * dy, my - 10 * dy + 10 * dx),
                (mx - 5 * dx, my - 5 * dy),
                (mx - 10 * dx + 10 * dy, my - 10 * dy - 10 * dx),
            ]
        )
        x, y = u, v
    paint(path, white, 11 / zoom, None)
    for head in arrows:
        line(head, white, 5 / zoom, white)
    paint(path, red, 5 / zoom, None)
    for head in arrows:
        line(head, red, 1 / zoom, red)

    # Constant printed type and town sizes, independent of the selected window.
    for j, stop in enumerate(item["stops"]):
        k, label, side = stop["id"], stop["label"], stop["side"]
        x, y = xy(k)
        g.saveState()
        g.translate(x, -y)
        g.scale(1 / zoom, 1 / zoom)
        dot(0, 0, 24, land, white, 3)
        town(0, 0, sites[k][0], 1.38)
        w = width(label, "B", 25) + 45
        left, mid = {
            "left": (-w - 30, 0),
            "right": (30, 0),
            "above": (-w / 2, -51),
            "below": (-w / 2, 51),
        }[side]
        dx, dy = stop.get("offset", (0, 0))
        left, mid = left + dx, mid + dy
        dot(left + 17, mid, 17, red, white, 2)
        tx(left + 17, mid + 7, chr(65 + j), 21, "D", white, "c")
        caption(left + 42, mid + 8, label, 25, ink, "l", "B")
        g.restoreState()
        for l, t, w, h in [(-26, -26, 52, 52), (left, mid - 19, w, 38)]:
            link(k, 42 + x + l / zoom, 175 + y + t / zoom, w / zoom, h / zoom)


def journey(i, item, prefix):
    dest = prefix + str(i)
    question = prefix == "q"
    g.bookmarkPage(dest)
    g.addOutlineEntry(item["title"], dest)
    base(
        item["title"],
        "Start at A. Titles and towns open GitHub repositories. Numbers beside titles lead to the paper summaries.",
        2 if question else 1,
        window=item["window"],
        map_width=720,
        map_height=560,
    )
    itinerary(item)
    side()
    items = questions if question else routes
    start = 175
    if question:
        start = paragraph(798, 210, item["question"], 760, 35, 39) + 5
        a = item["area"]
        tx(42, 799, "‹  " + areas[a][0], 23, "B", blue)
        link("field" + a, 42, 760, 320, 54)
        j = (i + 1) % len(items)
        tx(762, 799, "Next   /   " + items[j]["title"] + "  ›", 22, "B", blue, "r")
        link("q" + str(j), 363, 760, 399, 54)
    else:
        end = paragraph(42, 785, item["intro"], 720, 26, 31, "I")
        assert end <= 913, (dest, end)
    rail(items, i, prefix, "QUESTIONS" if question else "OBJECTS", 42, 720, 918)
    stops = item["stops"]
    rows = [(chr(65 + j), stop["id"], stop["text"]) for j, stop in enumerate(stops)]
    entries(rows, start, journey=True, max_size=28 if question else 26)
    bottom(1 + sequence.index(dest))


def build(target):
    global g, R
    hotspots.clear()
    paper_links.clear()
    R = Random(176)
    g = Canvas(str(target), pagesize=landscape(A4), invariant=1, pageCompression=1, lang="en")
    g.setTitle("Our map of mathematics")
    g.setAuthor("Tavis Rudd")
    g.setSubject("A field guide to the papers, mathematical objects and questions")
    g.beginForm("world", 0, -854, 1100, 0)
    g.setLineJoin(1)
    g.setLineCap(1)
    geography()
    g.endForm()
    overview()
    for a in order:
        for part, chunk in enumerate(groups(a)):
            region(a, part, chunk)
    for i, r in enumerate(routes):
        journey(i, r, "r")
    for i, q in enumerate(questions):
        journey(i, q, "q")
    g.save()
    verify(target)


def verify(pdf_path):
    destinations_by_site = set(url.values())
    with pikepdf.open(pdf_path) as doc:
        assert len(doc.pages) == len(sequence)
        pages = {p.objgen: i for i, p in enumerate(doc.pages)}
        for page, key in zip(doc.pages, sequence, strict=True):
            destinations = set()
            external = []
            for a in page.Annots:
                left, bottom, right, top = a.Rect
                assert 0 <= left < right <= page.MediaBox[2] and 0 <= bottom < top <= page.MediaBox[3]
                if "/Dest" in a:
                    destinations.add(sequence[pages[a.Dest[0].objgen]])
                else:
                    dest = str(a.A.URI)
                    assert dest in destinations_by_site or dest in (home, home + "/blob/main/ABSTRACTS.md")
                    external.append(dest)
            assert external == [url[k] for k in paper_links[key]] + [home], key
            assert {"papers", "r0", "q0"} <= destinations
            if key == "papers":
                assert set(external) == destinations_by_site | {home}
                assert {"field" + a for a in areas} <= destinations
            boxes = hotspots[key]
            if key == "papers" or key.startswith("field"):
                expected = sites.keys() if key == "papers" else keys(key.split("-")[0][5:])
                assert [to for to, *_ in boxes if to in sites] == list(expected)
            if key in journeys:
                stops = [stop["id"] for stop in journeys[key]["stops"]]
                assert [to for to, *_ in boxes] == [k for k in stops for _ in range(2)]
                assert Counter(paper_links[key]) == Counter({k: 4 for k in stops})
            for i, (target, x, y, w, h) in enumerate(boxes):
                for other, u, v, r, s in boxes[i + 1 :]:
                    if target != other and min(x + w, u + r) > max(x, u) and min(y + h, v + s) > max(y, v):
                        raise ValueError(f"{key}: overlapping links {target} and {other}")


def export(root):
    """Render the map only once. Each page adds a transparent overlay and link rectangles."""
    (root / "atlas").mkdir(parents=True, exist_ok=True)
    art = root / "docs" / "art"
    art.mkdir(parents=True, exist_ok=True)
    target = root / "atlas" / "atlas.pdf"
    build(target)

    def png(source, page, dest, crop=None):
        command = ["pdftocairo", "-png", "-singlefile", "-f", str(page), "-l", str(page)]
        if crop:
            x, y, w, h = crop
            command += [
                "-transp",
                "-r",
                str(144 / scale),
                "-x",
                str(2 * x),
                "-y",
                str(2 * y),
                "-W",
                str(2 * w),
                "-H",
                str(2 * h),
            ]
        else:
            command += ["-scale-to", "2200"]
        subprocess.run([*command, str(source), str(dest)], check=True)

    png(target, 1, target.with_name("map"))
    png(target, 1, art / "key", (1176, 264, 34, 624))
    # Keep the PDF and the website in register, including curved trail geometry.
    with tempfile.TemporaryDirectory() as tmp, pikepdf.open(target) as doc:
        layers = Path(tmp) / "layers.pdf"
        world = b"/FormXob.world Do"
        prefix = doc.pages[0].Contents.read_bytes().split(world)[0]
        for page in doc.pages:
            data = page.Contents.read_bytes()
            assert data.count(world) == 1
            overlay = data.split(b"% ATLAS OVERLAY")[1].split(b"% END OVERLAY")[0]
            page.Contents = doc.make_stream(prefix + overlay + b" Q Q")
        doc.pages.append(doc.pages[0])
        doc.pages[-1].Contents = doc.make_stream(prefix + world + b" Q Q")
        doc.save(layers)
        for key in views:
            number = sequence.index(key) + 1
            if key in journeys:
                # Crop the finished print window, keeping labels sharp at mobile scale.
                png(target, number, art / key, (42, 175, 720, 560))
            else:
                png(layers, number, art / key, (42, 175, 1100, 854))
        png(layers, len(sequence) + 1, art / "world", (42, 175, 1100, 854))
    papers = {
        k: {
            "title": name[k],
            "url": url[k],
            "area": a,
            "n": n if n != "00" else "E",
            "headline": headlines[n],
            "subject": subjects.get(n),
        }
        for k, (a, n, _, _, s) in sites.items()
    }
    fields = {
        a: {
            "label": areas[a][0],
            "color": areas[a][1],
            "members": keys(a),
            "window": windows[a],
            "range": interval(keys(a)),
        }
        for a in order
    }
    links = {key: hotspots[key] for key in views}
    # The journey crops use their own viewport. Keep the same 1100 × 854
    # fractional link grid as the world map, independent of raster resolution.
    for key, item in journeys.items():
        x0, y0, span = item["window"]
        sx, sy = 1100 / span, 854 / (span * 560 / 720)
        links[key] = [
            [k, round((x - x0) * sx, 2), round((y - y0) * sy, 2), round(w * sx, 2), round(h * sy, 2)]
            for k, x, y, w, h in hotspots[key]
        ]
    assert all(to in papers or to in links for values in links.values() for to, *box in values)
    assert {k for k, *_ in links["papers"] if k in papers} == papers.keys()
    meta = {
        "home": home,
        "fields": fields,
        "papers": papers,
        "routes": routes,
        "questions": questions,
        "links": links,
    }
    (root / "docs" / "data.js").write_text(
        "// Generated from the atlas and the public catalogue.\nconst atlas = "
        + json.dumps(meta, ensure_ascii=False, indent=1)
        + ";\n"
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path, help="output PDF, or output directory with --site")
    cli.add_argument("--site", action="store_true")
    args = cli.parse_args()
    if args.site:
        export(args.destination)
    else:
        build(args.destination)
