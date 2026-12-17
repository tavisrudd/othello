# /// script
# dependencies = ["pymupdf"]
# ///
"""Read-only reader inventory for the local split-square draft. Never builds TeX."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

import pymupdf

ROOT = Path(__file__).resolve().parents[2] / "papers/kuramoto-split-square-barrier"
FILES = ("main.tex", "disclosure.tex", "main.pdf")


def normalized(text):
    text = unicodedata.normalize("NFKC", text).replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+|-\n", "", text)


def snapshot():
    return {name: (ROOT / name).read_bytes() for name in FILES}


def inspect(files):
    main, disclosure = (files[name].decode() for name in FILES[:2])
    errors, landmarks = [], []
    labels, bibliography = {}, {}
    counts = Counter()
    expected = Counter()
    if main.count(r"\input{disclosure}") != 1:
        errors.append("Expected exactly one disclosure input")
    source = main.replace(r"\input{disclosure}", disclosure)
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    with pymupdf.open(stream=files["main.pdf"], filetype="pdf") as pdf:
        names = pdf.resolve_names()
        pages = [page.get_text() for page in pdf]
        links = Counter(link["nameddest"] for page in pdf for link in page.get_links()
                        if link.get("nameddest"))
    visible = [normalized(page) for page in pages]
    if any("??" in page for page in pages):
        errors.append("Unresolved reference marker in PDF")
    for field in ("title", "author", "date"):
        m = re.search(r"\\" + field + r"\{([^}]+)\}", source)
        if not m or normalized(m[1].replace(r"\\", " ")) not in visible[0]:
            errors.append(f"Check visible {field}")
    if normalized(disclosure.split("}", 1)[-1]) not in normalized("\n".join(pages)):
        errors.append("PDF disclosure differs from disclosure.tex")

    def anchor(kind, title, dest, key=None, proof=None):
        page = names.get(dest, {}).get("page", -1)
        if not 0 <= page < len(pages):
            errors.append(f"Missing PDF destination {dest}")
            page = -1
        elif normalized(title) not in visible[page]:
            errors.append(f"Missing visible {title} on page {page+1}")
        item = dict(kind=kind, title=title, destination=dest, page=page+1 or None)
        if key:
            item["label"] = key
            labels[key] = dest
        if proof:
            item["proof"] = proof
        landmarks.append(item)

    proof = None
    # This manuscript has a single numbered row in its align environment.
    pattern = (r"\\(?P<heading>section\*?|paragraph)\{(?P<title>[^}]+)\}"
               r"|\\begin\{(?P<env>theorem|equation|align|thebibliography)\}"
               r"|\\begin\{proof\}(?:\[(?P<proof>[^\]]+)\])?"
               r"|\\end\{proof\}|\\bibitem\{(?P<bib>[^}]+)\}")
    appendix_start = source.find(r'\appendix')
    for match in re.finditer(pattern, source):
        kind = match["heading"] or match["env"]
        if match["bib"]:
            key = match["bib"]
            if key in bibliography:
                errors.append(f"Duplicate bibliography key {key}")
            bibliography[key] = "cite." + key
            anchor("citation", f"[{len(bibliography)}]", bibliography[key])
        elif not kind:
            if match[0].startswith(r"\end"):
                proof = None
                continue
            ref = re.search(r"\\ref\{([^}]+)\}", match["proof"] or "")
            proof = ref[1] if ref else None
            number = labels.get(proof, "").split(".")[-1]
            text = f"Proof of Theorem {number}."
            hits = [i+1 for i, page in enumerate(visible) if normalized(text) in page]
            if not number or len(hits) != 1:
                errors.append("Check proof heading and theorem label")
            landmarks.append(dict(kind="proof", title=text, page=hits[0] if hits else None,
                                  proof=proof))
        elif kind in ("paragraph", "section*", "thebibliography"):
            counts["star"] += 1
            anchor(kind, match["title"] or "References", f'section*.{counts["star"]}', proof=proof)
        else:
            family = "equation" if kind == "align" else kind
            if kind == "section" and 0 <= appendix_start < match.start():
                family = "appendix"
            counts[family] += 1
            n = counts[family]
            if family == "appendix":
                n = chr(ord('A')+n-1)
                # Hyperref normally uses appendix.A, but some styles retain section.A.
                if f"appendix.{n}" not in names and f"section.{n}" in names:
                    family = "section"
            if family == "equation":
                end = source.index(r"\end{" + kind + "}", match.end())
                label = re.search(r"\\label\{([^}]+)\}", source[match.end():end])
                title = f"({n})"
            else:
                label = re.match(r"\s*\\label\{([^}]+)\}", source[match.end():])
                title = f'{n} {match["title"]}' if kind == "section" else f"Theorem {n}."
            anchor(kind, title, f"{family}.{n}", label[1] if label else None, proof)
    for key, count in Counter(re.findall(r"\\label\{([^}]+)\}", source)).items():
        if count != 1 or key not in labels:
            errors.append(f"Duplicate or unmapped label {key}")
    for macro, keys in re.findall(r"\\(cite|eqref|ref)(?:\[[^\]]*\])?\{([^}]+)\}", source):
        table = bibliography if macro == "cite" else labels
        for key in map(str.strip, keys.split(",")):
            if key not in table:
                errors.append(f"Unknown {macro} target {key}")
            else:
                expected[table[key]] += 1
    for key in sorted(set(expected) | set(links)):
        if expected[key] != links[key]:
            errors.append(f"{key} links: TeX {expected[key]}, PDF {links[key]}")
    extra = set(names) - {item.get("destination") for item in landmarks}
    for key in sorted(extra):
        if key.startswith(("section", "appendix.", "theorem.", "equation.", "cite.")):
            errors.append(f"Unmapped PDF destination {key}")
    return dict(pages=len(pages), labels=labels, landmarks=landmarks, bibliography=bibliography,
                expected_links=expected, pdf_links=links, errors=errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the complete inventory as JSON")
    args = parser.parse_args()
    try:
        files = snapshot()
        result = inspect(files)
        result["sha256"] = {name: sha256(data).hexdigest() for name, data in files.items()}
        if files != snapshot():
            result["errors"].append("Inputs changed during inspection. Repeat on a stable snapshot.")
    except (OSError, ValueError, IndexError, pymupdf.FileDataError) as exc:
        result = dict(errors=[str(exc)[:200]])
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        if "pages" in result:
            print(f'{result["pages"]} pages, {len(result["labels"])} labels, '
                  f'{len(result["bibliography"])} citations, {sum(result["pdf_links"].values())} links')
            print("Labels:", ", ".join(f'{i["label"]} p.{i["page"]}' for i in result["landmarks"]
                                       if "label" in i)[:300])
            for item in [i for i in result["landmarks"] if i["kind"] in ("paragraph", "proof")][:8]:
                print(f'p.{item["page"]} {item["title"][:100]}')
        print(f'{len(result["errors"])} discrepancies')
        for error in result["errors"][:6]:
            print(error[:160])
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
