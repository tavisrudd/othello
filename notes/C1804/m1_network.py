"""Published main-paper dependency and declaration indexes. No Lean execution."""
import json
from html import unescape
from pathlib import Path
import re

from pypdf import PdfReader

ROOT = Path.home() / 'src/math-papers/cubic-stabilization-m1'
VERIFY = ROOT / 'verification'
PIN = 'eb11f52fdb7a410cdf31eaaf74179f9b0850867f'
SOURCE = f'https://github.com/tavisrudd/cubic-stabilization-m1/blob/{PIN}/lean/'


def _read(path):
    return path.read_text(encoding='utf-8')


def _statements():
    # The released graph and claim map span three papers. Follow only the
    # primary manuscript's sections, including the appendix with no theorem.
    pdf = PdfReader(ROOT / 'irrationality_after_one_stabilization.pdf')
    anchors = pdf.named_destinations
    section = 0
    appendix = False
    for entry in _read(ROOT / 'cubic_stabilization_m1.tex').splitlines():
        if entry.startswith(r'\appendix'):
            appendix, section = True, 0
        include = re.match(r'\\input\{(sections/[^}]+)\}', entry)
        if not include:
            continue
        section += 1
        body = _read(ROOT / (include[1] + '.tex'))
        if len(re.findall(r'^\\section\{', body, re.M)) != 1:
            raise ValueError(f'Review section counter for {include[1]}')
        pattern = r'\\begin\{(theorem|lemma|proposition|corollary)\}\[([^]]+)\]\s*\\label\{([^}]+)\}'
        for index, (kind, title, label) in enumerate(re.findall(pattern, body), 1):
            prefix = chr(64 + section) if appendix else str(section)
            number = f'{prefix}.{index}'
            anchor = anchors[f'theorem.{number}']
            page = pdf.get_destination_page_number(anchor)
            if page is None or page < 0:
                raise ValueError(f'Missing PDF page for {label}')
            title = title.replace(r'\(V_{14}\)', 'V₁₄')
            yield label, title, f'{kind.title()} {number}', page + 1


def _node(title, number, page=None, coverage='', detail=''):
    return dict(title=title, number=number, page=page, coverage=coverage,
                detail=detail, uses=[], context=[], sources=[])


def extract(article):
    citations = dict(re.findall(r'<li id="bib-([^"]+)">(.*?)</li>',article,re.S))
    graph = _read(VERIFY / 'dependency-graph.dot')
    strengths = dict(re.findall(r'^  "([^"]+)" \[fillcolor="[^"]+", tooltip="([^"]+)"\];$', graph, re.M))
    imports = json.loads(_read(VERIFY / 'imported-sources.json'))['sources']
    bundles = json.loads(_read(VERIFY / 'evidence.json'))['evidence']
    nodes = {key: _node(title, number, page, strengths[key])
             for key, title, number, page in _statements()}
    if len(nodes) != 36:
        raise ValueError('Review main manuscript coverage')
    # The arrows point from prerequisite to user. Keep a pair in both
    # lists if the statement and its proof both cite the prerequisite.
    roles = {'solid': 'uses', 'dashed': 'context', 'dotted': 'sources'}
    for line in graph.splitlines():
        if ' -> ' not in line:
            continue
        edge = re.fullmatch(r'  "([^"]+)" -> "([^"]+)" \[style=(\w+)\];', line)
        if not edge:
            raise ValueError(line)
        src, dest, style = edge.groups()
        if dest not in nodes:
            continue
        if src not in nodes:
            if src in imports:
                ref = imports[src]
                topic = src.split(':')[-1].replace('-', ' ')
                nodes[src] = _node(f'{ref["citation"]} · {topic}', 'Source',
                                   detail=ref['pinpoint'] + '\n\n' + ref['used'])
                entry = citations[ref['citation']]
                nodes[src].update(bib='bib-'+ref['citation'], conventions=ref['conventions'],
                                  citation=unescape(re.sub('<[^>]+>', '', entry)).strip(),
                                  urls=re.findall(r'href="(https://[^"]+)"', entry))
            elif src in bundles:
                nodes[src] = _node('Fano matrices', 'Evidence', detail=bundles[src]['role'])
            else:
                raise ValueError(f'Unresolved prerequisite {src} of {dest}')
        nodes[dest][roles[style]].append(src)
    return nodes


def _split(text):
    # Two signatures also use := inside named arguments, e.g. (K := ℚ).
    depth = 0
    for token in re.finditer(r':=|[(){}\[\]⦃⦄]', text):
        if token[0] == ':=':
            if depth == 0:
                return text[:token.start()].rstrip(), text[token.end():].strip()
        else:
            depth += 1 if token[0] in '({[⦃' else -1
    raise ValueError(f'Missing proof boundary in {text.splitlines()[0]}')


# Short summaries of the published terminal boundaries. The full cautions
# remain verbatim in the claim record, including limitations of the inputs.
SCOPES = {
    'thm:every-cubic': 'The marker obstruction uses supplied geometric and comparison data.',
    'prop:generic-spectral-connection-splitting': 'Formal Sylvester recursion and coefficientwise flatness induction.',
    'lem:A0preserve': 'The argument assumes the connection and pairing data.',
    'prop:rank2-rigidity': 'The connection calculation takes the geometric realization as a premise.',
    'prop:residue-discriminant-exponents': 'Only the second assertion is covered.',
    'lem:faithful-center-base-change': 'The completed-series injection assumes the stated initial forms.',
    'prop:atomic-lowdim': 'The classification induction applies to each supplied center summand.',
    'prop:universal-rank-two-residue': 'Gauge and residue calculation for the supplied block.',
    'cor:v14-one-step': 'The deduction assumes the geometric constructions and birational comparisons.',
    'cor:voisin-separation': 'Fibrewise separation only. The moduli and codimension arguments remain outside the terminal.',
    'cor:fermat-separation': 'The criterion for the supplied predicate is a premise.',
    'cor:coprime-separation': 'The deduction uses a supplied degree predicate and criterion.',
    'thm:marker-ledger': 'The monoid and telescoping arguments operate on supplied data.',
    'prop:qdm-operation-ledgers': 'Even-cohomology restriction and suspension-invariant categorical additivity.',
    'cor:threefold-marker': 'The obstruction tracks every center occurrence. The varieties are supplied.',
    'prop:cubic-block-data': 'Algebraic reduction of supplied matrices. The quantum products are inputs.',
}


def claims(nodes):
    manifest = json.loads(_read(ROOT / 'lean/verification/claims.json'))
    rows = {r['manuscript_label']: r for r in manifest['claims']}
    selected = {}
    for label, node in nodes.items():
        if not node['coverage']:
            continue
        row = rows[label]
        if row['coverage'] != node['coverage'] or bool(row['declarations']) != (row['coverage'] != 'absent'):
            raise ValueError(f'Coverage mismatch for {label}')
        if row['declarations']:
            selected[label] = row
    prefix = manifest['terminal_namespace'] + '.'
    wanted = {full for row in selected.values() for full in row['declarations']}
    found = {}
    for module in manifest['reviewer_modules']:
        path = module.replace('.', '/') + '.lean'
        text = _read(ROOT / 'lean' / path)
        # The published terminals finish just before a doc comment or namespace end.
        for match in re.finditer(r'^theorem (\w+)\b[^\n]*(?:\n[ \t][^\n]*)*', text, re.M):
            full = prefix + match[1]
            if full not in wanted:
                continue
            if full in found or not text[match.end():].lstrip().startswith(('/--', 'end ')):
                raise ValueError(f'Check declaration extent for {full}')
            signature, proof = _split(match[0])
            line = text.count('\n', 0, match.start()) + 1
            found[full] = dict(name=match[1], signature=signature, proof=proof,
                               url=f'{SOURCE}{path}#L{line}')
    result = {}
    for label, row in selected.items():
        record = {k: row[k] for k in ('objects', 'hypotheses', 'conclusion', 'cautions')}
        result[label] = dict(coverage=row['coverage'], scope=SCOPES[label], record=record,
                             declarations=[found[name] for name in row['declarations']])
    return result
