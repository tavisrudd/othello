# /// script
# dependencies = ["pymupdf>=1.25", "pylatexenc==2.10"]
# ///
"""Private cycle-power-cusps reader adapter. Run with uv and Pandoc >= 3.

The default command validates the in-memory fragment. --html emits it on stdout.
"""
import argparse
from collections import Counter
from hashlib import sha256
from html import escape, unescape
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

import pymupdf

SCRIPTS = Path(__file__).resolve().parents[3] / "papers/scripts"
sys.path.insert(0, str(SCRIPTS))
import reader_batch as batch
import reader_notation
import json

ALIAS = "cycle-power-cusps"
ROOT = Path.home() / "src/math-papers" / ALIAS
PDF = ROOT / "main.pdf"
FILES = ("main.tex", "disclosure.tex", "main.pdf", "README.md")
HEADINGS = {
    "Two slopes at one ratio": ("sec:slopes", "section.1"),
    "Known formulas and continuity": ("sec:known", "section*.1"),
    "The two progressions": ("sec:progressions", "section.2"),
    "Cancellation of endpoint corrections": ("sec:endpoints", "subsection.2.1"),
    "The Fourier transform near zero": ("sec:fourier", "subsection.2.2"),
    "The constants": ("sec:constants", "subsection.2.3"),
    "Sampling the closed circle": ("sec:sampling", "section.3"),
    "Consequences for the periodic problem": ("sec:periodic", "section.4"),
    "Small support": ("sec:support", "subsection.4.1"),
}
# Proof assignments are editorial, not inferred from the previous theorem.
PROOFS = {
    "thm:cusp": ("Deduction of Theorem 1.1.", "Here"),
    "thm:farey": ("", "Apply (1) at p/b and change variables to get"),
    "lem:sample": ("Proof.", "Order the sample points"),
    "thm:sample": ("Proof of Theorem 1.2.", "At a fixed reduced"),
    "thm:profile": ("Proof.", "The series converges uniformly"),
}
START = r"Apply \eqref{eq:grid} at \(p/b\) and change variables to get"
END = r"This proves Theorem~\ref{thm:farey}."
BIB = re.compile(r"\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})", re.S)
CITE = re.compile(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}")
HEADING = re.compile(r"\\(section|subsection)\*?\{([^}]+)\}")


def snapshot():
    return {name: batch.local(ROOT.resolve(), name).read_bytes() for name in FILES}


def source(files):
    main = files["main.tex"].decode()
    if re.findall(r"\\(?:input|include)\{([^}]+)\}", main) != ["disclosure"]:
        raise ValueError("Check manuscript inputs")
    return main.replace(r"\input{disclosure}", files["disclosure.tex"].decode())


def compact(s):
    # This PDF extracts the title's acute as a spacing accent before the a.
    s = s.replace("´a", "á")
    return "".join(unicodedata.normalize("NFKC", s.replace("’", "'").replace("-\n", "")).split())


def formulas(text):
    """Preserve the complete ordered TeX payload, not just delimiter counts."""
    text = re.sub(r"\\begin\{equation\}\\label\{[^}]+\}", lambda _: r"\[", text)
    text = text.replace(r"\end{equation}", r"\]").replace(
        r"\begin{align*}", r"\[\begin{aligned}").replace(r"\end{align*}", r"\end{aligned}\]")
    return [(m.lastindex, m[m.lastindex].strip()) for m in re.finditer(
        r"\\\((.*?)\\\)|\\\[(.*?)\\\]", text, re.S)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def labels(files=None):
    files = snapshot() if files is None else files
    full = source(files)
    body, statements = batch.statements(full)
    with pymupdf.open(stream=files["main.pdf"], filetype="pdf") as pdf:
        stats = batch.compare(body, statements, pdf)
        names = pdf.resolve_names()
        pages = [compact(p.get_text()) for p in pdf]
        links = Counter(link["nameddest"] for p in pdf for link in p.get_links()
                        if link.get("nameddest"))
        urls = {link["uri"] for p in pdf for link in p.get_links() if link.get("uri")}
    require(stats["labeled"] and stats["aligned"], "Check statement labels and numbers")
    for key in ("statement_link_delta", "duplicate_labels", "missing_targets", "unresolved_pdf"):
        require(not stats[key], f"{key}: {stats[key]}")
    index = {}

    def add(key, kind, number, title, dest):
        require(key not in index and dest in names, f"Check {key} -> {dest}")
        page = names[dest]["page"] + 1
        require(compact(title) in pages[page-1], f"Check {title} on page {page}")
        index[key] = dict(kind=kind, number=number, title=title, page=page, destination=dest)

    for r in statements:
        add(r["label"], r["kind"], r["number"], r["title"]+" "+r["number"], r["destination"])
    require(set(index) == PROOFS.keys(), "Check proof assignments")
    for key, n in stats["equations"].items():
        add(key, "equation", str(n), f"({n})", f"equation.{n}")
    require(set(batch.LABEL.findall(body)) == index.keys(), "Unmapped TeX labels")
    for heading, (key, dest) in HEADINGS.items():
        kind, number = dest.split(".", 1)
        number = "" if "*" in kind else number
        add(key, kind.rstrip("*"), number, (number+" "+heading).strip(), dest)
    for key, (title, opening) in PROOFS.items():
        hits = [i+1 for i, page in enumerate(pages) if compact(title+opening) in page]
        require(len(hits) == 1, f"Check proof locator {key}")
        index["proof-"+key] = dict(kind="proof", page=hits[0], number="", proof=key,
                                   title=title or "Argument for Theorem 2.1")
    require(compact("This proves Theorem 2.1.") in pages[5], "Check end of continuous argument")
    entries = [key for key, _ in BIB.findall(full)]
    for n, key in enumerate(entries, 1):
        add("bib-"+key, "citation", str(n), f"[{n}]", "cite."+key)
    expected = Counter(index[key]["destination"] for key in batch.REF.findall(body))
    expected.update("cite."+key.strip() for _, keys in CITE.findall(body) for key in keys.split(","))
    require(expected == links, f"PDF link discrepancy: {expected-links}, {links-expected}")
    require(urls == set(re.findall(r"\\href\{([^}]+)\}", full)), "PDF bibliography URLs")
    for field in ("pdftitle","pdfauthor","date"):
        value = re.search(field+r"(?:=)?\{([^}]+)\}", full)[1]
        require(compact(value) in pages[0], f"PDF {field} mismatch")
    require(compact(disclosure(files)) in "".join(pages), "PDF disclosure mismatch")
    return index


def disclosure(files):
    heading = r"\section*{AI assistance disclosure}"
    text = files["disclosure.tex"].decode().split(heading)[1].strip()
    readme = files["README.md"].decode().split("## AI assistance\n")[1].split("## ")[0]
    require(" ".join(text.split()) == " ".join(readme.split()), "README disclosure mismatch")
    return text


def article(dest=None, *, files=None):
    """Return the desk fragment. No assets or site writes are needed."""
    files = snapshot() if files is None else files
    index = labels(files)
    main = files["main.tex"].decode()
    title = re.search(r"pdftitle=\{([^}]+)\}", main)[1]
    author, date = [re.search(r"\\"+key+r"\{([^}]+)\}", main)[1] for key in ("author","date")]
    intro, rest = main.split(r"\begin{abstract}")[1].split(r"\end{abstract}")
    body, refs = rest.split(r"\input{disclosure}")
    tags = {}

    def token(html, inline=False):
        key = f"CYCLEMARK{len(tags)}END"
        tags[key] = html
        return key if inline else "\n\n"+key+"\n\n"

    def section(m):
        key = HEADINGS[m[2]][0]
        level = "h2" if m[1] == "section" else "h4"
        return token(f'<{level} id="{key}">{escape(index[key]["title"])}</{level}>')

    def statement(m):
        key = m[2]
        return token(f'<div class="statement" id="{key}" data-for="{key}">'
                     f'<h3><a href="#{key}">{index[key]["title"]}</a></h3>')

    def equation(m):
        key = m[1]
        return token(f'<div class="equation" id="{key}"><div class="expressions">'
                     f'<div>\\[{escape(m[2].strip())}\\]</div></div>'
                     f'<a href="#{key}">{index[key]["title"]}</a></div>')

    def ref(m):
        key = m[2]
        n = index[key]["number"]
        return token(f'<a href="#{key}">{f"({n})" if m[1]=="eqref" else n}</a>', True)

    def cite(m):
        note = ", "+escape(m[1].replace("--","–")) if m[1] else ""
        parts = [f'<a href="#bib-{k}">{index["bib-"+k]["number"]}</a>'
                 for k in map(str.strip,m[2].split(","))]
        return token("["+", ".join(parts)+note+"]", True)

    def begin_proof(key):
        prefix = f'<div class="written" id="proof-{key}" data-for="{key}">'
        heading = PROOFS[key][0]
        if heading and heading != "Proof.":
            number = index[key]["number"]
            heading = heading.replace(number, f'<a href="#{key}">{number}</a>')
        return token(prefix + (f"<h4>{heading}</h4>" if heading else ""))

    body = HEADING.sub(section, body.replace(r"\newpage",""))
    body = re.sub(r"\\begin\{(theorem|lemma)\}\\label\{([^}]+)\}", statement, body)
    body = re.sub(r"\\end\{(?:theorem|lemma)\}", lambda _: token("</div>"), body)
    body = re.sub(r"\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}",
                  equation, body, flags=re.S)
    body = body.replace(r"\begin{align*}",r"\[\begin{aligned}").replace(
        r"\end{align*}",r"\end{aligned}\]")
    # An unheaded argument follows the deduction, not a second proof of the cusp.
    require(body.count(START) == body.count(END) == 1, "Check Theorem 2.1 argument")
    body = body.replace(START, begin_proof("thm:farey")+START).replace(END, END+token("</div>"))
    order = iter(("thm:cusp", "lem:sample", "thm:sample", "thm:profile"))

    def proof(m):
        key = next(order)
        require(m[1] == (None if key in ("lem:sample","thm:profile") else
                         ("Deduction" if key == "thm:cusp" else "Proof")+r" of Theorem~\ref{"+key+"}"),
                f"Check proof association {key}")
        return begin_proof(key)

    body = re.sub(r"\\begin\{proof\}(?:\[([^]]+)\])?", proof, body)
    body = re.sub(r"\\end\{proof\}", lambda _: token(
        '<span class="qed" aria-label="End of proof">□</span></div>'), body)
    body = re.sub(r"\\(eqref|ref)\{([^}]+)\}", ref, body)
    body = CITE.sub(cite, body)
    raw = token(f'<h1 id="paper-start">{escape(title)}</h1>'
                f'<p class="byline">{escape(author)} · {escape(date)}</p>'
                '<div class="reader-feedback">Experimental reader · '
                '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20Cycle%20cusps">'
                'Email feedback</a></div><h4>Abstract</h4>') + intro + body
    raw += token('<h2 id="ai-assistance-disclosure">AI assistance disclosure</h2>'
                 f'<p>{escape(disclosure(files),quote=False)}</p>'
                 '<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in BIB.findall(refs):
        raw += token(f'<li id="bib-{key}">') + entry + token('</li>')
    raw += token('</ol>')
    result = subprocess.run(["pandoc","--sandbox","-f","latex","-t","html","--mathjax",
                             "--wrap=none","--fail-if-warnings"], input=raw,
                            text=True, capture_output=True, timeout=20)
    require(not result.returncode, result.stderr[:300])
    html = re.sub(r"<p>(CYCLEMARK\d+END)</p>", r"\1", result.stdout)
    for key, block in tags.items():
        require(html.count(key) == 1, "Lost markup "+key)
        html = html.replace(key, block)
    fragments = batch.Fragments()
    fragments.feed(html)
    require(all(fragments.ids[k] == 1 for k in index), "Missing or duplicated manuscript landmark")
    require(not (fragments.links.keys()-fragments.ids.keys()), "Dangling reader fragments")
    expected = Counter(batch.REF.findall(main))
    expected.update("bib-"+key.strip() for _, keys in CITE.findall(main) for key in keys.split(","))
    expected.update(k for k,item in index.items() if item["kind"] in ("theorem","lemma","equation"))
    require(expected == fragments.links, f"Reader links {expected-fragments.links}, {fragments.links-expected}")
    require(formulas(main) == formulas(unescape(html)), "Math payload or display mode changed")
    require(Counter(re.findall(r'\\href\{([^}]+)\}', refs)) ==
            Counter(re.findall(r'href="(https://[^"]+)"', html)), "Changed bibliography URL")
    require(html.count('class="qed"') == main.count(r"\end{proof}"), "Check proof endings")
    symbols = reader_notation.glossary(index, [SCRIPTS.parent / ALIAS / "notation/symbols.tex"])
    data = json.dumps(symbols, ensure_ascii=False).replace("</", r"<\/")
    return html + f'<script id="notation" type="application/json">{data}</script>'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true")
    args = parser.parse_args()
    files = snapshot()
    index = labels(files)
    fragment = article(files=files)
    require(files == snapshot(), "Repeat with stable inputs")
    if args.html:
        print(fragment)
    else:
        for name, data in files.items():
            print(name, sha256(data).hexdigest())
        print(dict(Counter(r["kind"] for r in index.values())))
        print("Internal links:", fragment.count('href="#'))
        print("Ordered math payloads:", len(formulas(unescape(fragment))))


if __name__ == "__main__":
    main()
