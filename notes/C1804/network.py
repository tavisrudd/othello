"""Read the public dependency graph and PDF destinations for the C1804 prototype."""
import json
from pathlib import Path
import re

from pypdf import PdfReader
from source_text import typeset


ROOT = Path(__file__).resolve().parents[2] / "papers/conference-noise-metastability"
VERIFY = ROOT / "verification"

# Bibliography titles in body.tex and bundle descriptions from verification/EVIDENCE.md.
TITLES = {
    "halmos": "Halmos · Two subspaces",
    "bovier": "Bovier et al. · Metastability in reversible diffusion processes I",
    "michel": "Michel · About small eigenvalues of the Witten Laplacian",
    "ten-mode-metastability": "Order-ten symbolic and rational checks",
    "six-mode-dodecahedron": "Order-six dodecahedral network checks",
}


def _statements():
    """Match the shared theorem counter in each section to the PDF's hyperref anchors."""
    pdf = PdfReader(ROOT / "main.pdf")
    destinations = pdf.named_destinations
    body = (ROOT / "body.tex").read_text()
    section = 0
    appendix = False
    for line in body.splitlines():
        if line.startswith(r"\appendix"):
            appendix, section = True, 0
        if line.startswith(r"\section{"):
            section += 1
            counter = 0
        match = re.match(r"\\begin\{(theorem|lemma|proposition)\}\[(.+?)\]\\label\{([^}]+)\}", line)
        if match:
            kind, title, key = match.groups()
            counter += 1
            prefix = chr(64 + section) if appendix else str(section)
            number = f"{prefix}.{counter}"
            anchor = destinations[f"theorem.{number}"]
            page = pdf.get_destination_page_number(anchor)
            if page is None or page < 0:
                raise ValueError(f"Missing PDF destination for {key}")
            yield key, (title.replace(r"\'e", "é"), f"{kind.title()} {number}", page + 1)


def extract():
    """Return IDs with inbound prerequisites, retaining both roles of a repeated edge."""
    statements = dict(_statements())
    imports = json.loads((VERIFY / "imported-sources.json").read_text())["sources"]
    evidence = json.loads((VERIFY / "evidence.json").read_text())["evidence"]
    graph = (VERIFY / "dependency-graph.dot").read_text()
    bibliography = dict(re.findall(r'^\\bibitem\{([^}]+)\} (.*)$',
                                   (ROOT/'body.tex').read_text(), re.M))
    nodes = {}
    for key, attrs in re.findall(r'^  "([^"]+)" \[([^\]]+)\];$', graph, re.M):
        coverage = detail = ""
        page = None
        extra = {}
        if key in statements:
            title, number, page = statements[key]
            coverage = re.search(r'tooltip="([^"]+)"', attrs)[1]
        elif key in imports:
            record = imports[key]
            title, number = TITLES[record["citation"]], "Source"
            citation = bibliography[record["citation"]]
            urls = re.findall(r'\{(https://[^}]+)\}', citation)
            citation = re.sub(r'\\emph\{([^}]+)\}', r'\1', citation.split(r', \href')[0])
            checks = [{k: typeset(v, statements) for k, v in check.items()}
                      for check in record['conventions']]
            extra = dict(bib='bib-'+record['citation'], citation=citation.replace('--', '–').rstrip('.')+'.',
                         urls=urls, conventions=checks)
            detail = typeset(record["pinpoint"] + "\n\n" + record["used"], statements)
        else:
            title, number = TITLES[key], "Evidence"
            detail = evidence[key]["role"]
        nodes[key] = dict(title=title, number=number, coverage=coverage, uses=[],
                          context=[], sources=[], detail=detail, page=page, **extra)
    if nodes.keys() != statements.keys() | imports.keys() | evidence.keys():
        raise ValueError("Graph nodes disagree with the published manuscript and source lists")

    # See verification/dependency_graph.py. Arrows point to the dependent statement.
    roles = {"solid": "uses", "dashed": "context", "dotted": "sources"}
    for line in graph.splitlines():
        if " -> " in line:
            edge = re.fullmatch(r'  "([^"]+)" -> "([^"]+)" \[style=(\w+)\];', line)
            if not edge or edge[1] not in nodes:
                raise ValueError(f"Unknown graph edge {line}")
            nodes[edge[2]][roles[edge[3]]].append(edge[1])
    return {key: nodes[key] for key in [*statements, *imports, *evidence]}
