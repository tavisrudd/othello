"""Read the released compositional-recovery graph, claim map and terminal text."""
from html import unescape
import json
from pathlib import Path
import re

from pypdf import PdfReader

ROOT = Path.home() / 'src/math-papers/compositional-recovery'
VERIFY = ROOT / 'verification'
PIN = '258ea2e422269c9b19264c7f561ca3fbf3d2790e'
SOURCE = f'https://github.com/tavisrudd/compositional-recovery/blob/{PIN}/lean/'
TERMINALS = 'TavisRuddFiniteGeom/Papers/RecoveryStructures/AssociatedNestedCodePair.lean'


def _rows():
    manifest = json.loads((ROOT / 'lean/verification/claims.json').read_text())
    rows = {r['manuscript_label']: r for r in manifest['claims']}
    if len(rows) != len(manifest['claims']) or len(rows) != 33:
        raise ValueError('Check recovery claim inventory')
    return rows


def _node(title, number, page=None, coverage='', detail=''):
    return dict(title=title, number=number, page=page, coverage=coverage,
                detail=detail, uses=[], context=[], sources=[])


def _statements():
    # Use the same section counters as the rendered manuscript, and look up
    # physical pages via the published PDF's own theorem destinations.
    import recovery_manuscript
    _, source = recovery_manuscript.source_text()
    labels = recovery_manuscript.extract(source)
    pdf = PdfReader(ROOT / 'compositional_recovery.pdf')
    anchors = pdf.named_destinations
    pattern = (r'\\begin\{(theorem|lemma|proposition|corollary)\}\[([^]]+)\]'
               r'\s*\\label\{([^}]+)\}\s*\\coverage\{([^}]+)\}')
    for kind, title, key, coverage in re.findall(pattern, source):
        number = labels[key]['number']
        page = pdf.get_destination_page_number(anchors[f'theorem.{number}'])
        if page is None or page < 0:
            raise ValueError(f'Missing PDF destination for {key}')
        yield key, _node(' '.join(title.split()), f'{kind.title()} {number}', page + 1, coverage)


def extract(article):
    nodes = dict(_statements())
    rows = _rows()
    if nodes.keys() != rows.keys():
        raise ValueError(f'Check recovery statements: {nodes.keys() ^ rows.keys()}')
    citations = dict(re.findall(r'<li id="bib-([^"]+)">(.*?)</li>', article, re.S))
    imports = json.loads((VERIFY / 'imported-sources.json').read_text())['sources']
    graph = (VERIFY / 'dependency-graph.dot').read_text()
    vertices = set(re.findall(r'^  "([^"]+)" \[fillcolor=', graph, re.M))
    if vertices != rows.keys():
        raise ValueError('Published graph and claim labels differ')
    roles = {'solid': 'uses', 'dashed': 'context', 'dotted': 'sources'}
    for line in graph.splitlines():
        if ' -> ' not in line:
            continue
        edge = re.fullmatch(r'  "([^"]+)" -> "([^"]+)" \[style=(\w+)\];', line)
        if not edge:
            raise ValueError(line)
        src, dest, style = edge.groups()
        if dest not in rows or src not in rows and src not in imports:
            raise ValueError(f'Unresolved dependency {src} → {dest}')
        if src not in nodes:
            ref = imports[src]
            key = ref['citation']
            topic = src.split(':')[-1].replace('-', ' ')
            entry = citations[key]
            nodes[src] = _node(f'{key} · {topic}', 'Source',
                               detail=ref['pinpoint'] + '\n\n' + ref['used'])
            nodes[src].update(bib='bib-'+key, conventions=ref['conventions'],
                              citation=unescape(re.sub('<[^>]+>', '', entry)).strip(),
                              urls=re.findall(r'href="(https?://[^"]+)"', entry))
        nodes[dest][roles[style]].append(src)
    # The registered examples have no incoming or outgoing proof edges.
    return nodes


def claims(nodes):
    rows = _rows()
    selected = {}
    for label, row in rows.items():
        if row['status'] != nodes[label]['coverage'] or bool(row['terminals']) != (row['status'] != 'absent'):
            raise ValueError(f'Coverage mismatch for {label}')
        if row['terminals']:
            selected[label] = row
    if set(selected) != {'prop:associated-pair'}:
        raise ValueError('Review the recovery terminal scope')
    label, row = next(iter(selected.items()))
    text = (ROOT / 'lean' / TERMINALS).read_text()
    prefix = json.loads((VERIFY / 'formal-boundary.json').read_text())['terminal_namespace']
    declarations = {}
    for match in re.finditer(r'^theorem (\w+)\b[^\n]*(?:\n[ \t][^\n]*)*', text, re.M):
        name = match[1]
        full = prefix + name
        if full not in row['terminals']:
            continue
        if full in declarations or not text[match.end():].lstrip().startswith(('/--', 'end\n')):
            raise ValueError(f'Check extent of {full}')
        signature, sep, proof = match[0].partition(':= by')
        if not sep:
            raise ValueError(f'Check proof boundary of {full}')
        line = text.count('\n', 0, match.start()) + 1
        declarations[full] = dict(name=name, signature=signature.rstrip(), proof='by'+proof,
                                  url=f'{SOURCE}{TERMINALS}#L{line}')
    record = {k: row[k] for k in ('objects', 'hypotheses', 'conclusion', 'cautions')}
    return {label: dict(coverage=row['status'], scope=row['statement'], record=record,
                        declarations=[declarations[key] for key in row['terminals']])}
