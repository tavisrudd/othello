"""Editorial cross-checks against the existing opening and orbit calculations."""
from collections import Counter
from itertools import combinations
import json
from math import log10
from pathlib import Path
import re
import sys

import pymupdf

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[3] / "C80"))
from mixed_sevens import geometry
from unrestricted_q31 import routes

src = (root / "guide.tex").read_text()
targets = json.loads((root.parents[3] / "C80/unrestricted-q31.json").read_text())["targets"]
cells = re.search(r"in \{(0/421/687,.*?)\}", src)[1]
shown = [tuple(map(int, s.split("/"))) for s in cells.split(",")]
data = [geometry(t["sixth"], t["seventh"]) for t in targets]
assert len(data) == len(shown) == 23
for i, (j, a, b) in enumerate(shown):
    assert i == j and sorted([0, 32, 639, a, b]) == data[i][0]
assert len(routes(data)) == 703
count = Counter(x for _, pairs, _ in data for x in {y for pair in pairs for y in pair})
assert Counter(count.values()) == {1: 667, 2: 36}
print("23 target pairs, 703 sixths, multiplicities 667 + 36")
# Plate 1. Values of Kayles on a path, the five exceptions and the period check.
g = []
for n in range(400):
    seen = {g[max(0, i-1)] ^ g[max(0, n-i-2)] for i in range(n)}
    g.append(next(k for k in range(n+1) if k not in seen))
lists = re.findall(r"count=\\j from 0\] in \{([\d,]+)\}", src)
assert [list(map(int, s.split(","))) for s in lists] == [g[34*i:34*i+34] for i in range(3)]
assert [n for n in range(366) if g[n] != g[n+34]] == [14, 16, 31, 34, 51]
print("Kayles values and period 34 from length 52")

# Plates 3 and 4. A point is a homogeneous triple.
def det(a, b, c, q):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % q
def legal(S, L, q):
    new = S[-1]
    return [p for p in L if p != new and all(det(new, s, p, q) for s in S[:-1])]
def residual(affine, q):
    S = [(1, 0, 0)]
    L = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    for p in [(0, 1, 0)] + [(x, y, 1) for x, y in affine]:
        assert p in L
        S.append(p)
        L = legal(S, L, q)
    return S, L
def loses(S, L, q):
    return not any(loses(S+[p], legal(S+[p], L, q), q) for p in L)
def kayles_loses(L, edges):
    return not any(kayles_loses([p for p in L if p != m and frozenset((p, m)) not in edges], edges) for m in L)
def clashes(S, L, q):
    return {frozenset((a, b)) for a, b in combinations(L, 2) if any(det(a, b, s, q) == 0 for s in S)}
S, L = residual([(0,0), (1,1), (7,11), (10,8), (11,10), (12,9)], 13)
assert {p[:2] for p in L} == {(6,4), (6,3), (8,3), (8,2)} and loses(S, L, 13)
assert {frozenset(p[:2] for p in e) for e in clashes(S, L, 13)} == {
    frozenset(e) for e in (((6,4),(6,3)), ((6,3),(8,3)), ((8,3),(8,2)))}
S, L = residual([divmod(n, 23) for n in (0, 24, 58, 77, 98, 237, 333, 410, 423, 496)], 23)
edges = clashes(S, L, 23)
assert len(S) == 12 and len(L) == 11 and loses(S, L, 23)
assert [m[:2] for m in L if kayles_loses([p for p in L if p != m and frozenset((p, m)) not in edges], edges)] == [(12, 2)]
left = legal(S+[(12, 2, 1)], L, 23)
assert {p[:2] for p in left} == {(7,10), (13,5)} and frozenset(left) not in edges
def lengths(S, L, q, seen):
    key = frozenset(S)
    if key in seen:
        return set()
    seen.add(key)
    return {len(S)} if not L else set().union(*(lengths(S+[p], legal(S+[p], L, q), q, seen) for p in L))
for q, want in ((5, {6}), (7, {6, 8})):
    S, L = residual([(0,0), (1,1)], q)
    assert lengths(S, L, q, set()) == want
S, L = residual([(0,0), (1,1)], 5)
for a, b in (((2,3),(3,4)), ((2,4),(4,2)), ((3,2),(4,3))):
    assert legal(S+[(*a, 1)], L, 5) == [(*b, 1)]
print("size-13 and size-23 positions, every game at sizes 5 and 7")
lines = [json.loads(s) for s in (root.parents[3] / "C1838/results.jsonl").read_text().splitlines()]
won = {r["q"]: r["won"] for r in lines if r.get("rules") == 33762 and r.get("menu") and "won" in r}
assert 34 + 34*32 + 34*32*30 == 33762
assert {q: won[q] for q in (5, 7, 11, 13, 17)} == {5: 33762, 7: 33762, 11: 9416, 13: 2162, 17: 0}

# Plate 13. Point counts for 176c2 and the share of residue pairs passing a test.
def trace(f, p):
    chi = [0] + [1 if pow(v, (p-1)//2, p) == 1 else -1 for v in range(1, p)]
    return -sum(chi[f(x) % p] for x in range(p))
E = lambda x: x**3 - x**2 - 77*x + 289
assert [trace(E, p) for p in (23, 47, 53)] == [3, 0, -6]
row = re.search(r"in \{(13/2,5/0,[\d/,]+)\}", src)[1]
assert row == ",".join(f"{E(x)%23}/{sum(y*y%23 == E(x)%23 for y in range(23))}" for x in range(23))
miss = 1
for p, t in ((23, 3), (47, 6), (53, 12)):
    hits = sum(abs(trace(lambda x: x**3+a*x+b, p)) == t for a in range(p) for b in range(p)
               if (4*a**3 + 27*b*b) % p)
    miss *= 1 - hits/p**2
assert round(100*(1-miss)) == 29
# Closing sheet. The thirty points and the scale page.
row = re.search(r"newcommand\{\\inversepoints\}.*? in \{([\d/,-]+)\}", src)[1]
points = {tuple(map(int, s.split("/"))) for s in row.split(",")}
assert len(points) == 30 and all(x*y % 31 == 1 and max(abs(x), abs(y)) < 16 for x, y in points)
assert all({(y, x), (-x, -y)} <= points for x, y in points)
assert src.count("\\inversepoints{") == 2
years = 993*992*961*900*812*703*537/1e9/31557600
assert 8200 < years < 8300 and 2.9e6 < years*(993-7-21*30) < 3e6
# Introduction. The chart against the solver table and its own sentences.
solver = [tuple(map(float, m)) for m in re.findall(r"([\d.]+)/([\d.]+)/\{", re.search(r"% DATA (.*)", src)[1])]
per = [t/n for t, n in solver]
plots = [[tuple(map(float, q)) for q in re.findall(r"\(([\d.]+),([\d.]+)\)", m)]
         for m in re.findall(r"line width=1\.[46]pt\] (\(1\.20.*?);", src)]
for plot, values in zip(plots, (per, [n for _, n in solver]), strict=True):
    assert all(abs(y - 6.2 - 3*log10(v/values[0])) < .001 for (_, y), v in zip(plot, values, strict=True))
assert round(solver[0][1]/solver[-1][1]) == 56 and 4 < per[0]/per[-1] < 4.5
assert 2.7 < per[-1]/per[1] < 3 and 10 < solver[1][0]/solver[-1][0] < 10.2
assert round(100*(1 - solver[-1][1]/solver[1][1])) == 96
print("rule counts, point counts, test share, closing points and search times")
pdf = pymupdf.open(sys.argv[1])
assert len(pdf) == 24
assert [item[2] for item in pdf.get_toc() ] == list(range(1, 25))
assert pdf.metadata["author"] == "Tavis Rudd"
assert pdf.metadata["title"] == "Two Hard Problems, One Fool? The projective cap game and the Bloch-Kato rank conjecture"
assert pdf.xref_get_key(pdf.pdf_catalog(), "Lang")[1] == "en"
assert [(t,p) for level,t,p in pdf.get_toc() if level==2] == [
    ("Looking for structure",2), ("I. The guess",3), ("II. Size 31",7), ("III. Why?",13), ("IV. Arithmetic",17), ("One Fool?",22),
    ("Reading further: Selmer groups and L-functions",23), ("Reading further: Griffiths groups",24)]
plates = [3,4,5,7,8,9,10,11,13,14,15,17,18,19,20]
sections = {2:[1,2,3], 6:[4,5,6,7,8], 12:[9,10,11], 16:[12,13,14,15]}
# Each section page lists its own plates, all of them, in order.
pages = re.split(r"(?m)^\\sectionheading", src)
for page, own in zip([src[src.index("{prologue}"):src.index("\\sectionheading{1}")]] + pages[1:], ([], [1, 2, 3], [4, 5, 6, 7, 8], [9, 10, 11], [12, 13, 14, 15])):
    page = page[:page.index("\\roadend")]
    listed = []
    for m in re.finditer(r"(?m)^\\(?:resultrow\{(\d+)\}|rangerow\{(\d+)\}\{(\d+)\})", page):
        listed += [int(m[1])] if m[1] else range(int(m[2]), int(m[3])+1)
    assert listed == own, (listed, own)
wiki = {0: ['Projective_plane', 'Combinatorial_game_theory', 'Special_values_of_L-functions', 'Arithmetic_geometry', 'Elliptic_curve'],
        1: ['Alpha-beta_pruning', 'Minimax', 'Transposition_table', 'Kayles#Generalizations', 'PSPACE-complete'], 3: ['Kayles#Generalizations', 'PSPACE-complete'], 2: ['Cap_set', 'Arc_(projective_geometry)'],
        8: ['Projective_frame'], 16: ['Symmetric_algebra', 'L-function', 'Selmer_group'], 17: ['Galois_cohomology', 'Tate_module'],
        18: ['Griffiths_group'], 20: ['J-invariant'], 23: ['Griffiths_group']}
cited = {17: [0], 18: [6, 7], 19: [8], 20: [9, 10]}
site = "https://tavisrudd.github.io/math-papers-summary/paper/"
summary = root.parents[4] / "papers/summary"
papers = [
    ("sym5-fano-selmer", "fano-surfaces-of-cubic-threefolds-and-a-rank-two-selmer-group-for-the-symmetric-fifth-power-of-an-elliptic-curve"),
    ("sym5-fano-heights", "finite-height-contributions-of-two-fano-cycles-on-the-fifth-power-of-an-elliptic-curve"),
    ("sym5-fano-second-fibre", "a-second-leading-term-comparison-for-a-symmetric-fifth-power"),
    ("sym5-fano-family", "selmer-rank-in-a-symmetric-fifth-power-family"),
    ("sym5-fano-rigidity", "two-fano-classes-generate-the-generic-symmetric-fifth-power-cohomology"),
    ("odd-symmetric-nonvanishing", "universal-continuation-of-nonvanishing-for-odd-symmetric-power-l-functions"),
    ("sym5-griffiths-tower", "induced-galois-representations-in-the-symmetric-fifth-griffiths-group-of-an-elliptic-curve"),
    ("sym5-griffiths-all-depth", "all-depth-griffiths-classes-and-selmer-growth-in-a-symmetric-fifth-power"),
    ("sym5-griffiths-density", "infinite-dimensional-symmetric-fifth-griffiths-groups-for-almost-all-elliptic-curves-over-q"),
    ("sym5-griffiths-exceptional", "infinite-dimensional-symmetric-fifth-griffiths-groups-for-all-but-finitely-many-rational-j-invariants"),
    ("sym5-griffiths-level3", "three-adic-images-and-the-level-three-exceptional-curves-of-the-symmetric-fifth-griffiths-problem"),
    ("sym5-griffiths-certificates", "symmetric-fifth-griffiths-groups-for-algebraic-j-invariants"),
]
for alias, slug in papers:
    page = summary / "paper" / slug / "index.html"
    assert f'href="https://github.com/tavisrudd/{alias}"' in page.read_text(), slug
assert [slug for _, slug in papers] == re.findall(r"\\bookrow\{\d+\}\{([\w-]+)\}", src)
for n, page in enumerate(pdf):
    assert abs(page.rect.width - 842) < 1 and abs(page.rect.height - 595) < 1
    links = {link["uri"] for link in page.get_links() if "uri" in link}
    assert {link.get("page") for link in page.get_links() if "page" in link} == {0:{2,6,12,16,22}, 21:set(), 22:{17,23}, 23:{22,0}}.get(n, {2,6,12,16}) | {plates[i-1] for i in sections.get(n, [])}, n
    expected = {"https://en.wikipedia.org/wiki/" + slug for slug in wiki.get(n, [])}
    if n in (22, 23):
        start = 6 * (n - 22)
        expected.update(site + slug + "/" for _, slug in papers[start:start+6])
    expected.update(site + papers[i][1] + "/" for i in cited.get(n, []))
    assert links == expected, (n, links ^ expected)
    text = page.get_text()
    assert "VISUAL GUIDE /" not in text and "twelve plates" not in text
    assert "github.com" not in text and "RELATED PAPER" not in text
    tags = {"local argument", "illustration", "visual proof", "exact example",
            "numerical evidence", "heuristic", "from the paper"}
    assert not tags.intersection(line.strip().lower() for line in text.splitlines())
    spans = [s for block in page.get_text("dict")["blocks"]
             for line in block.get("lines", []) for s in line["spans"]]
    if n == 0:
        author, = [s for s in spans if "Tavis" in s["text"]]
        byline = sorted((s for s in spans if abs(s["origin"][1]-author["origin"][1]) < 1
                         and s["origin"][0] < page.rect.width/2), key=lambda s:s["origin"][0])
        assert " ".join(" ".join(s["text"] for s in byline).split()) == "Tavis Rudd / December 2026"
        assert abs(author["size"] - 9) < .18 and "mono" in author["font"].lower()
        assert author["color"] == 0x254C87 and abs(author["origin"][0] - 15*page.rect.width/297) < 1
    if n in (0, 21):
        assert "One Fool?" in text
        assert "Cap\ngame" in text and "Bloch–\nKato" in text
        assert "every game reply" in text and "every curve" in text
    if n == 21:
        assert " ".join(text.split()).endswith("One Fool?")
    if n in plates:
        i = plates.index(n)+1
        left = next(link for link in page.get_links() if link["from"].x0 < 50)
        assert left["page"] == (2 if i < 4 else 6 if i < 9 else 12 if i < 12 else 16)
        assert all(s["color"] == 0x254C87 for s in spans if s["origin"][1] < 55)
        assert f"{i:02d} /" in text and f"{i}/15" in text
print("PDF dimensions, language, title, byline, 15 plate numbers and destinations OK")
