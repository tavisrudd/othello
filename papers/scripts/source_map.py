"""Inspect paper-owned imported results and their direct uses, offline."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import signal

import paper_routes

PAGES = Path(__file__).resolve().parents[2] / "papers/summary/paper"
PDF = re.compile(r'href="\.\./([\w.-]+)/([^"]+\.pdf)">PDF</a>')
EDGE = re.compile(r'^\s*"([^"]+)"\s*->\s*"([^"]+)"\s*\[([^]]+)\]', re.M)
# Only accept adjacent annotations after a known statement label.
BLOCK = re.compile(r'\\label\{([^{}]+)\}\s*(?:\\(?:coverage|uses|evidence)\{[^{}]*\}\s*)*'
                   r'\\imports\{([^{}]*)\}')


def catalogue(pages):
    papers = defaultdict(list)
    for page in paper_routes.pages(pages, "*/index.html"):
        match = PDF.search(page.read_text())
        if (not match or match[1] in (".", "..")
                or Path(match[2]).is_absolute() or ".." in Path(match[2]).parts):
            raise ValueError(f"Unrecognized PDF link in {page}")
        papers[match[1]].append(match[2])
    if not papers:
        raise ValueError(f"No paper pages in {pages}")
    return papers


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key {key}")
        obj[key] = value
    return obj


def read(path):
    obj = json.loads(path.read_text(), object_pairs_hook=unique)
    if not isinstance(obj, dict):
        raise ValueError(f"{path.name} must contain an object")
    return obj


def present(value):
    return isinstance(value, str) and bool(value.strip())


def inspect(repo, pdfs):
    folder = repo / "verification"
    registry = folder / "imported-sources.json"
    errors = []
    rows = []
    result = dict(manuscripts=pdfs, sources=rows, errors=errors)
    if not registry.is_file():
        result["status"] = "unregistered" if repo.is_dir() else "unavailable"
        return result
    data = read(registry)
    sources = data.get("sources", data.get("entries", data)) if "schema" in data else data
    if not isinstance(sources, dict):
        raise ValueError("invalid source registry")
    result["status"] = "registered" if sources else "empty"
    if not sources:
        result["reason"] = data.get("reason")
        if not present(result["reason"]):
            errors.append("empty registry without a reason")

    path = folder / "claim-map.json"
    claims = read(path) if path.exists() else {}
    claims = claims.get("claims", claims)
    if not isinstance(claims, dict):
        raise ValueError("invalid claim map")
    links = defaultdict(lambda: defaultdict(set))

    def link(key, label, origin):
        if not present(key) or key not in sources:
            errors.append(f"{origin} {label} imports unknown source {key}")
        elif claims and label not in claims:
            errors.append(f"{origin} unknown claim {label}")
        else:
            links[key][label].add(origin)

    for label, claim in claims.items():
        if not isinstance(claim, dict) or not isinstance(claim.get("imports", []), list):
            raise ValueError(f"invalid claim {label}")
        for key in claim.get("imports", []):
            link(key, label, path.name)

    graph = folder / "dependency-graph.dot"
    if graph.exists():
        for left, right, attrs in EDGE.findall(graph.read_text()):
            if 'label="imports"' in attrs:
                link(right, left, graph.name)
            elif 'style=dotted' in attrs and 'label=' not in attrs:
                if left in sources and right in sources:
                    errors.append(f"ambiguous graph edge {left} -> {right}")
                elif left in sources:
                    link(left, right, graph.name)
                elif right in sources:
                    link(right, left, graph.name)
    elif claims and not any("imports" in claim for claim in claims.values()):
        for pdf in pdfs:
            tex = (repo / pdf).with_suffix(".tex")
            if not tex.exists():
                continue
            text = re.sub(r'(?<!\\)%[^\n]*', '', tex.read_text())
            for block in BLOCK.finditer(text):
                label, keys = block.groups()
                line = text.count("\n", 0, block.start()) + 1
                for key in keys.split(","):
                    if key.strip():
                        link(key.strip(), label, f"{tex.name}:{line}")

    for key, item in sorted(sources.items()):
        if not present(key) or not isinstance(item, dict):
            raise ValueError(f"invalid source {key}")
        for field in ("citation", "pinpoint", "used"):
            if not present(item.get(field)):
                errors.append(f"{key} missing {field}")
        conventions = item.get("conventions")
        if not isinstance(conventions, list) or not conventions or any(
            not isinstance(c, dict) or not all(present(c.get(k)) for k in
                                              ("aspect", "requirement", "matched"))
            for c in conventions
        ):
            errors.append(f"{key} incomplete convention match")
        uses = {label: sorted(origins) for label, origins in sorted(links[key].items())}
        rows.append(dict(id=key, record=item, claims=uses))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.home() / "src/math-papers")
    parser.add_argument("--paper", help="repository alias")
    parser.add_argument("--source", help="exact local import key")
    parser.add_argument("--citation", help="exact local citation key")
    parser.add_argument("--claim", help="exact local statement label")
    parser.add_argument("--unlinked", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    papers = catalogue(PAGES)
    if not args.root.is_dir():
        parser.error(f"missing repository root {args.root}")
    if args.paper:
        if args.paper not in papers:
            parser.error(f"unknown repository {args.paper}")
        papers = {args.paper: papers[args.paper]}
    reports = []
    scopes = defaultdict(list)
    for alias, pdfs in sorted(papers.items()):
        for pdf in pdfs:
            scopes[Path(alias) / Path(pdf).parent].append(Path(pdf).name)
    for scope, pdfs in scopes.items():
        try:
            report = inspect(args.root / scope, pdfs)
        except (ValueError, OSError) as exc:
            report = dict(manuscripts=pdfs, status="invalid",
                          errors=[str(exc)], sources=[])
        report.update(repository=scope.parts[0], scope=str(scope))
        report["sources"] = [
            row for row in report["sources"]
            if (not args.source or args.source == row["id"])
            and (not args.citation or args.citation == row["record"].get("citation"))
            and (not args.claim or args.claim in row["claims"])
            and (not args.unlinked or not row["claims"])
        ]
        reports.append(report)
    rows = [row for report in reports for row in report["sources"]]
    counts = dict(repositories=len(papers), scopes=len(scopes), manuscripts=sum(map(len, papers.values())),
                  status=Counter(r["status"] for r in reports), sources=len(rows),
                  unlinked=sum(not row["claims"] for row in rows),
                  links=sum(len(row["claims"]) for row in rows),
                  errors=sum(len(r["errors"]) for r in reports))
    if args.json:
        print(json.dumps(dict(summary=counts, papers=reports), indent=2, ensure_ascii=False))
    else:
        print(json.dumps(counts))
        for r in reports:
            name = r["scope"]
            for error in r["errors"]:
                print(name, error)
            if args.paper:
                print(name, r["status"], r.get("reason", ""))
            if not any((args.paper, args.source, args.citation, args.claim, args.unlinked)):
                continue
            for row in r["sources"]:
                item = row["record"]
                print(name, row["id"], item.get("citation"), item.get("pinpoint"))
                if not args.unlinked:
                    print(" ", item.get("used"))
                    if not r["errors"]:
                        for c in item["conventions"]:
                            print(" ", c["aspect"], c["requirement"], "→", c["matched"])
                    for label, origins in row["claims"].items():
                        print(" ", label, ", ".join(origins))
    return int(bool(counts["errors"]))


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    raise SystemExit(main())
