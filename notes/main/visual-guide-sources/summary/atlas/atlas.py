# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab==5.1.0","pikepdf==10.18.1"]
# ///
"""A navigable, vector map of the public papers. See Makefile for reproduction.

Modes:
  atlas.py --site DIR      Build PDF, map.png, web art and data.js into DIR.
  atlas.py OUT.pdf         Build only the PDF.
  atlas.py --sync          Add unmapped papers from ABSTRACTS.md/README.md into
                           sites.txt and headlines.json (auto-placing sites),
                           and refresh sync_state.json.
  atlas.py --check-drift   Fast pure-Python check that atlas sources and built
                           docs/data.js match ABSTRACTS.md and README.md.
"""

import argparse
import functools
import hashlib
import itertools
import json
import operator
import re
import subprocess
import sys
import tempfile
import tomllib
from collections import Counter
from math import atan2, cos, degrees, hypot, pi, sin
from pathlib import Path
from random import Random

here = Path(__file__).resolve().parent
repo = here.parents[4]
sys.path.insert(0, str(repo / "papers/scripts"))

import paper_routes
from check_summary import PDF, node_id

pub = repo / "papers/summary"
gh = "https://github.com/tavisrudd/"
home = gh + "math-papers-summary"

# Exact island polygons (before fractal subdivision) and map features, shared by
# the renderer and the --sync auto-placer.
ISLAND_SEEDS = {
    "continent": [
        (61, 308), (131, 313), (185, 270), (173, 222), (196, 145),
        (248, 95), (373, 39), (489, 58), (538, 91), (523, 134),
        (587, 162), (636, 80), (797, 44), (929, 89), (944, 151),
        (1017, 200), (970, 255), (985, 330), (906, 365), (841, 342),
        (820, 367), (936, 379), (992, 456), (967, 510), (863, 539),
        (784, 499), (723, 511), (690, 480), (650, 515), (562, 536),
        (538, 578), (490, 592), (535, 613), (604, 663), (573, 729),
        (433, 758), (321, 744), (256, 692), (288, 601), (176, 597),
        (101, 551), (43, 540), (55, 460), (23, 403), (75, 387),
        (34, 351),
    ],
    "physics": [
        (618, 648), (652, 576), (718, 563), (770, 588), (841, 567),
        (940, 586), (966, 572), (1020, 566), (1066, 572), (1086, 606),
        (1088, 662), (1080, 728), (1064, 770), (1009, 788),
        (909, 800), (779, 778), (722, 744), (668, 736), (624, 704),
    ],
    "approx": [
        (14, 142), (34, 90), (88, 74), (144, 92), (162, 148),
        (166, 208), (146, 256), (84, 268), (24, 244), (12, 194),
    ],
    "grid": [
        (956, 48), (986, 18), (1054, 14), (1088, 46), (1090, 88),
        (1084, 128), (1086, 170), (1086, 210), (1088, 250), (1088, 292),
        (1086, 334), (1066, 358), (1034, 350), (1014, 318), (1014, 282), (1028, 250), (1044, 218), (1046, 196),
        (1040, 170), (1014, 148), (976, 136), (954, 104),
    ],
    "ergodis": [
        (55, 730), (76, 670), (166, 638), (231, 662), (238, 699),
        (273, 760), (231, 802), (157, 812), (101, 792),
    ],
}

# Ridges and woods, which guest markers avoid.
SCENERY = [(232, 270, 118, 58), (584, 318, 120, 58), (326, 70, 76, 40), (786, 690, 88, 42), (82, 455, 60, 24),
           (718, 338, 60, 26), (94, 670, 58, 26), (296, 542, 58, 24), (94, 122, 60, 26)]


def load_areas():
    items = json.loads((here / "areas.json").read_text())
    by_code = {a["code"]: a for a in items}
    by_heading = {a["heading"]: a["code"] for a in items if a["heading"]}
    return items, by_code, by_heading


def parse_catalogue(by_heading):
    inventory = tomllib.loads((repo / "papers/repositories.toml").read_text())
    repositories = {r["name"] for r in inventory["repository"]}
    abstracts = (pub / "ABSTRACTS.md").read_text()
    counts = Counter(r for r, f in PDF.findall(abstracts))

    url = {"ERG": gh + "ergodis"}
    name = {"ERG": "Ergodis"}
    area_of = {"ERG": "E"}
    abstract_hashes = {}
    missing_headings = []

    for section in abstracts.split("\n## ")[1:]:
        heading = section.splitlines()[0].strip()
        area_code = by_heading.get(heading)
        if area_code is None:
            missing_headings.append(heading)
            continue
        for entry in re.split(r"(?m)(?=^####? )", section)[1:]:
            r, f = PDF.findall(entry)[0]
            k = node_id(r, f, counts)
            assert r in repositories, r
            url[k] = gh + r
            title = entry.splitlines()[0].lstrip("# ").removesuffix(" *(companion)*")
            if k == "cubic_theta_notes":
                title += " (Working Notes)"
            name[k] = title
            area_of[k] = area_code
            abs_match = re.search(r"> \*\*Abstract\.\*\* (.+)", entry)
            abs_text = abs_match.group(1).strip() if abs_match else ""
            abstract_hashes[k] = hashlib.sha256(abs_text.encode("utf-8")).hexdigest()[:12]

    papers = paper_routes.catalogue(abstracts)
    also = {
        node_id(*PDF.search(papers[alias][2]).groups(), counts): [by_heading[field] for field in fields]
        for alias, fields in paper_routes.cross_listings(papers).items()
        if not missing_headings
    }

    readme = (pub / "README.md").read_text()
    readme_summaries = {}
    for line in readme.splitlines():
        if line.startswith("| **"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            summary = cols[1] if len(cols) > 1 else ""
            for r, f in PDF.findall(line):
                k = node_id(r, f, counts)
                readme_summaries[k] = summary

    mermaid_edges = []
    charts = re.findall(r"(?ms)^```mermaid\n(.*?)^```", readme)
    if charts:
        for line in charts[0].splitlines():
            line = line.strip()
            if "-->" in line or ".->" in line:
                parts = re.split(r"\s+(?:-->|-\. .+? \.->)\s+", line)
                for u, v in zip(parts, parts[1:]):
                    mermaid_edges.append((u, v))

    return {
        "url": url,
        "name": name,
        "area_of": area_of,
        "also": also,
        "abstract_hashes": abstract_hashes,
        "readme_summaries": readme_summaries,
        "mermaid_edges": mermaid_edges,
        "missing_headings": missing_headings,
    }


def web_urls():
    """Map node IDs to paper pages relative to docs/, using the permanent aliases."""
    abstracts = (pub / "ABSTRACTS.md").read_text()
    counts = Counter(r for r, f in PDF.findall(abstracts))
    urls = {
        node_id(*PDF.search(pdf).groups(), counts): f"../paper/{alias}/"
        for alias, (_, _, pdf) in paper_routes.catalogue(abstracts).items()
    }
    return urls | {"ERG": "../ergodis/"}


def load_sites():
    sites = {}
    side_override = {}
    for line in (here / "sites.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        info, k = line.split(" | ")
        parts = info.split(" ", 4)
        field, num, x, y, short = parts[0], parts[1], int(parts[2]), int(parts[3]), parts[4]
        if short.endswith(" @l"):
            side_override[k] = "l"
            short = short[:-3]
        elif short.endswith(" @r"):
            side_override[k] = "r"
            short = short[:-3]
        sites[k] = (field, num, x, y, short)
    return sites, side_override


def clean_headline(raw):
    """Turn a README table summary into crisp, STIX-safe plain-text prose."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw)
    text = text.replace("`", "")
    # Basic TeX cleanup for auto-seeded headlines.
    replacements = [
        (r"\widetilde{O}", "Õ"),
        (r"\mathcal{O}", "O"),
        (r"\mathrm{poly}", "poly"),
        (r"\log", "log"),
        (r"\le", "≤"),
        (r"\ge", "≥"),
        (r"\cdot", "·"),
        (r"\times", "×"),
        (r"\lfloor", "floor("),
        (r"\rfloor", ")"),
        (r"\,", " "),
        (r"~", " "),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    text = re.sub(r"\$([^$]+)\$", r"\1", text)
    text = re.sub(r"\\([a-zA-Z]+)", r"\1", text)
    text = re.sub(r"[{}]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    if text and text[-1] not in ".!?":
        text += "."
    return text


def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if ((y1 > py) != (y2 > py)) and (px < (x2 - x1) * (py - y1) / (y2 - y1) + x1):
            inside = not inside
    return inside


def dist_to_poly_edges(px, py, poly):
    best = 1e9
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        l2 = dx * dx + dy * dy
        t = 0.0 if l2 == 0 else max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / l2))
        d = hypot(px - (x1 + t * dx), py - (y1 + t * dy))
        if d < best:
            best = d
    return best


def auto_place_site(k, area_cfg, existing_sites, mermaid_edges):
    """Pick a clean inland (x, y) inside the area's island and bounds."""
    poly = ISLAND_SEEDS[area_cfg["island"]]
    x0, y0, x1, y1 = area_cfg["bounds"]
    lx, ly = area_cfg["label_pos"]
    neighbors = [
        existing_sites[other][2:4]
        for u, v in mermaid_edges
        for other in ([v] if u == k else [u] if v == k else [])
        if other in existing_sites and existing_sites[other][0] == area_cfg["code"]
    ]
    all_pts = [s[2:4] for s in existing_sites.values()]
    best_score = -1e9
    best_pt = None
    for x in range(x0, x1 + 1, 6):
        for y in range(y0, y1 + 1, 6):
            if not point_in_poly(x, y, poly):
                continue
            shore = dist_to_poly_edges(x, y, poly)
            if shore < 20:
                continue
            # Keep clear of region curved title.
            if abs(y - ly) < 28 and abs(x - lx) < 105:
                continue
            min_site = min((hypot(x - ox, y - oy) for ox, oy in all_pts), default=200)
            if min_site < 38:
                continue
            score = min(min_site, 85) * 2.0 + min(shore, 40) * 0.6
            if neighbors:
                avg_n = sum(hypot(x - nx, y - ny) for nx, ny in neighbors) / len(neighbors)
                score -= abs(avg_n - 68) * 1.1
            if score > best_score:
                best_score = score
                best_pt = (x, y)
    if best_pt is None:
        raise RuntimeError(f"Could not auto-place {k} in area {area_cfg['code']}")
    return best_pt


def sync_sources():
    """Auto-add unmapped ABSTRACTS.md papers into sites.txt and headlines.json."""
    area_list, by_code, by_heading = load_areas()
    cat = parse_catalogue(by_heading)
    if cat["missing_headings"]:
        print("ERROR: Unmapped ABSTRACTS.md area headings — add them to areas.json first:", file=sys.stderr)
        for h in cat["missing_headings"]:
            print(f"  - {h}", file=sys.stderr)
        return 1

    sites, _ = load_sites()
    headlines = json.loads((here / "headlines.json").read_text())
    state_path = here / "sync_state.json"
    old_state = json.loads(state_path.read_text()) if state_path.exists() else {}

    # Check for removed papers.
    removed = [k for k in sites if k not in cat["url"]]
    if removed:
        print(f"ERROR: sites.txt has papers absent from ABSTRACTS.md: {removed}", file=sys.stderr)
        return 1

    added = []
    max_num = max(int(v[1]) for v in sites.values())
    lines = (here / "sites.txt").read_text().splitlines()
    # Insert new sites right before ERG (00) so ERG remains last.
    erg_idx = next((i for i, l in enumerate(lines) if l.endswith("| ERG")), len(lines))

    for k in cat["url"]:
        if k in sites:
            continue
        max_num += 1
        num = str(max_num).zfill(2)
        area_code = cat["area_of"][k]
        x, y = auto_place_site(k, by_code[area_code], sites, cat["mermaid_edges"])
        short = " ".join(cat["name"][k].split()[:3])
        sites[k] = (area_code, num, x, y, short)
        lines.insert(erg_idx, f"{area_code} {num} {x} {y} {short} | {k}")
        erg_idx += 1
        headlines[k] = clean_headline(cat["readme_summaries"].get(k, cat["name"][k]))
        added.append((num, area_code, k, x, y))

    if added:
        (here / "sites.txt").write_text("\n".join(lines) + "\n")
        (here / "headlines.json").write_text(json.dumps(headlines, ensure_ascii=False, indent=2) + "\n")
        print(f"Synced {len(added)} new paper(s) into sites.txt and headlines.json:")
        for num, area_code, k, x, y in added:
            print(f"  + {area_code} {num} ({x}, {y}) {k}  [AUTO-SEEDED headline]")
    else:
        print("All ABSTRACTS.md papers are already in sites.txt and headlines.json.")

    changed = [
        k for k, h in cat["abstract_hashes"].items()
        if k in old_state and old_state[k] != h
    ]
    if changed:
        print(f"NOTE: {len(changed)} existing paper abstract(s) changed since last sync — review headlines/journeys:")
        for k in changed:
            print(f"  ~ {k}")

    state_path.write_text(json.dumps(cat["abstract_hashes"], indent=2, sort_keys=True) + "\n")
    return 0


def check_drift():
    """Fast pure-Python drift check between ABSTRACTS.md, atlas sources and docs/data.js."""
    area_list, by_code, by_heading = load_areas()
    cat = parse_catalogue(by_heading)
    errors = []
    if cat["missing_headings"]:
        errors.append(f"unmapped ABSTRACTS.md area headings: {cat['missing_headings']}")

    sites, _ = load_sites()
    headlines = json.loads((here / "headlines.json").read_text())

    missing = sorted(set(cat["url"]) - set(sites))
    extra = sorted(set(sites) - set(cat["url"]))
    if missing:
        errors.append(f"atlas sites.txt missing {len(missing)} paper(s): {', '.join(missing[:8])}")
    if extra:
        errors.append(f"atlas sites.txt has unexpected paper(s): {', '.join(extra[:8])}")

    for k, s in sites.items():
        if k in cat["area_of"] and s[0] != cat["area_of"][k]:
            errors.append(f"area mismatch for {k}: sites.txt={s[0]} vs ABSTRACTS.md={cat['area_of'][k]}")

    hl_diff = set(headlines) ^ set(sites)
    if hl_diff:
        errors.append(f"headlines.json key mismatch: {sorted(hl_diff)[:8]}")

    data_js = pub / "docs" / "data.js"
    if not data_js.is_file():
        errors.append("missing built papers/summary/docs/data.js")
    else:
        raw = data_js.read_text()
        json_text = raw.split("const atlas = ", 1)[1].rstrip().rstrip(";")
        built = json.loads(json_text)
        built_papers = built.get("papers", {})
        if set(built_papers) != set(sites):
            errors.append(
                f"docs/data.js stale ({len(built_papers)} built vs {len(sites)} in sites.txt) — run `make update`"
            )
        else:
            for k, p in built_papers.items():
                if p.get("title") != cat["name"].get(k) or p.get("headline") != headlines.get(k) or p.get("area") != sites[k][0]:
                    errors.append(f"docs/data.js title, headline or region stale for {k} — run `make update`")
                    break
                if p.get("also", []) != cat["also"].get(k, []):
                    errors.append(f"docs/data.js guest regions stale for {k} — run `make update`")
                    break

    state_path = here / "sync_state.json"
    if state_path.exists():
        old_state = json.loads(state_path.read_text())
        changed = [k for k, h in cat["abstract_hashes"].items() if k in old_state and old_state[k] != h]
        if changed:
            print(f"NOTICE: {len(changed)} abstract(s) changed since last sync: {', '.join(changed)}")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        print("Fix with: make -C notes/main/visual-guide-sources/summary/atlas sync", file=sys.stderr)
        return 1
    print(f"ATLAS DRIFT CHECK PASS ({len(sites) - 1} papers + Ergodis across {len(area_list)} regions)")
    return 0


def run_render(destination, is_site):
    import pikepdf
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.utils import simpleSplit
    from reportlab.pdfbase import pdfmetrics as fonts
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen.canvas import Canvas

    area_list, by_code, by_heading = load_areas()
    cat = parse_catalogue(by_heading)
    assert not cat["missing_headings"], f"Unmapped area headings: {cat['missing_headings']}"

    url = cat["url"]
    name = cat["name"]
    area_of = cat["area_of"]
    mermaid_edges = cat["mermaid_edges"]

    sites, side_override = load_sites()
    assert set(sites) == set(url), set(sites) ^ set(url)
    for k, s in sites.items():
        assert s[0] == area_of[k], (k, s[0], area_of[k])

    nums = {v[1]: k for k, v in sites.items()}
    assert sorted(map(int, nums)) == list(range(len(sites)))

    headlines = json.loads((here / "headlines.json").read_text())
    assert set(headlines) == set(sites), set(headlines) ^ set(sites)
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
        base_dir = Path(subprocess.check_output(["fc-match", family, "-f", "%{file}"], text=True)).parents[1]
        style = {"F": "Bold", "B": "SemiBold", "D": "SemiBold", "I": "Italic"}.get(face, "Regular")
        fonts.registerFont(
            TTFont(face, str(base_dir / "truetype" / (family.replace(" ", "") + "-" + style + ".ttf")))
        )

    blue = "#254C87"
    red = "#AD3D28"
    ink = "#282820"
    grey = "#514F45"
    pale = "#DFE5E3"
    water = "#EAF3F5"
    land = "#FCF7E9"
    white = "#FFFFFF"

    order = [a["code"] for a in area_list]
    areas = {a["code"]: (a["label"], a["color"], a["label_pos"][0], a["label_pos"][1]) for a in area_list}
    windows = {a["code"]: tuple(a["window"]) for a in area_list}

    W = 1600
    scale = landscape(A4)[0] / W
    H = landscape(A4)[1] / scale

    def keys(a):
        return [k for k, v in sites.items() if v[0] == a]

    # Papers cross-listed in a region, whose home is elsewhere.
    guests = {
        a: sorted((k for k, others in cat["also"].items() if a in others), key=lambda k: sites[k][1]) for a in order
    }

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

    def width(t, f, z):
        return fonts.stringWidth(t, f, z)

    def col(c):
        return HexColor(c)

    def groups(a):
        items = keys(a)
        n = len(items)
        pages = by_code[a].get("pages") or max(1, (n + 5) // 6)
        base_sz, rem = divmod(n, pages)
        out, idx = [], 0
        for p in range(pages):
            sz = base_sz + (1 if p < rem else 0)
            out.append(items[idx : idx + sz])
            idx += sz
        return out

    def chapter(a, i):
        if i == 0:
            return "field" + a
        if i == 1:
            return "field" + a + "-continued"
        return f"field{a}-part-{i + 1}"

    views = (
        ["papers"]
        + ["field" + a for a in order]
        + ["r" + str(i) for i in range(len(routes))]
        + ["q" + str(i) for i in range(len(questions))]
    )
    sequence = (
        ["papers"] + [chapter(a, i) for a in order for i in range(len(groups(a)))] + views[1 + len(order) :]
    )

    journeys = {
        prefix + str(i): item
        for prefix, items in (("r", routes), ("q", questions))
        for i, item in enumerate(items)
    }
    for item in journeys.values():
        ids = [stop["id"] for stop in item["stops"]]
        assert len(set(ids)) == len(ids) == len(item["legs"]) + 1 >= 2
        assert set(item.get("refs", [])) <= set(ids) <= sites.keys()

    # Precompute non-overlapping label placement (dx, dy) for every site.
    field_boxes = []
    for a in area_list:
        title = a["map_label"]
        lx, ly = a["label_pos"]
        z = a["lettering"][0]
        fw = width(title, "T", z) + len(title)
        field_boxes.append((lx - fw / 2, ly - z, fw, z + 6))

    def boxes_overlap(b1, b2, pad=0.0):
        x, y, w, h = b1
        u, v, r, s = b2
        return min(x + w + pad, u + r) > max(x - pad, u) and min(y + h + pad, v + s) > max(y - pad, v)

    def site_link_box(k, dx):
        _a, n, x, y, _s = sites[k]
        t = "Ergodis" if n == "00" else ""
        span = 34 + (width(t, "I", 16) + 3 if t else 0)
        bx = x - (15 if dx > 0 else span)
        by = y - 16
        return (bx, by, span + 15, 30)

    def compute_placements():
        placed = {}
        used_boxes = []
        town_boxes = {k: (x - 13, y - 14, 26, 26) for k, (_a, _n, x, y, _s) in sites.items()}
        # Place sites deterministically.
        for k in sites:
            a, n, x, y, _s = sites[k]
            if n == "00":
                placed[k] = (14, 5, "Ergodis")
                used_boxes.append((k, site_link_box(k, 14)))
                continue
            wx, wy, wspan = windows[a]
            wh = wspan * 552 / 696
            forced = side_override.get(k)
            if forced == "l":
                candidates = [(-14, 5), (-15, 3), (-15, 7)]
            elif forced == "r":
                candidates = [(14, 5), (15, 3), (15, 7)]
            else:
                candidates = [(14, 5), (-14, 5)]
            best = None
            best_cost = 1e9
            for dx, dy in candidates:
                box = site_link_box(k, dx)
                bx, by, bw, bh = box
                cost = 0.0
                # Stay inside full map and regional viewport.
                if bx < 2 or bx + bw > 1098 or by < 2 or by + bh > 852:
                    cost += 10000
                if bx < wx + 2 or bx + bw > wx + wspan - 2 or by < wy + 2 or by + bh > wy + wh - 2:
                    cost += 5000
                for ok, obox in used_boxes:
                    if boxes_overlap(box, obox, pad=1.0):
                        cost += 20000
                for fb in field_boxes:
                    if boxes_overlap(box, fb, pad=1.0):
                        cost += 20000
                for ok, tbox in town_boxes.items():
                    if ok != k and boxes_overlap(box, tbox, pad=2.0):
                        cost += 500
                # Mild preference for pointing away from crowded neighbors.
                label_cx = x + (22 if dx > 0 else -22)
                for ok, (_oa, _on, ox, oy, _os) in sites.items():
                    if ok != k:
                        d = hypot(label_cx - ox, y - oy)
                        if d < 50:
                            cost += (50 - d) * 2.0
                if cost < best_cost:
                    best_cost = cost
                    best = (dx, dy, "")
            placed[k] = best
            used_boxes.append((k, site_link_box(k, best[0])))
        return placed

    placement = compute_placements()

    # Intra-area dotted roads derived directly from README.md's Mermaid graph.
    intra_roads = []
    seen_edges = set()
    for u, v in mermaid_edges:
        if u in sites and v in sites and sites[u][0] == sites[v][0]:
            pair = tuple(sorted((u, v)))
            if pair not in seen_edges:
                seen_edges.add(pair)
                intra_roads.append((u, v))

    def road(u, v):
        (x, y), (s, t) = xy(u), xy(v)
        return (
            (x, y),
            (x * 0.74 + s * 0.26, y * 0.6 + t * 0.4 + 8),
            (x * 0.29 + s * 0.71, y * 0.4 + t * 0.6 - 7),
            (s, t),
        )

    def place_guests():
        """Put each guest on clear ground beside the home sites of its region."""
        busy = [site_link_box(k, placement[k][0]) for k in sites] + field_boxes + SCENERY
        for pair in intra_roads:
            p = road(*pair)
            for i in range(41):
                s = i / 40
                w = ((1 - s) ** 3, 3 * s * (1 - s) ** 2, 3 * s * s * (1 - s), s**3)
                busy.append((*(sum(c * q[j] for c, q in zip(w, p)) for j in (0, 1)), 1, 1))
        spots = {}
        for a in order:
            cfg = by_code[a]
            x0, y0, x1, y1 = cfg["bounds"]
            wx, wy, span = windows[a]
            poly = ISLAND_SEEDS[cfg["island"]]
            home = [xy(k) for k in keys(a)]
            cx, cy = (sum(c) / len(home) for c in zip(*home))
            last = None
            for k in guests[a]:
                best = None
                for x in range(x0, x1 + 1, 3):
                    for y in range(y0, y1 + 1, 3):
                        box = (x - 8, y - 10, 32, 20)
                        middle = (x + 8, y)
                        if not point_in_poly(*middle, poly) or dist_to_poly_edges(*middle, poly) < 19:
                            continue
                        if not (wx + 2 < box[0] and box[0] + 34 < wx + span and wy + 2 < box[1]):
                            continue
                        if box[1] + 22 > wy + span * 552 / 696 or any(boxes_overlap(box, b, 3) for b in busy):
                            continue
                        if min(sites, key=lambda q: hypot(x - sites[q][2], y - sites[q][3])) not in keys(a):
                            continue
                        cost = hypot(x - cx, y - cy) + (hypot(x - last[0], y - last[1]) * 1.5 if last else 0)
                        if best is None or cost < best[0]:
                            best = (cost, x, y, box)
                assert best, f"No room for guest {k} in {a}"
                last = best[1:3]
                spots[a, k] = last
                busy.append(best[3])
        return spots

    guest_spots = place_guests()

    hotspots = {}
    paper_links = {}
    viewport = None
    g = None
    R = None

    # Dynamic Map Key vertical rhythm.
    key_step = min(78, int(680 / len(order)))
    key_y0 = 286 if len(order) > 10 else 296 if len(order) > 8 else 305
    key_crop_top = key_y0 - 32
    key_crop_height = len(order) * key_step

    def tx(x, y, t, z=20, f="T", c=ink, anchor="l", rot=0):
        if "ₙ" in t:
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

    def line(points, c=ink, w=1, fill=None, dash=None):
        p = g.beginPath()
        p.moveTo(points[0][0], -points[0][1])
        for x, y in points[1:]:
            p.lineTo(x, -y)
        if fill:
            p.close()
        paint(p, c, w, fill, dash)

    def rect(x, y, w, h, c=None, b=None, lw=1):
        line([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], b, lw, c)

    def dot(x, y, r, c=ink, edge=None, w=1):
        p = g.beginPath()
        p.circle(x, -y, r)
        paint(p, edge, w, c)

    def curve(a, b, c_pt, d, color=ink, w=1, dash=None):
        p = g.beginPath()
        p.moveTo(a[0], -a[1])
        p.curveTo(b[0], -b[1], c_pt[0], -c_pt[1], d[0], -d[1])
        paint(p, color, w, None, dash)

    def paragraph(x, y, s, length, z=22, lead=26, f="T", c=ink):
        for t in simpleSplit(s, f, z, length):
            assert width(t, f, z) <= length + 1, t
            tx(x, y, t, z, f, c)
            y += lead
        return y

    def link(to, x, y, w, h):
        if viewport:
            left, top, magnification, mw, mh = viewport
            x -= 42
            y -= 175
            assert 0 <= x < x + w <= 1100 and 0 <= y < y + h <= 854, (to, x, y, w, h)
            page = sequence[g.getPageNumber() - 1]
            hotspots.setdefault(page, []).append([to, round(x, 1), round(y, 1), round(w, 1), round(h, 1)])
            x, y = 42 + (x - left) * magnification, 175 + (y - top) * magnification
            w, h = w * magnification, h * magnification
            assert 41.99 <= x and x + w <= 42.01 + mw and 174.99 <= y and y + h <= 175.01 + mh, (page, to, x, y, w, h)
        box = (x * scale, (H - y - h) * scale, (x + w) * scale, (H - y) * scale)
        if to in sites:
            paper_links.setdefault(sequence[g.getPageNumber() - 1], []).append(to)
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
            for side_dir in (-1, 1):
                base_pt = polar(x, y, 3.2, angle + side_dir * pi / 2)
                line([(x, y), tip, base_pt], tint, 0.65, water if side_dir == 1 else tint)
        tx(x, y - 35, "N", 13, "T", tint, "c")

    def coast(vertices, rng, rough=0.285):
        def split(a, b):
            x, y = a
            u, v = b
            dx, dy = u - x, v - y
            if hypot(dx, dy) < 6:
                return [a]
            j = rng.uniform(-rough, rough)
            m = ((x + u) / 2 - j * dy, (y + v) / 2 + j * dx)
            return split(a, m) + split(m, b)

        return functools.reduce(
            operator.iadd, (split(a, b) for a, b in zip(vertices, vertices[1:] + vertices[:1])), []
        )

    def island_coast(name, mainland):
        """Each island has its own stream, so reshaping one leaves the others alone."""
        for n in range(400):
            shape = coast(ISLAND_SEEDS[name], Random(f"{name}{n}"))
            if all(
                7 < x < 1093 and 7 < y < 847 and min(hypot(x - u, y - v) for u, v in mainland) > 9
                for x, y in shape
            ):
                return shape
        raise ValueError(f"The {name} island has no clear water")

    def isle(points, small=False, shape=None):
        shape = shape or coast(points, R)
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
        clip = g.beginPath()
        clip.moveTo(shore[0][0], -shore[0][1])
        for x, y in shore[1:]:
            clip.lineTo(x, -y)
        clip.close()
        g.saveState()
        g.clipPath(clip, stroke=0, fill=0)

        def channel(points, upstream, downstream):
            controls = [points[0], *points, points[-1]]
            for i, (a, b, c_pt, d) in enumerate(zip(controls, controls[1:], controls[2:], controls[3:])):
                start = tuple(b[j] + (c_pt[j] - a[j]) / 6 for j in [0, 1])
                end = tuple(c_pt[j] - (d[j] - b[j]) / 6 for j in [0, 1])
                w = upstream + (downstream - upstream) * (i + 0.5) / (len(points) - 1)
                curve(b, start, end, c_pt, "#C2D9D7", w)

        for course, creeks in basins:
            u, v = course[-1]
            mouth = min(shore, key=lambda pt_xy: hypot(pt_xy[0] - u, pt_xy[1] - v))
            assert hypot(mouth[0] - u, mouth[1] - v) < 12, (u, v, mouth)
            channel([*course[:-1], mouth], 0.48, 1.34)
            for junction, brook in creeks:
                channel([*brook, course[junction]], 0.36, 0.86)
        g.restoreState()

    def geography():
        rect(0, 0, 1100, 854, water)
        continent = isle(ISLAND_SEEDS["continent"])
        islands = {
            k: isle(ISLAND_SEEDS[k], shape=island_coast(k, continent))
            for k in ("physics", "ergodis", "approx", "grid")
        }
        physics, approx = islands["physics"], islands["approx"]
        for x, y, r in [(299, 784, 12), (590, 95, 9), (602, 748, 7), (1034, 396, 8), (18, 286, 6)]:
            isle([polar(x, y, r * R.uniform(0.7, 1.25), j * pi / 5) for j in range(10)], True)
        rivers(
            continent,
            [
                (
                    [
                        (376, 94), (388, 102), (392, 112), (405, 117), (417, 113),
                        (425, 117), (434, 116), (454, 128), (472, 127), (477, 131),
                        (490, 129), (502, 134), (511, 131), (523, 134),
                    ],
                    [(3, [(357, 99), (360, 109), (370, 111), (381, 119)]), (8, [(457, 117), (466, 119)])],
                ),
                (
                    [
                        (277, 312), (265, 317), (259, 324), (245, 321), (233, 327),
                        (223, 322), (215, 325), (201, 315), (187, 318), (169, 311),
                        (162, 305), (148, 303),
                    ],
                    [(4, [(254, 304), (242, 310), (241, 316)]), (8, [(219, 338), (207, 332), (196, 331)])],
                ),
                (
                    [
                        (305, 322), (308, 336), (302, 343), (306, 353), (298, 369),
                        (306, 381), (302, 398), (306, 403), (300, 418), (306, 434),
                        (294, 439), (290, 451), (297, 460), (286, 477), (291, 487),
                        (286, 492), (292, 505), (286, 519), (294, 538), (287, 551),
                        (295, 561), (297, 570), (292, 578), (292, 584), (287, 589),
                        (288, 601),
                    ],
                    [
                        (4, [(282, 319), (278, 331), (286, 339), (286, 358)]),
                        (11, [(336, 410), (332, 422), (321, 439), (305, 446)]),
                    ],
                ),
                (
                    [
                        (671, 347), (682, 351), (696, 344), (708, 346), (717, 337),
                        (735, 342), (747, 333), (759, 334), (768, 342), (783, 340),
                        (795, 351), (808, 351), (820, 367),
                    ],
                    [(2, [(657, 357), (668, 363), (680, 360)]), (5, [(684, 329), (702, 327), (715, 332)])],
                ),
                (
                    [
                        (626, 370), (639, 378), (655, 375), (672, 388), (685, 388),
                        (690, 398), (704, 406), (705, 419), (717, 430), (708, 444),
                        (713, 452), (706, 460), (698, 465), (695, 473), (690, 480),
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
                        (823, 701), (813, 689), (802, 688), (794, 679), (777, 680),
                        (771, 674), (754, 672), (739, 659), (727, 661), (712, 650),
                        (702, 654), (683, 648), (665, 644), (638, 646), (620, 648),
                    ],
                    [(4, [(805, 705), (791, 702), (788, 693)]), (9, [(733, 638), (719, 641)])],
                ),
            ],
        )
        rivers(
            approx,
            [
                (
                    [(106, 154), (96, 158), (82, 154), (66, 156), (52, 150), (36, 150), (20, 146)],
                    [(3, [(78, 166), (72, 160)])],
                ),
            ],
        )
        ridge(255, 304, 4, 18, 6, 23)
        ridge(611, 366, 4, 20, -6, 28)
        ridge(346, 97, 3, 17, -2, 19)
        ridge(810, 720, 3, 17, -4, 21)
        woods(112, 474, 6)
        woods(748, 358, 5)
        woods(122, 690, 8)
        woods(325, 560, 4)
        woods(124, 142, 4)
        compass(1046, 486)

    def roads(active=None):
        for u, v in intra_roads:
            color = "#B59A77" if active is None or (u in active and v in active) else "#EBE4D5"
            curve(*road(u, v), color, 1.1, [2, 3.2])

    def base(title, subtitle, section, *, window=(0, 0, 1100), map_width=1100, map_height=854):
        nonlocal viewport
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

    def town(x, y, a, sc=1, quiet=False):
        c = areas[a][1] if not quiet else "#EDE6D7"
        stroke = "#343127" if not quiet else "#E2DCCB"
        g.saveState()
        g.translate(x, -y)
        g.scale(sc, sc)

        def draw(p, fill=None, w=1.15):
            line(p, stroke, w, fill)

        def wall(wx, wy, w, h):
            rect(wx, wy, w, h, land, stroke, 1.2)
            for v in range(2, int(h), 3):
                line([(wx + w - 3, wy + v + 1), (wx + w, wy + v - 1)], stroke, 0.68)
            rect(wx + w * 0.36, wy + h * 0.55, w * 0.23, h * 0.45, stroke)
            line([(wx + 2.5, wy + 2), (wx + 2.5, wy + 4)], stroke, 1)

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
                    (-9, -5), (-9, -11), (-5, -11), (-5, -8), (-2, -8), (-2, -11),
                    (2, -11), (2, -8), (5, -8), (5, -11), (9, -11), (9, -5),
                ],
                c,
            )
            draw([(0, -11), (0, -20), (10, -18), (0, -15)], c)
        elif a == "DN":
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
        elif a == "GT":
            # Gatehouse whose two pillars are joined by crossing strands.
            for u in [-10, 6]:
                rect(u, -6, 4, 15, land, stroke, 1.15)
            for u in [-6, 6]:
                curve((u, 9), (u, 3), (-u, 0), (-u, -6), stroke, 1.3)
            draw([(-13, -6), (-9, -12), (9, -12), (13, -6)], c)
            draw([(-6, -12), (0, -17), (6, -12)], c)
        elif a == "RW":
            # Stepped stone bridge-house and compass beacon.
            draw([(-12, 9), (-12, -1), (12, -1), (12, 9)], land)
            draw([(-5, 9), (-5, 3), (-2, 1), (2, 1), (5, 3), (5, 9)], water if not quiet else land)
            wall(-5, -10, 10, 9)
            draw([(-7, -10), (0, -18), (7, -10)], c)
            line([(0, -18), (0, -22)], stroke, 1.0)
            line([(-3, -20), (3, -20)], stroke, 0.9)
        elif a == "AS":
            # Colonnaded rotunda with saucer dome and lantern finial.
            draw([(-11, 9), (-11, -1), (11, -1), (11, 9)], land)
            for u in [-8, -3, 3, 8]:
                line([(u, 0), (u, 9)], stroke, 1.15)
            draw([(-12, -1), (-9, -7), (-4, -10), (4, -10), (9, -7), (12, -1)], c)
            draw([(-3, -10), (-3, -14), (3, -14), (3, -10)], land)
            draw([(-4, -14), (0, -18), (4, -14)], c)
        elif a == "GR":
            # Coffered grid-pavilion with stepped attic roof and 3x2 bay lattice.
            draw([(-11, 9), (-11, -4), (11, -4), (11, 9)], land)
            for u in [-4, 4]:
                line([(u, -4), (u, 9)], stroke, 1.05)
            line([(-11, 2.5), (11, 2.5)], stroke, 1.05)
            draw([(-12, -4), (-12, -8), (-7, -8), (-7, -12), (7, -12), (7, -8), (12, -8), (12, -4)], c)
            draw([(-4, -12), (0, -16), (4, -12)], c)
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

    def caption(x, y, t, z=16, c=ink, side_align="l", f="I"):
        x -= width(t, f, z) if side_align == "r" else 0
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

    def marker(k):
        a, n, x, y, _abbr = sites[k]
        town(x, y, a, 0.87)
        dx, dy, t = placement[k]
        if n != "00":
            t = ""
        align = "l" if dx > 0 else "r"
        nx = x + dx
        caption(nx, y + dy, n if n != "00" else "E", 16, areas[a][1], align, "B")
        if t:
            caption(nx + (21 if dx > 0 else -21), y + dy, t, 16, ink, align)
        span = 34 + (width(t, "I", 16) + 3 if t else 0)
        link(k, 42 + x - (15 if dx > 0 else span), 175 + y - 16, span + 15, 30)

    def guest_marker(a, k):
        """An open ring with the paper's own number, in its home colour."""
        x, y = guest_spots[a, k]
        c = areas[sites[k][0]][1]
        dot(x, y, 4.4, white, c, 1.4)
        caption(x + 8, y + 4, sites[k][1], 13.5, c, "l", "T")
        link(k, 42 + x - 8, 175 + y - 10, 32, 20)

    def lettering(x, y, t, z, arc=0, rot=0, f="B", c=red, tracking=1, halo=land):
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
        for a_cfg in area_list:
            a = a_cfg["code"]
            if local and a != focus:
                continue
            t = a_cfg["map_label"]
            z, arc, theta = a_cfg["lettering"]
            x, y = a_cfg["label_pos"]
            colour = "#933126" if focus is None or a == focus else "#AC8474"
            lettering(x, y, t, z, arc, theta, "F" if a == focus else "T", colour, 1.2)

    def fieldlinks():
        for a_cfg in area_list:
            a = a_cfg["code"]
            t = a_cfg["map_label"]
            z = a_cfg["lettering"][0]
            x, y = a_cfg["label_pos"]
            w = width(t, "T", z) + len(t)
            link("field" + a, 42 + x - w / 2, 175 + y - z, w, z + 6)

    def muted(active=(), regional=False):
        roads(set(active) if regional else set())
        for k, s in sites.items():
            if k not in active:
                x, y = xy(k)
                town(x, y, s[0], 0.57, True)

    def side():
        nonlocal viewport
        viewport = None
        g.addLiteral("% END OVERLAY")
        g.restoreState()
        g.saveState()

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
        for a, k in guest_spots:
            guest_marker(a, k)
        fieldlinks()
        side()
        tx(1180, 204, "MAP KEY", 19, "D", blue)
        tx(1180, 248, "Where we’ve been", 35, "T")
        y = key_y0
        compact = len(order) > 8
        for a_cfg in area_list:
            a = a_cfg["code"]
            label, c = a_cfg["label"], a_cfg["color"]
            # The monospaced commas already leave room; spaces would crowd the label.
            numbers = interval(keys(a)).replace(", ", ",")
            line([(1180, y - (24 if compact else 30)), (1558, y - (24 if compact else 30))], pale)
            town(1193, y - 1, a, 0.78 if len(order) > 10 else 0.80 if compact else 0.92)
            num_z = 12.5 if len(order) > 10 else 14 if compact else 16
            lbl_z = 18 if len(order) > 10 else 18.5 if compact else 21
            sub_z = 16.5 if len(order) > 10 else 17.5 if compact else 20
            if len(order) > 10:
                tx(1216, y, label, lbl_z, "B", c)
                tx(1558, y, numbers, num_z, "D", c, "r")
                assert 1216 + width(label, "B", lbl_z) + 8 < 1558 - width(numbers, "D", num_z), (a, label, numbers)
            else:
                tx(1216, y, numbers, num_z, "D", c)
                lbl_x = max(1278 if compact else 1283, 1216 + width(numbers, "D", num_z) + 10)
                tx(lbl_x, y, label, lbl_z, "B", c)
            tx(1216, y + (21 if len(order) > 10 else 22 if compact else 26), a_cfg["subtitle"], sub_z, "T", grey)
            if guests[a]:
                visiting = interval(guests[a]).replace(", ", ",")
                tx(1558, y + 21, visiting, 12.5, "M", grey, "r")
                ring = 1558 - width(visiting, "M", 12.5) - 9
                dot(ring, y + 17, 3.6, white, grey, 1.2)
                assert 1216 + width(a_cfg["subtitle"], "T", sub_z) + 8 < ring, (a, visiting)
            link("field" + a, 1176, y - (23 if compact else 28), 384, key_step - 6)
            y += key_step
        line([(1180, y - (24 if compact else 30)), (1558, y - (24 if compact else 30))], pale)
        y = paragraph(
            1180,
            y + (2 if compact else 5),
            "Dotted paths join neighbouring papers. Choose Objects to follow a trail across fields.",
            376,
            20 if compact else 21,
            24 if compact else 26,
            "I",
            grey,
        )
        if guest_spots:
            dot(1186, y - 6, 4.4, white, grey, 1.4)
            paragraph(1198, y, "A ring marks a guest from another home region.", 358, 18, 22, "I", grey)
        bottom(1)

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

    def entries(rows, start, *, left=798, bottom_y=1027, max_size=26, journey=False):
        span = 1558 - left - 52
        for size in range(max_size, 17, -1):
            lead = size * 1.11
            detail = size - 2
            lengths = [
                (len(simpleSplit(name[k], "B", size, span)), len(simpleSplit(text, "T", detail, span)))
                for _, k, text in rows
            ]
            sizes = [nt * lead + nd * detail * 1.16 + 6 for nt, nd in lengths]
            gap = min(53, (bottom_y - start - sum(sizes)) / len(rows))
            if gap >= 14:
                break
        assert gap >= 14, (rows[0][0], gap)
        y = start
        for (label, k, text), height in zip(rows, sizes):
            line([(left, y), (1558, y)], pale, 1)
            baseline = y + size + gap * 0.38
            tx(left + 1, baseline, label, 19, "D", red if journey else areas[sites[k][0]][1])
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
        assert y <= bottom_y + 0.1

    def region(a, part, chunk):
        dest = chapter(a, part)
        a_cfg = by_code[a]
        title, c = a_cfg["label"], a_cfg["color"]
        chunks = groups(a)

        g.bookmarkPage(dest)
        g.addOutlineEntry(title + ("  /  " + interval(chunk) if len(chunks) > 1 else ""), dest, 1)
        base(
            title,
            "Choose a landmark or a title to visit the paper’s GitHub repository."
            + (" A ring marks a guest from another home region." if guests[a] else "")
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
        for k in guests[a]:
            guest_marker(a, k)
        side()
        tx(42, 779, "‹  All regions", 23, "B", blue)
        link("papers", 42, 750, 187, 42)
        tab_z = 18 if len(chunks) > 2 else 20
        tab_widths = [max(96, width(interval(row), "D", tab_z) + 20) for row in chunks]
        x_cursor = 738
        for i in range(len(chunks) - 1, -1, -1):
            w_tab = tab_widths[i]
            x = x_cursor - w_tab
            rect(x, 745, w_tab, 46, blue if part == i else white, blue, 1)
            tx(x + w_tab / 2, 775, interval(chunks[i]), tab_z, "D", white if part == i else blue, "c")
            link(chapter(a, i), x, 745, w_tab, 46)
            x_cursor = x - 8
        assert x_cursor + 8 > 235, (a, tab_widths)
        # A region without a question plate asks about one of its papers.
        q = next((i for i, item in enumerate(questions) if item["area"] == a), None)
        question = questions[q] if q is not None else {"refs": []}
        if set(chunk).intersection(question["refs"]):
            cited = " & ".join(sites[k][1] if k != "ERG" else "E" for k in question["refs"])
            target = "q" + str(q)
            prompt = question["question"]
        else:
            sec_match = next(
                ((k, p) for k, p in a_cfg.get("secondary", {}).items() if k in chunk),
                None,
            )
            if sec_match:
                target, prompt = sec_match
                cited = sites[target][1]
            else:
                cited = " & ".join(sites[k][1] if k != "ERG" else "E" for k in question["refs"])
                target = "q" + str(q)
                prompt = question["question"]
        line([(42, 830), (738, 830)], pale, 1)
        tx(42, 874, "A QUESTION FROM  /  " + cited, 18, "D", c)
        y = paragraph(42, 921, prompt, 692, 28, 33, "I", blue)
        assert y < 1059
        link(target, 42, 845, 696, y - 850)
        tx(798, 201, ("PAPERS  /  " + interval(chunk)) if a != "E" else "OPTIMIZATION SOFTWARE", 18, "D", c)
        entries([(sites[k][1] if k != "ERG" else "E", k, headlines[k]) for k in chunk], 223)
        bottom(1 + sequence.index(dest))

    def itinerary(item):
        active = [stop["id"] for stop in item["stops"]]
        zoom = viewport[2]
        for k, s in sites.items():
            if k not in active:
                town(*xy(k), s[0], 0.56 / zoom, True)
        path = g.beginPath()
        x, y = xy(active[0])
        path.moveTo(x, -y)
        arrows = []
        for leg, next_id in zip(item["legs"], active[1:], strict=True):
            a_x, b_y, c_x, d_y = leg
            u, v = xy(next_id)
            path.curveTo(a_x, -b_y, c_x, -d_y, u, -v)
            mx, my = (x + 3 * a_x + 3 * c_x + u) / 8, (y + 3 * b_y + 3 * d_y + v) / 8
            dx, dy = c_x + u - x - a_x, d_y + v - y - b_y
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

        for j, stop in enumerate(item["stops"]):
            k, label, side_pos = stop["id"], stop["label"], stop["side"]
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
            }[side_pos]
            dx, dy = stop.get("offset", (0, 0))
            left, mid = left + dx, mid + dy
            dot(left + 17, mid, 17, red, white, 2)
            tx(left + 17, mid + 7, chr(65 + j), 21, "D", white, "c")
            caption(left + 42, mid + 8, label, 25, ink, "l", "B")
            g.restoreState()
            for l_off, t_off, w_box, h_box in [(-26, -26, 52, 52), (left, mid - 19, w, 38)]:
                link(k, 42 + x + l_off / zoom, 175 + y + t_off / zoom, w_box / zoom, h_box / zoom)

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
            link("field" + a, 42, 760, 340, 54)
            j = (i + 1) % len(items)
            tx(762, 799, "Next   /   " + items[j]["title"] + "  ›", 22, "B", blue, "r")
            link("q" + str(j), 390, 760, 372, 54)
        else:
            end = paragraph(42, 785, item["intro"], 720, 26, 31, "I")
            assert end <= 913, (dest, end)
        rail(items, i, prefix, "QUESTIONS" if question else "OBJECTS", 42, 720, 918)
        stops = item["stops"]
        rows = [(chr(65 + j), stop["id"], stop["text"]) for j, stop in enumerate(stops)]
        entries(rows, start, journey=True, max_size=28 if question else 26)
        bottom(1 + sequence.index(dest))

    def verify(pdf_path):
        destinations_by_site = set(url.values())
        with pikepdf.open(pdf_path) as doc:
            assert len(doc.pages) == len(sequence)
            pages = {p.objgen: i for i, p in enumerate(doc.pages)}
            for page, key in zip(doc.pages, sequence, strict=True):
                destinations = set()
                external = []
                for a in page.Annots:
                    left, bottom_y, right, top = a.Rect
                    assert 0 <= left < right <= page.MediaBox[2] and 0 <= bottom_y < top <= page.MediaBox[3]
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
                    a = key.split("-")[0][5:]
                    expected = [*sites, *(k for _, k in guest_spots)] if key == "papers" else keys(a) + guests[a]
                    assert [to for to, *_ in boxes if to in sites] == list(expected)
                if key in journeys:
                    stops = [stop["id"] for stop in journeys[key]["stops"]]
                    assert [to for to, *_ in boxes] == [k for k in stops for _ in range(2)]
                    assert Counter(paper_links[key]) == Counter({k: 4 for k in stops})
                for i, (target, x, y, w, h) in enumerate(boxes):
                    for other, u, v, r, s in boxes[i + 1 :]:
                        if target != other and min(x + w, u + r) > max(x, u) and min(y + h, v + s) > max(y, v):
                            raise ValueError(f"{key}: overlapping links {target} and {other}")

    def build(target):
        nonlocal g, R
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

    def export(root):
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
        png(target, 1, art / "key", (1176, key_crop_top, 34, key_crop_height))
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
                    png(target, number, art / key, (42, 175, 720, 560))
                else:
                    png(layers, number, art / key, (42, 175, 1100, 854))
            png(layers, len(sequence) + 1, art / "world", (42, 175, 1100, 854))

        urls = web_urls()
        papers = {
            k: {
                "title": name[k],
                "url": urls[k],
                "area": a,
                "n": n if n != "00" else "E",
                "headline": headlines[k],
            }
            | ({"also": cat["also"][k]} if k in cat["also"] else {})
            for k, (a, n, _, _, _s) in sites.items()
        }
        fields = {
            a: {
                "label": areas[a][0],
                "color": areas[a][1],
                "subtitle": by_code[a]["subtitle"],
                "members": keys(a),
                "window": list(windows[a]),
                "range": interval(keys(a)),
            }
            | ({"guests": guests[a], "guestRange": interval(guests[a])} if guests[a] else {})
            | (
                {}
                if any(item["area"] == a for item in questions)
                else {"prompt": next(iter(by_code[a]["secondary"].items()))}
            )
            for a in order
        }
        links = {key: hotspots[key] for key in views}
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
            "home": "../",
            "keySprite": {
                "height": key_crop_height,
                "step": key_step,
                "offset": 13 if len(order) > 8 else 21,
            },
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

    if is_site:
        export(destination)
    else:
        build(destination)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", nargs="?", type=Path, help="output PDF, or output directory with --site")
    cli.add_argument("--site", action="store_true")
    cli.add_argument("--sync", action="store_true", help="sync unmapped papers from ABSTRACTS.md into atlas sources")
    cli.add_argument("--check-drift", action="store_true", help="fast pure-Python drift check")
    args = cli.parse_args()
    if args.sync:
        return sync_sources()
    if args.check_drift:
        return check_drift()
    if args.destination is None:
        cli.error("destination is required unless --sync or --check-drift is given")
    run_render(args.destination, args.site)
    return 0


if __name__ == "__main__":
    sys.exit(main())
