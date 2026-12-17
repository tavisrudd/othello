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
         "Why did a search for relations among prime ideals bring us back to the game? "
         "A rotation of five points appears in both searches. In the game we could choose "
         "a different reply for every move. In the arithmetic one choice has to work at every prime.")
alts = """Don Quixote faces two windmills, one for the cap game and one for Bloch–Kato.
Answering 703 moves with 23 positions and looking for one useful equation among 550 inputs.
At a billion checks a second, four moves take 14 minutes and seven take over 8,200 years.
A maximal arc can end play at 17 points even when a conic holds 32.
On the board of size 3 a fourth point closes every remaining move.
An ordered frame reduces the opening to one position. Five points on a conic form a regular pentad.
At size 31 the first player wins. At size 29 two targets give the second player a reply to every fifth move.
Twenty-three pairs reconstruct the replies to all 703 sixth moves.
The verifier works backwards from terminal losses and removes newly closed lines.
The same candidate lies on a blocked line modulo 29 and clears it modulo 31.
A half-turn pairs all remaining moves once two lines have closed at size 61.
The rank prediction asks whether two independent classes fill the Selmer space.
A double zero predicts dimension two, proved at 7 and still open at 29.
All 550 columns are independent on the unwanted rows, leaving only the zero combination.
The conic parameters reappear as directions of the elliptic curve’s 29-torsion.
Frobenius of determinant one and order five partitions 30 directions into six pentads.
Mixed quintic monomials cancel on an orbit. Three suitably scaled pentads cancel together.
One last prime forces all weights to zero and erases the detector signal.
One Fool? The knight returns to the two windmills of game replies and prime conditions.
Six papers on Selmer groups, heights and symmetric power L-functions.
Six papers on Griffiths groups, isogeny towers and exceptional curves.""".splitlines()

def strip(prefix):
    pages = []
    for i, alt in enumerate(alts, 1):
        src = f"{prefix}pages/page-{i}.png"
        pages.append({"src": src, "image": f"![{alt}]({src})"})
    block = accordion("windmills", pages, pdf).replace("all 20 plates", "the remaining 20 pages")
    for i, alt in enumerate(alts[1:], 1):
        block = block.replace(f'Go to windmills plate {i}"', f'Page {i+1}. {alt}"')
    return block

body = f"""# {title}

[Open the PDF]({pdf}) · [All visual guides](../../GUIDES.md) · [Our preprints](../../README.md)

{intro}

[The game]({pdf}#page=4) · [Bloch–Kato]({pdf}#page=12) · [Both problems]({pdf}#page=15) · [Further reading]({pdf}#page=20)

{strip("")}
"""
feature = f"""### {title}

{intro}

[**Open the visual guide**]({pdf}) · [The game]({pdf}#page=4) · [Bloch–Kato]({pdf}#page=12) · [Both problems]({pdf}#page=15) · [Further reading]({pdf}#page=20)

{strip("guides/" + slug + "/")}
"""
doc = pymupdf.open(folder / "guide.pdf")
assert len(doc) == len(alts) == 21
write = sys.argv[1] == "--write"
if write:
    (folder / "pages").mkdir(exist_ok=True)
    (folder / "README.md").write_text(body)
assert (folder / "README.md").read_text() == body
assert feature in (papers / "summary/README.md").read_text()
for i, page in enumerate(doc, 1):
    path = folder / f"pages/page-{i}.png"
    data = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)).tobytes("png")
    if write:
        path.write_bytes(data)
    assert data == path.read_bytes(), path
assert len(list((folder / "pages").glob("page-*.png"))) == len(doc)
print("Both accordions and all 21 page renders match the guide.")
