"""Render the portfolio guide and check its two equivalent thumbnail strips."""
from pathlib import Path
import re
import sys

import pymupdf

source = Path(__file__).resolve().parent
papers = source.parents[4] / "papers"
sys.path.insert(0, str(papers / "scripts"))
from visual_accordion import accordion

slug = source.name
folder = papers / "summary/guides" / slug
base = "https://tavisrudd.github.io/math-papers-summary/"
pdf = base + f"guides/{slug}/guide.pdf"
title = "Two Hard Problems, One Fool?"
intro = ("In June we made up a game. We spent months trying to prove that the second player "
         "could always win on odd board sizes. At size 31 we proved ourselves wrong.\n\n"
         "Then an elliptic curve gave us another early pattern, this time with a reason behind it. "
         "When a pattern turns up early in a hard problem, how can we tell whether it means anything?")
links = [("The guess", 3), ("Size 31", 7), ("Why?", 13), ("Arithmetic", 17), ("Further reading", 23)]
alts = """Don Quixote rides at two windmills, one for the cap game and one for Bloch–Kato.
Eight queens solvers. Positions searched fall 56-fold while time per position rises after the second version.
Part I, the guess. Kayles on a path, the cap game and a pattern on the small boards.
Kayles on a path. Copying wins on odd paths, and the values repeat with period 34 after five exceptions.
On the board of size 3 a fourth point closes every remaining move.
At size 5 every game ends on move six. Of 33,762 short rules none wins at size 17.
Part II, size 31. The guess meets a bigger board and fails.
At a billion games a second, four moves take 14 minutes and eight take 2.9 million years.
A change of coordinates reduces the opening to one position. Five points on a conic form a regular pentad.
At size 31 the first player wins. At size 29 two targets give the second player a reply to every fifth move.
Twenty-three pairs reconstruct the replies to all 703 sixth moves.
A strategy tree checks every legal move and needs one good reply to each.
Part III, why? Symmetry, a smaller game and copying each explain part of the play.
The same candidate lies on a blocked line modulo 29 and clears it modulo 31.
Eight points at size 13 leave Kayles on a path of four. At size 23 one line of three reverses the winner.
A half-turn pairs all remaining moves once one row and one column have no legal points at size 61.
Part IV, arithmetic. The Bloch–Kato conjecture gives a reason to expect two.
A double zero predicts dimension two, proved at 7. At 29 two classes are independent and a third is not ruled out.
Chains of 3-isogenies form a tree with four branches and then three. Each depth adds an independent piece.
Our curve has 21 points modulo 23, so its trace is 3 and it passes the first of three tests.
Checking stops at length 174 for Kayles. Size 37 is open, and the possible exceptional curves have no complete list.
One Fool? The knight sees mirror lines among thirty points. Three villagers see the same points lost in noise.
Six papers on Selmer groups, heights and symmetric power L-functions.
Six papers on Griffiths groups, isogeny towers and exceptional curves.""".splitlines()
nav = " · ".join(f"[{name}]({pdf}#page={n})" for name, n in links)

def strip(prefix):
    pages = []
    for i, alt in enumerate(alts, 1):
        src = f"{prefix}pages/page-{i}.png"
        pages.append({"src": src, "image": f"![{alt}]({src})"})
    block = accordion("windmills", pages, pdf).replace("all 23 plates", "the remaining 23 pages")
    for i, alt in enumerate(alts[1:], 1):
        block = block.replace(f'Go to windmills plate {i}"', f'Page {i+1}. {alt}"')
    return block

body = f"""# {title}

[Open the PDF]({pdf}) · [All visual guides](../../GUIDES.md) · [Our preprints](../../README.md)

{intro}

{nav}

{strip("")}
"""
feature = f"""### {title}

{intro}

[**Open the visual guide**]({pdf}) · {nav}

{strip("guides/" + slug + "/")}
"""
doc = pymupdf.open(folder / "guide.pdf")
assert len(doc) == len(alts) == 24
write = sys.argv[1] == "--write"
if write:
    (folder / "pages").mkdir(exist_ok=True)
    (folder / "README.md").write_text(body)
    portfolio = papers / "summary/README.md"
    text = portfolio.read_text()
    start = text.index(f"### {title}\n")
    end = re.compile(r"^#{2,3} ", re.M).search(text, start + 4).start()
    portfolio.write_text(text[:start] + feature + "\n" + text[end:])
assert (folder / "README.md").read_text() == body
assert feature in (papers / "summary/README.md").read_text()
discover = (papers / "summary/discover/index.html").read_text()
first, second = intro.split("\n\n")
assert f"<p>{first}</p>" in discover and f"<p>{second}</p>" in discover
assert " · ".join(f'<a href="guides/{slug}/guide.pdf#page={n}">{name}</a>' for name, n in links) in discover
for index in ("discover", "visual-guides"):
    assert f'alt="{alts[0]}"' in (papers / f"summary/{index}/index.html").read_text()
for i, page in enumerate(doc, 1):
    path = folder / f"pages/page-{i}.png"
    data = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)).tobytes("png")
    if write:
        path.write_bytes(data)
    assert data == path.read_bytes(), path
assert len(list((folder / "pages").glob("page-*.png"))) == len(doc)
print("Both accordions and all 24 page renders match the guide.")
