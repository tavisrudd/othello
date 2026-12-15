"""Check visual guide accordions, or convert flat page lists with --write.

Pass explicit papers/<alias>/README.md paths. Only a contiguous list of
blank-line-separated Markdown images may be rewritten. Keep every image
verbatim and require an unambiguous PDF for unlinked images.
"""

import argparse
from itertools import groupby
from pathlib import Path
import re

PAPERS = Path(__file__).resolve().parents[1]
PAGE = re.compile(
    r"^(?P<link>\[)?(?P<image>!\[(?P<alt>.+?)\]\("
    r"(?P<src>visual_proof/[\w/-]+/page-(?P<number>\d+)\.png)\))"
    r"(?(link)\]\((?P<site>https://tavisrudd\.github\.io/[\w.-]+/)?"
    r"(?P<pdf>visual_proof/[\w/-]+\.pdf)(?P<fragment>#page=\d+)?\))$",
    re.MULTILINE,
)
# Distinguish the guides within collections. Single guides use 'proof'.
LABELS = {
    "clebsch-rigidity": ("geometry", "golden ratio"),
    "sunset-monodromy": ("integral", "level"),
    "symplectic-graph-reconstruction": ("recognition", "Fano"),
    "cubic-stabilization-m1": ("proof", "comparison", "literature", "applications"),
    "summary": ("programme", "Clebsch"),
}


def anchor(key):
    return f'<a id="{key}" name="{key}"></a><a name="user-content-{key}"></a>'


def accordion(label, pages, pdf):
    prefix = label.lower().replace(" ", "-")
    top = f"{prefix}-thumbnails"
    count = len(pages) - 1
    # Match the reference strips for five, eight, nine and eleven plates.
    width = {8: 110, 9: 80}.get(count, min(150, 770 // count))
    thumbs = ["<p>", anchor(top)]
    body = ["<details>", f"<summary><strong>Show or hide all {count} plates</strong></summary>"]
    for i, page in enumerate(pages[1:], 1):
        key = f"{prefix}-plate-{i}"
        target = f"{pdf}#page={i+1}" if pdf.startswith("https://") else None
        thumb = target or f"#user-content-{key}"
        thumbs.append(
            f'<a href="{thumb}"><img src="{page["src"]}" '
            f'width="{width}" alt="Go to {label} plate {i}"></a>'
        )
        body.extend([
            "", f"{anchor(key)}[↑ Thumbnails](#user-content-{top})",
            "", f'[{page["image"]}]({target or pdf})',
        ])
    cover = f'[{pages[0]["image"]}]({pdf})'
    return "\n".join([cover, "", *thumbs, "</p>", "", *body, "", "</details>"])


def convert(path, text):
    labels = LABELS.get(path.parent.name, ("proof",))
    pages = list(PAGE.finditer(text))
    groups = [list(group) for _, group in groupby(pages, lambda p: Path(p["src"]).parent)]
    images = re.findall(r"\]\(visual_proof/[^)\n]+\.png\)", text)
    if len(groups) != len(labels) or len(images) != len(pages):
        raise ValueError("unexpected guide count or format")
    pdfs = set(re.findall(r"\((visual_proof/[\w/-]+\.pdf)\)", text))
    for label, group in reversed(list(zip(labels, groups))):
        pdf = group[0]["pdf"] or (next(iter(pdfs)) if len(pdfs) == 1 else None)
        site = group[0]["site"] or ""
        if not pdf or not (path.parent / pdf).is_file() or len(group) < 2:
            raise ValueError(f"missing plates or ambiguous PDF for {label}")
        for i, page in enumerate(group):
            if (int(page["number"]) != i + 1 or page["pdf"] != group[0]["pdf"]
                    or (page["site"] or "") != site
                    or page["fragment"] != (f"#page={i+1}" if site and i else None)
                    or not page["alt"].startswith(f"Plate {i}." if i else "Cover")
                    or not (path.parent / page["src"]).is_file()):
                raise ValueError(f'inconsistent page {page["src"]}')
        start, end = group[0].start(), group[-1].end()
        rendered = accordion(label, group, site + pdf)
        if text.startswith(rendered, start):
            continue
        if (text[start:end] != "\n\n".join(page[0] for page in group)
                or f'id="{label.lower().replace(" ", "-")}-thumbnails"' in text):
            raise ValueError(f"unexpected markup inside {label} guide")
        text = text[:start] + rendered + text[end:]
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("readmes", type=Path, nargs="+")
    args = parser.parse_args()
    changes = {}
    for path in args.readmes:
        if path.resolve().parent.parent != PAPERS or path.name != "README.md" or path.is_symlink():
            parser.error(f"expected papers/<alias>/README.md, got {path}")
        original = path.read_bytes().decode()
        try:
            updated = convert(path, original)
        except ValueError as error:
            parser.error(f"{path} - {error}")
        if original != updated:
            changes[path] = updated
    if changes and not args.write:
        parser.error("flat page lists in " + ", ".join(map(str, changes)))
    for path, updated in changes.items():
        path.write_bytes(updated.encode())
    print(f"Checked {len(args.readmes)} READMEs, converted {len(changes)}.")


if __name__ == "__main__":
    main()
