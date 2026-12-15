#!/usr/bin/env python3
"""Audit the portfolio locally with Python 3.11+.

Run python3 papers/scripts/check_summary.py from the repository root.
Add --refresh to update the portfolio and guide counts and existing deposit references from
the inventory and repository READMEs. Historical citations stay pinned.
Every abstract with a distinct repository PDF counts, including nested
companions. Visual guides and alternate editions are not separate entries.
Mermaid node IDs use the repository slug with hyphens replaced by underscores.
For a repository with several manuscripts append __ and the normalized PDF stem
to each ID. The single ERG software node is excluded from manuscript totals.

Checks consistency, not mathematical classification, rendering or remote state.
"""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys
import tomllib

PAPERS = Path(__file__).resolve().parents[1]
PDF = re.compile(r"\[(?:PDF|companion)\]\(https://github.com/tavisrudd/([^/]+)/blob/main/([^)]+\.pdf)\)")
DOI = re.compile(r"https://doi\.org/(10\.5281/zenodo\.\d+)")
DATE = re.compile(r"(?:Originally published |First public deposit |first release )(\d{4}-\d\d-\d\d)")


def deposits(root):
    header = (root / "README.md").read_text().split("\n## ", 1)[0]
    return DOI.findall(header)[:2], DATE.findall(header)[:1]


def refresh(readme, abstracts, sources):
    """Only change existing metadata fields on paper links, never abstract prose."""
    def update(line):
        match = PDF.search(line)
        if not match or not line.startswith(("| **", "- **", "[PDF](")):
            return line
        repo = match[1]
        if repo not in sources:
            return line  # audit will report unknown repositories
        ids, dates = deposits(sources[repo])
        if len(ids) != 2 or not dates or len(DOI.findall(line)) != 2 or not DATE.search(line):
            return line
        concept, first = ids
        # Keep any other text, including the paper title and the links to ledgers.
        targets = iter(ids)
        line = DOI.sub(lambda _: "https://doi.org/" + next(targets), line)
        line = re.sub(r"10\.5281%2Fzenodo\.\d+", concept.replace("/", "%2F"), line)
        line = re.sub(r"\[10\.5281/zenodo\.\d+\]\(https://doi.org/" + re.escape(first) + r"\)",
                      f"[{first}](https://doi.org/{first})", line)
        label = "First public deposit" if line.startswith("[PDF](") else "first release"
        return DATE.sub(f"{label} {dates[0]}", line, count=1)

    areas = abstracts.count("\n## ")
    total = abstracts.count("\n> **Abstract.**")
    readme = re.sub(r"\d+ preprints including companions · \d+ areas",
                    f"{total} preprints including companions · {areas} areas", readme, count=1)
    return tuple("".join(map(update, body.splitlines(keepends=True))) for body in (readme, abstracts))


GUIDE_HEADER = re.compile(
    r"(?m)^\*\d+ visual guides · \d+ distinct papers linked · \d+ preprints in the portfolio\*$"
)


SUMMARY_SITE = "https://tavisrudd.github.io/math-papers-summary/"
GUIDE_LINK = re.compile(r"\]\(([^) ]*(?:visual_proof|guides)/[^) ]+\.pdf)\)")


def guide_header(index, total):
    """Count guides separately from their linked papers and the whole catalogue."""
    entries = [line for line in index.splitlines() if GUIDE_LINK.search(line)]
    guides = GUIDE_LINK.findall("\n".join(entries))
    papers = set(re.findall(r"\[(?:Paper|Working notes)\]\(([^) ]+\.pdf)\)", "\n".join(entries)))
    return (f"*{len(guides)} visual guides · {len(papers)} distinct papers linked · "
            f"{total} preprints in the portfolio*")


def guide_errors(index, summary, sources):
    """Check coverage against the actual guide PDFs and their paired manuscripts."""
    roots = {f"https://github.com/tavisrudd/{repo}/blob/main/": root
             for repo, root in sources.items()}
    expected = {prefix + path.relative_to(root).as_posix(): prefix
                for prefix, root in roots.items() for path in root.glob("visual_proof/**/*.pdf")}
    expected.update({SUMMARY_SITE + path.relative_to(summary).as_posix(): None
                     for path in summary.glob("guides/**/*.pdf")})
    listed = Counter(GUIDE_LINK.findall(index))
    for url in sorted(expected.keys() | listed.keys()):
        if url not in expected or listed[url] != 1:
            yield f"guide index: {url} ({listed[url]} links, expected {int(url in expected)})"
    for line in index.splitlines():
        for url in GUIDE_LINK.findall(line):
            prefix = expected.get(url)
            if prefix:
                pair = re.search(r"\[(?:Paper|Working notes)\]\(" + re.escape(prefix) + r"([^)]+\.pdf)\)", line)
                if not pair or not (roots[prefix] / pair[1]).is_file():
                    yield f"guide index: missing matching paper for {url}"


def anchor(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def node_id(repo, filename, counts):
    suffix = "__" + Path(filename).stem if counts[repo] > 1 else ""
    return (repo + suffix).replace("-", "_")


def audit(readme, abstracts, sources):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    def record(entries, key, area, title, line):
        repo, filename = key
        check(key not in entries, f"duplicate PDF {key}")
        entries[key] = area
        check(repo in sources, f"unregistered repository {repo}")
        if repo not in sources:
            return
        root = sources[repo]
        check((root / filename).is_file(), f"missing PDF {key}")
        check(f"(https://github.com/tavisrudd/{repo})" in line, f"repository link {title}")
        expected = deposits(root)
        actual = DOI.findall(line), DATE.findall(line)
        check(expected == actual, f"DOI or first release date {key}: {actual} vs {expected}")
        if expected[0]:
            check(len(expected[0]) == 2 and len(set(expected[0])) == 2 and expected[1],
                  f"missing concept or v1 record {repo}")
        for badge in re.findall(r"10\.5281%2Fzenodo\.(\d+)", line):
            check(expected[0][:1] == [f"10.5281/zenodo.{badge}"], f"badge DOI {key}")

    # Each table row has one title and may link a nested companion.
    rows, papers, titles, areas = {}, {}, {}, []
    area = ""
    for line in readme.splitlines():
        if line.startswith("## "):
            area = line[3:]
        if not line.startswith("| **"):
            continue
        title = line.split("**")[1]
        links = PDF.findall(line)
        check(bool(links), f"missing PDF link {title}")
        check(f"(ABSTRACTS.md#{anchor(title)})" in line, f"abstract link {title}")
        if links:
            titles[links[0]] = title
        for key in links:
            record(rows, key, area, title, line)

    for section in abstracts.split("\n## ")[1:]:
        area = section.splitlines()[0]
        areas.append(area)
        for entry in re.split(r"(?m)(?=^####? )", section)[1:]:
            title = entry.splitlines()[0].lstrip("# ")
            links = PDF.findall(entry)
            check(len(links) == 1, f"expected one abstract PDF {title}")
            check(entry.count("> **Abstract.**") == 1, f"abstract text {title}")
            if len(links) != 1:
                continue
            key = links[0]
            if entry.startswith("### "):
                check(titles.get(key) == title, f"catalogue title {title}")
            else:
                check(key not in titles, f"nested companion has a primary row {title}")
            line = next(line for line in entry.splitlines() if PDF.search(line))
            record(papers, key, area, title, line)

    counts = Counter(repo for repo, _ in papers)
    for repo in sorted(set(sources) - counts.keys()):
        check(False, f"active repository absent from portfolio: {repo}")
    for key in sorted(rows.keys() | papers.keys()):
        check(rows.get(key) == papers.get(key), f"catalogue/abstract category or PDF mismatch {key}")
    check(list(dict.fromkeys(rows.values())) == areas, "area order or duplicate heading")
    for name in areas:
        for file, body in [("README", readme), ("ABSTRACTS", abstracts)]:
            front = body.split("\n## " + areas[0] + "\n", 1)[0]
            check(f"](#{anchor(name)})" in front, f"{file} navigation {name}")
    header = f"{len(papers)} preprints including companions · {len(areas)} areas"
    check(header in readme.split("\n## ", 1)[0], f"header should say {header}")
    check(len(areas) > 0 and len(papers) > 0, "empty portfolio")

    charts = re.findall(r"(?ms)^```mermaid\n(.*?)^```", readme)
    check(len(charts) == 1, "expected one Mermaid portfolio map")
    nodes, edges, groups = {}, set(), []
    group = None
    for line in (charts[0] if charts else "").splitlines():
        line = line.strip()
        if match := re.fullmatch(r'subgraph \w+\["(.+)"\]', line):
            group = match[1]
            groups.append(group)
        elif line == "end":
            group = None
        elif match := re.fullmatch(r'(\w+)\["(.+)"\]', line):
            name = match[1]
            check(name not in nodes, f"duplicate map node {name}")
            nodes[name] = group
        elif "-->" in line or ".->" in line:
            edges.update(re.split(r"\s+(?:-->|-\. .+? \.->)\s+", line))
    check(set(groups) == set(areas) and len(groups) == len(areas), "map category headings")
    for dangling in sorted(edges - nodes.keys()):
        check(False, f"undeclared map endpoint {dangling}")
    check("ERG" in nodes, "missing software node ERG")
    nodes.pop("ERG", None)
    for (repo, filename), area in papers.items():
        name = node_id(repo, filename, counts)
        check(nodes.pop(name, None) == area, f"missing or misplaced map node {name} in {area}")
    for extra in nodes:
        check(False, f"unexpected map node {extra}")
    return errors, Counter(papers.values()), len(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="write updated counts and deposit metadata after validation")
    args = parser.parse_args()
    registry = tomllib.loads((PAPERS / "repositories.toml").read_text())
    sources = {row["name"]: PAPERS.parent / row["source"] for row in registry["repository"]
               if row["disposition"] == "active"}
    summary = PAPERS / "summary"
    paths = (summary / "README.md", summary / "ABSTRACTS.md")
    original = tuple(path.read_text() for path in paths)
    bodies = refresh(*original, sources) if args.refresh else original
    errors, counts, repos = audit(*bodies, sources)
    guide_path = summary / "GUIDES.md"
    old_index = guide_path.read_text()
    expected = guide_header(old_index, sum(counts.values()))
    index = GUIDE_HEADER.sub(expected, old_index, count=1) if args.refresh else old_index
    if GUIDE_HEADER.findall(index) != [expected] or expected not in index.split("\n## ", 1)[0]:
        errors.append(f"GUIDES.md header should say {expected}")
    errors.extend(guide_errors(index, summary, sources))
    paths += (guide_path,)
    original += (old_index,)
    bodies += (index,)
    if not errors and args.refresh:
        for path, old, new in zip(paths, original, bodies):
            if new != old:
                path.write_text(new)
                print(f"Updated {path.name}")
    print(f"{sum(counts.values())} preprints · {repos} repositories · {len(counts)} areas")
    for area, count in counts.items():
        print(f"  {count:2}  {area}")
    for error in errors[:10]:
        print("ERROR:", error, file=sys.stderr)
    print(f"FAIL ({len(errors)} findings)" if errors else "PASS")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
