"""Index explicit references in the public ame-lu manuscript and its proofs."""
from html import unescape
import re

from pypdf import PdfReader
from ame_manuscript import ROOT, PDF, KINDS, source_text, extract as labels_for, paired

PIN = 'f98b5e02d8c2792d733f908c43c66f9c02a6a3cc'

# Appendix D is a family-level disclosure. No individual terminal or proof
# source is distributed. Keep its qualifications separate from graph edges.
CORES = {
    'prop:stabilizer-ame-support': 'Coordinate squeeze and uniqueness of the local labels.',
    'prop:full-weyl-marginal': 'The abstract axis criterion. The concrete marginal argument is in the paper.',
    'prop:marginal-axes': 'The abstract axis criterion. The additive-state marginal composition is in the paper.',
    'lem:pauli-phase-correction': 'Stabilizer-character algebra. The correction of the state ray is in the paper.',
    'thm:atlas-classification': 'Minimum-support generation, the abstract holonomy centralizer and character algebra.',
    'cor:transversal-clifford': 'Choi orientation and Clifford closure. The complete encoder argument is in the paper.',
    'cor:relative-intertwiner-rounding': 'Exact line transport, defect invariance and transfer of a supplied threshold and coefficient.',
    'cor:average-leakage-rounding': 'The encoded norm bound assumes a scalar compressed Gram matrix. The paper proves that identity.',
    'lem:local-generator-isometry': 'The polarized second-moment identity.',
    'thm:two-uniform-discrete': 'The absence of a nonscalar continuous symmetry.',
}

# Only citations actually present within numbered statements, remarks and
# proofs get graph edges. Other citations remain in the full bibliography.
TOPICS = {
    'Tan2026': 'Perfect tensors, quantum MDS codes and symmetries',
    'Wirthmuller2011': 'Finiteness criteria for binary stabilizer codes',
    'EnglbrechtKraus2020': 'Symmetries of qubit stabilizer states',
    'SlowikSawickiMaciazek2021': 'Continuous symmetry with one-party maximal mixing',
    'BraunsteinCaves1994': 'Quantum Fisher information for pure states',
    'JohnsonTicozziViola2017': 'Virtual factors and parent constraints',
    'KaruvadeJohnsonTicozziViola2018': 'Virtual factors and parent constraints',
}


def _node(title, number, page=None):
    return dict(title=title, number=number, page=page, coverage='', statusText='',
                detail='', uses=[], context=[], sources=[])


def _status(node, key, kind):
    if kind == 'remark':
        node.update(coverage='remark', statusText='Remark')
    elif key in CORES:
        conditional = key == 'cor:average-leakage-rounding'
        node.update(coverage='reported_conditional_core' if conditional else 'reported_partial_core',
                    statusText='Conditional step reported' if conditional else 'Partial steps reported',
                    detail='Appendix D reports formal work on the following part of this argument. '
                           + CORES[key] + ' The paper supplies no public replay for these steps.')
    else:
        node.update(coverage='manuscript_only', statusText='Manuscript proof')


def extract(article):
    _, tex = source_text()
    labels = labels_for(tex)
    pdf = PdfReader(PDF)
    anchors = pdf.named_destinations
    nodes = {}
    passages = []
    proof_ids = iter(paired(tex))
    for match in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|remark|proof)\}'
                             r'(?:\[([^]]+)\])?(.*?)\\end\{\1\}', tex, re.S):
        kind, title, body = match.groups()
        if kind == 'proof':
            passages.append((next(proof_ids), 'uses', body))
            continue
        key = re.search(r'\\label\{([^}]+)\}', body)[1]
        number = labels[key]['number']
        page = pdf.get_destination_page_number(anchors[f'theorem.{number}'])
        if page is None or page < 0 or key in nodes:
            raise ValueError(f'Check AME statement {key}')
        title = ' '.join(title.split()).replace(r'\(2\)', '2')
        node = _node(title, f'{kind.title()} {number}', page+1)
        _status(node, key, kind)
        nodes[key] = node
        passages.append((key, 'context', body))
    keys = {k for k, v in labels.items() if v['kind'] in KINDS}
    if nodes.keys() != keys or not CORES.keys() <= keys or len(nodes) != 53:
        raise ValueError('Check AME statement inventory')
    # The opening theorem delegates its proof in the very next sentence.
    if not re.search(r'\\end\{theorem\}\s*Theorem~\\ref\{thm:uniform-transport\} proves this result', tex):
        raise ValueError('Check AME opening theorem reference')
    nodes['thm:quantitative-rounding']['uses'].append('thm:uniform-transport')
    citations = dict(re.findall(r'<li id="bib-([^"]+)">(.*?)</li>', article, re.S))
    locations = {}
    for key, role, body in passages:
        node = nodes[key]
        for ref in re.findall(r'\\ref\{([^}]+)\}', body):
            if ref in keys and ref != key and ref not in node[role]:
                node[role].append(ref)
        for pinpoint, group in re.findall(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}', body):
            for citation in map(str.strip, group.split(',')):
                ref = 'source:' + citation
                if ref not in node['sources']:
                    node['sources'].append(ref)
                where = ('Proof of ' if role == 'uses' else '') + node['number']
                if pinpoint:
                    where += ' · ' + pinpoint.replace('~', ' ').replace('--', '–')
                locations.setdefault(citation, []).append(where)
    for citation, places in locations.items():
        entry = citations[citation]
        node = _node(TOPICS[citation], 'Source')
        node.update(bib='bib-'+citation, citation=unescape(re.sub('<[^>]+>', '', entry)).strip(),
                    urls=re.findall(r'href="(https?://[^"]+)"', entry), conventions=[],
                    detail='Cited in the manuscript\n\n' + '\n'.join(dict.fromkeys(places)))
        nodes['source:'+citation] = node
    return nodes


def claims(nodes):
    """Appendix D reports selected steps but supplies no public Lean artifacts."""
    return {}
