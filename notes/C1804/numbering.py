"""Label index for the published conference-noise-metastability paper, without TeX."""
from collections import Counter
from pathlib import Path
import re

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[2] / "papers/conference-noise-metastability"
KINDS = {
    "sec": "section", "app": "appendix", "fig": "figure", "tab": "table",
    "eq": "equation", "lem": "lemma", "prop": "proposition", "thm": "theorem",
}
# For these three equations hyperref retained an enclosing list item's target.
# Checked against main.aux and the named destinations of the published main.pdf.
ITEM_ANCHORS = {
    "eq:junction-fibre-grad": "Item.12",
    "eq:junction-slice-energy": "Item.13",
    "eq:junction-holder": "Item.14",
}


def extract():
    """Return {LaTeX label: {number, page, kind}} with one-based PDF page numbers."""
    source = (ROOT / "body.tex").read_text(encoding="utf-8")
    pdf = PdfReader(ROOT / "main.pdf")
    destinations = pdf.named_destinations
    labels = {}
    counters = Counter()
    section = None
    for label in re.findall(r"\\label\{([^}]+)\}", source):
        if label in labels:
            raise ValueError(f"Repeated paper label: {label}")
        kind = KINDS[label.partition(":")[0]]
        # This manuscript uses a shared section-local theorem counter and
        # independent, continuous counters for equations, figures and tables.
        counter = "theorem" if kind in {"theorem", "lemma", "proposition"} else kind
        counters[counter] += 1
        number = str(counters[counter])
        if kind in {"section", "appendix"}:
            if kind == "appendix":
                number = chr(ord("A") + counters[counter] - 1)
            section = number
            counters["theorem"] = 0
        elif counter == "theorem":
            number = f"{section}.{number}"
        anchor = ITEM_ANCHORS.get(label, f"{counter}.{number}")
        page = pdf.get_destination_page_number(destinations[anchor])
        if page is None or page < 0:
            raise ValueError(f"Missing page for {label} at {anchor}")
        labels[label] = {"number": number, "page": page + 1, "kind": kind}
    return labels


if __name__ == "__main__":
    # A local TeX build can audit the index, but the site build needs only
    # the published source and PDF.
    aux = (ROOT / "main.aux").read_text(encoding="utf-8")
    expected = {
        key: (number, int(page))
        for key, number, page in re.findall(
            r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}", aux, re.MULTILINE
        )
    }
    actual = {k: (v["number"], v["page"]) for k, v in extract().items()}
    if not expected or expected != actual:
        raise ValueError(f"Label mismatch: {expected.items() ^ actual.items()}")
    print(f"Verified {len(actual)} numbers and pages against main.aux")
