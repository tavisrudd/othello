"""Read-only typography audit for White Atlas PDFs, run from the repository root."""
from collections import Counter
from pathlib import Path
import sys

import pymupdf

TYPES = {"visual proof", "local argument", "exact example", "illustration",
         "heuristic", "numerical evidence", "from the paper"}


def audit(path, counts, issues):
    with pymupdf.open(path) as doc:
        counts["guides"] += 1
        for page in doc:
            counts["pages"] += 1
            prefix = f"{path} p{page.number + 1}"
            spans = [s for block in page.get_text("dict")["blocks"]
                     for line in block.get("lines", []) for s in line["spans"]
                     if s["text"].strip()]
            labels = [s for s in spans if s["text"].strip() in TYPES]
            # PDF points differ from TeX points. Microtype may adjust glyph widths.
            for s in labels:
                if (abs(s["size"] - 9.5) > 0.16 or "Italic" not in s["font"]
                        or s["color"] != 0x514F45):
                    issues.append(f"{prefix} label style: {s['text']}")
            if page.number == 0:
                if not labels:
                    issues.append(f"{prefix} check cover")
                continue
            # Header fragments split around punctuation, maths and small caps.
            # Use the two-column grid, or four columns on a subdivided row.
            heads = [s for s in spans if abs(s["size"] - 16) < .18
                     and s["color"] == 0x282820 and "Text" in s["font"]]
            for h in heads:
                x, y = h["origin"]
                row = [s for s in heads if abs(s["origin"][1] - y) < 1.5]
                width = page.rect.width
                margin = width * 15 / 297
                live = width - 2 * margin
                columns = 4 if any(.24 < (s["origin"][0] - margin) / live < .29
                                   for s in row) else 2
                column = int((x - margin + 3) * columns / live)
                left = margin + column * live / columns - 3
                right = margin + (column + 1) * live / columns
                parts = [s for s in row if left <= s["origin"][0] < right]
                if h != min(parts, key=lambda s: s["origin"][0]):
                    continue
                peers = [s for s in labels if abs(s["origin"][1] - y) < .6
                         and x < s["origin"][0] < right]
                if len(peers) != 1:
                    issues.append(f"{prefix} check heading: {h['text']}")
                    continue
                label = peers[0]
                counts["panels"] += 1
                counts[label["text"].strip()] += 1
                gap = label["bbox"][0] - max(s["bbox"][2] for s in parts)
                if gap < 5.9:
                    issues.append(f"{prefix} gap {gap:.1f} pt: {h['text']}")
                # The inside edge is inset by a half gutter. Compact
                # four-column arrays use narrower gutters.
                if column + 1 < columns:
                    if columns == 4:
                        right = x + .238 * live
                    else:
                        # Asymmetric 49/47 or standard 48.3/48.3 columns.
                        start = min((s["origin"][0] for s in row
                                     if s["origin"][0] > width / 2), default=0)
                        right = margin + live * (.49 if start > margin + .525 * live else .483)
                if abs(label["bbox"][2] - right) > 2:
                    issues.append(f"{prefix} check right edge: {h['text']}")
            if not labels:
                issues.append(f"{prefix} no label")


def main():
    paths = list(map(Path, sys.argv[1:])) or sorted(Path("papers").glob("*/visual_proof/**/*.pdf"))
    if not paths:
        raise SystemExit("No visual companions found")
    counts, issues = Counter(), []
    for path in paths:
        audit(path, counts, issues)
    print(dict(counts))
    for issue in issues[:15]:
        print(issue)
    if issues:
        raise SystemExit(f"{len(issues)} item(s) for visual review")


if __name__ == "__main__":
    main()
