# /// script
# dependencies = ["pymupdf>=1.25"]
# ///
"""Audit the published reader backlog. Requires Pandoc with --sandbox.

uv run papers/scripts/reader_batch.py --paper phasor-moments --preview /tmp/reader-trial
Previews are disposable diagnostics. No TeX engine, network, filters or public writes.
"""
import argparse
from collections import Counter
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess

import pymupdf
import paper_routes
from source_map import catalogue, PAGES, PDF


def entries(pages):
    indexed = catalogue(pages)
    for page in paper_routes.pages(pages, "*/index.html"):
        text = page.read_text()
        alias, pdf = PDF.search(text).groups()
        if pdf not in indexed[alias]:
            raise ValueError("catalogue changed")
        yield dict(alias=alias, pdf=pdf, slug=page.parent.name,
                   reader=(page.parent / "read/index.html").is_file(),
                   guide='class="guide"' in text)


def local(root, relative):
    name = Path(relative)
    path = (root / name).resolve()
    if name.is_absolute() or ".." in name.parts or root not in path.parents:
        raise ValueError(f"unsafe source path {relative!r}")
    return path


def expand(root, main):
    """Allow literal local inputs only. Bound cycles, fan-out and expanded bytes."""
    inputs, issues = {}, []
    budget = 8_000_000
    visits = 0

    def load(path, stack):
        nonlocal budget, visits
        visits += 1
        if path in stack or len(stack) >= 16 or visits > 500:
            raise ValueError("recursive or excessive TeX inputs")
        if not path.is_file():
            issues.append("missing " + str(path.relative_to(root)))
            return ""
        budget -= path.stat().st_size
        if budget < 0:
            raise ValueError("TeX input size limit")
        data = path.read_bytes()
        inputs[str(path.relative_to(root))] = sha256(data).hexdigest()
        text = re.sub(r"(?m)(?<!\\)%.*", "", data.decode())

        def include(m):
            name = m[1].strip()
            if not re.fullmatch(r"[\w./ -]+", name):
                issues.append("dynamic input " + name)
                return ""
            if not name.endswith(".tex"):
                name += ".tex"
            return load(local(root, name), stack + (path,))

        return re.sub(r"\\(?:input|include)\s*\{([^{}]+)\}", include, text)

    source = load(main, ())
    if re.search(r"\\(?:input|include|subfile|import)\b", source):
        issues.append("unexpanded input")
    if r"\begin{document}" not in source or r"\end{document}" not in source:
        issues.append("missing document boundaries")
    return source, inputs, issues


DECL = re.compile(r"\\newtheorem\s*\{(\w+)\}\s*(?:\[(\w+)\])?\s*\{([^{}]+)\}(?:\s*\[(\w+)\])?")
EVENT = re.compile(r"\\(section|appendix)\b(?!\*)|\\begin\s*\{(\w+)\}")
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(?:eqref|ref|autoref|pageref)\s*\{([^{}]+)\}")


def statements(source):
    """Only conventional AMS section/global counters. Never infer order from PDF keys."""
    declarations = {m[1]: (m[2] or m[1], m[3], m[4]) for m in DECL.finditer(source)}
    body = source.partition(r"\begin{document}")[2].partition(r"\end{document}")[0]
    section, appendix, counters, rows = 0, False, Counter(), []
    for event in EVENT.finditer(body):
        if event[1] == "appendix":
            section, appendix = 0, True
        elif event[1] == "section":
            section += 1
        elif event[2] in declarations:
            family, title, _ = declarations[event[2]]
            reset = declarations.get(family, (None, None, None))[2]
            key = (family, section if reset else None, appendix if reset else False)
            counters[key] += 1
            sec = chr(64 + section) if appendix and section <= 26 else str(section)
            number = (sec + "." if reset else "") + str(counters[key])
            label = re.match(r"\s*(?:\[(?:[^\[\]]|\[[^\]]*\])*\]\s*)?\\label\s*\{([^{}]+)\}", body[event.end():])
            rows.append(dict(kind=event[2], title=title, number=number,
                             destination=family + "." + number, label=label[1] if label else None,
                             supported=reset in (None, "section")))
    return body, rows


def compare(body, rows, pdf):
    names = pdf.resolve_names()
    pages = [p.get_text() for p in pdf]
    links = Counter(link["nameddest"] for p in pdf for link in p.get_links()
                    if link.get("nameddest"))
    labels = Counter(LABEL.findall(body))
    refs = Counter(REF.findall(body))
    expected = {row["destination"] for row in rows}
    prefixes = {key.split(".")[0] for key in expected} | {"theorem", "lemma", "proposition"}
    seen = {key for key in names if key.partition(".")[0] in prefixes}
    bad_links = []
    # Only repair the simple global sequence when every printed number agrees.
    numbers = {}
    eqs = re.findall(r"\\begin\{equation\}(.*?)\\end\{equation\}", body, re.S)
    if {k for k in names if k.startswith("equation.")} == {
            f"equation.{i+1}" for i in range(len(eqs))}:
        for i, equation in enumerate(eqs, 1):
            dest = f"equation.{i}"
            page = names[dest].get("page", -1)
            keys = LABEL.findall(equation)
            if (not isinstance(page, int) or not 0 <= page < len(pages)
                    or f"({i})" not in pages[page] or len(keys) != 1
                    or labels[keys[0]] != 1 or refs[keys[0]] != links[dest]):
                numbers.clear()
                break
            numbers[keys[0]] = i
    for row in rows:
        dest, label = row["destination"], row["label"]
        index = names.get(dest, {}).get("page")
        row["page"] = index + 1 if isinstance(index, int) and 0 <= index < len(pages) else None
        row["visible"] = bool(row["page"] and re.search(
            re.escape(row["title"]) + r"\s+" + re.escape(row["number"]) + r"(?!\d|\.\d)",
            pages[index]))
        if label and links[dest] != refs[label]:
            bad_links.append(dict(label=label, source=refs[label], pdf=links[dest]))
    return dict(pages=len(pages), statements=rows, equations=numbers, proofs=body.count(r"\begin{proof}"),
                labels=len(labels), duplicate_labels=sorted(k for k in labels if labels[k] > 1),
                missing_targets=sorted(set(refs) - set(labels)),
                destination_delta=sorted(expected ^ seen), statement_link_delta=bad_links,
                unresolved_pdf=any("??" in p for p in pages),
                aligned=bool(rows) and expected == seen and len(rows) == len(expected)
                and all(r["visible"] and r["supported"] for r in rows),
                labeled=bool(rows) and all(labels[r["label"]] == 1 for r in rows))


class Fragments(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.links = Counter()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids[attrs["id"]] += 1
        if tag == "a" and (url := attrs.get("href", "")) and url.startswith("#"):
            self.links[url[1:]] += 1


def render(source, report):
    numbers = report.get("equations", {})
    def anchor(m):
        keys = LABEL.findall(m[0])
        if len(keys) == 1 and keys[0] in numbers and re.fullmatch(r"[\w:.-]+", keys[0]):
            return r"\hypertarget{" + keys[0] + "}{(" + str(numbers[keys[0]]) + ")}\n" + m[0]
        return m[0]

    if numbers:
        source = re.sub(r"\\begin\{equation\}.*?\\end\{equation\}", anchor, source, flags=re.S)
    command = ["pandoc", "--sandbox", "-f", "latex", "-t", "html", "--mathml", "--wrap=none"]
    proc = subprocess.run(command, input=source, capture_output=True, text=True, timeout=20)
    html = proc.stdout if not proc.returncode else ""
    def equation_ref(m):
        if m[2] not in numbers:
            return m[0]
        value = str(numbers[m[2]])
        return m[1] + ("(" + value + ")" if m[3] == "eqref" else value)

    html = re.sub(r'(<a href="#([^"]+)" data-reference-type="(eqref|ref)"[^>]*>)[^<]+(?=</a>)',
                  equation_ref, html)
    report.update(converted=bool(html.strip()), warning=proc.stderr.strip()[:400])
    # Pandoc numbers shared section counters globally. Only repair verified headings.
    headings = {}
    for row in report["statements"]:
        if row["label"]:
            headings[row["label"]] = row["title"] + " " + row["number"]
    if report["aligned"] and report["labeled"]:
        def heading(m):
            return m[1] + escape(headings[m[2]]) if m[2] in headings else m[0]

        html = re.sub(r'(<div id="([^"]+)" class="\w+">\s*<p><strong>)[^<]+(?=</strong>)',
                      heading, html)
        def reference(m):
            return m[1] + escape(headings[m[2]].split()[-1]) if m[2] in headings else m[0]

        html = re.sub(r'(<a href="#([^"]+)" data-reference-type="ref"[^>]*>)[^<]+(?=</a>)',
                      reference, html)
    fragments = Fragments()
    fragments.feed(html)
    report["broken_fragments"] = sorted(k for k in fragments.links if fragments.ids[k] != 1)
    report["duplicate_ids"] = sorted(k for k in fragments.ids if fragments.ids[k] != 1)
    report["missing_labels"] = sorted(set(LABEL.findall(source)) - set(fragments.ids))
    report["inline"] = report["labeled"] and all(fragments.ids[k] == 1 for k in headings)
    return html


def inspect(root, entry):
    repo = local(root.resolve(), entry["alias"])
    pdf = local(repo, entry["pdf"])
    if not pdf.is_file():
        raise ValueError("missing PDF")
    tex = local(repo, str(Path(entry["pdf"]).with_suffix(".tex")))
    if not tex.is_file():
        tex = local(repo, str(Path(entry["pdf"]).parent / "main.tex"))
    if not tex.is_file() and entry["pdf"] == "irrationality_after_one_stabilization.pdf":
        tex = local(repo, "cubic_stabilization_m1.tex")
    source, inputs, issues = expand(tex.parent, tex)
    inputs = {str((tex.parent / key).relative_to(repo)): value for key, value in inputs.items()}
    body, rows = statements(source)
    data = pdf.read_bytes()
    inputs[entry["pdf"]] = sha256(data).hexdigest()
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        stats = compare(body, rows, doc)
    report = dict(entry, inputs=inputs, issues=issues, complete=not issues, **stats)
    html = render(source, report)
    report["candidate"] = (report["complete"] and report["aligned"] and report["inline"]
                           and not any(report[k] for k in ("duplicate_labels", "missing_targets",
                                                           "statement_link_delta", "unresolved_pdf")))
    report["shortlist"] = report["candidate"] and not any(
        report[k] for k in ("warning", "broken_fragments", "duplicate_ids", "missing_labels"))
    return report, html


def preview(folder, report, html):
    # Serve no assets, scripts, forms or external resources, even for malformed input.
    name = escape(report["slug"])
    policy = "default-src 'none'; base-uri 'none'; form-action 'none'; style-src 'unsafe-inline'"
    nav = []
    for row in report["statements"]:
        title = escape(f'{row["title"]} {row["number"]} · PDF p. {row["page"] or "?"}')
        if row["label"] and report["inline"]:
            title = f'<a href="#{escape(row["label"])}">{title}</a>'
        nav.append("<li>" + title + "</li>")
    html = re.sub(r' href="(?!#)[^"]*"', '', html)
    text = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{policy}">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{name}</title>
<style>body{{font:18px/1.55 Georgia,serif;max-width:44em;margin:2em auto;padding:0 1em}}
math[display=block],pre,table{{overflow:auto;display:block}}:target{{background:#fff4bf}}</style>
<p><strong>Private conversion draft.</strong> Check labels, numbering, math, figures,
references and disclosure against the PDF before reuse.</p><h1>{name}</h1>
<p>Statement alignment: {report['aligned']}. Broken fragments: {len(report['broken_fragments'])}.</p>
<ol>{''.join(nav)}</ol>{html}</html>"""
    with (folder / (report["slug"] + ".html")).open("x") as out:
        out.write(text)


def preview_index(folder, reports):
    """Group the review queue by structural readiness, never by publication status."""
    groups = {"Ready for manual comparison": [], "Check conversion warnings and anchors": [],
              "Check statement alignment and inputs": [], "Existing Readers": []}
    for row in reports:
        if not (folder / (row["slug"] + ".html")).exists():
            continue
        rank = 3 if row["reader"] else 0 if row["shortlist"] else 1 if row["candidate"] else 2
        groups[list(groups)[rank]].append(row)
    parts = ['<!doctype html><html lang="en"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             '<title>Reader conversion drafts</title><style>body{font:18px/1.6 Georgia,serif;'
             'max-width:48em;margin:2em auto;padding:0 1em}a{color:#164f93}</style>',
             '<h1>Reader conversion drafts</h1><p>Private previews. Compare each draft with '
             'the PDF before using it. Statement checks alone cannot establish fidelity.</p>']
    for title, rows in groups.items():
        if not rows:
            continue
        parts.append(f'<h2>{title} ({len(rows)})</h2><ol>')
        for row in sorted(rows, key=lambda r: (not r["guide"], r["pages"], r["slug"])):
            label = escape(row["slug"].replace("-", " "))
            guide = " · guide available" if row["guide"] else ""
            parts.append(f'<li><a href="{escape(row["slug"])}.html">{label}</a>'
                         f' · {row["pages"]} pp.{guide}</li>')
        parts.append("</ol>")
    with (folder / "index.html").open("x") as out:
        out.write("\n".join(parts) + "</html>")


def private_dir(path):
    path = path.resolve()
    if Path("/tmp") not in path.parents or Path(__file__).resolve().parents[2] in path.parents:
        raise ValueError("preview requires a new directory under /tmp outside the checkout")
    path.mkdir(mode=0o700)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.home() / "src/math-papers")
    parser.add_argument("--paper", help="exact alias, including companion PDFs")
    parser.add_argument("--preview", type=Path, help="new private directory under /tmp")
    parser.add_argument("--json", action="store_true", help="full per-PDF inventory on stdout")
    args = parser.parse_args()
    if not shutil.which("pandoc"):
        parser.error("pandoc is required")
    selected = [e for e in entries(PAGES) if not args.paper or args.paper == e["alias"]]
    if not selected or not args.root.is_dir():
        parser.error("unknown paper or missing mirror root")
    if args.preview and args.root.resolve() in args.preview.resolve().parents:
        parser.error("preview must be outside the mirror root")
    try:
        output = private_dir(args.preview) if args.preview else None
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    reports = []
    for entry in selected:
        try:
            report, html = inspect(args.root, entry)
        except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired, pymupdf.FileDataError) as exc:
            report, html = dict(entry, error=str(exc)[:300]), ""
        if output and html:
            preview(output, report, html)
        reports.append(report)
    if output:
        preview_index(output, reports)
    if args.json:
        print(json.dumps(reports, ensure_ascii=False, indent=2))
    else:
        todo = [r for r in reports if not r["reader"]]
        print(f"{len(reports)} PDFs, {len(todo)} without readers")
        for key in ("complete", "converted", "aligned", "labeled", "inline", "candidate", "shortlist"):
            print(f"{key}: {sum(bool(r.get(key)) for r in reports)} total, "
                  f"{sum(bool(r.get(key)) for r in todo)} without readers")
        print("For manual review:", ", ".join(r["alias"] for r in todo if r.get("shortlist"))[:400])
        for r in reports[:1] if args.paper else []:
            if not r.get("error"):
                print(f"{r['pages']} pages, {r['labels']} labels, {len(r['broken_fragments'])} broken fragments")
        for r in [r for r in reports if r.get("error")][:5]:
            print(r["slug"], r["error"])
    return int(any(not r.get("converted") for r in reports))


if __name__ == "__main__":
    raise SystemExit(main())
