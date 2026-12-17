"""Index explicit references in the public ame-lu manuscript and its proofs."""
import base64
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import subprocess
from urllib.request import urlopen
import re

from pypdf import PdfReader
from ame_manuscript import ROOT, PDF, KINDS, source_text, extract as labels_for, paired

PIN = 'f98b5e02d8c2792d733f908c43c66f9c02a6a3cc'

# Appendix D is a family-level disclosure. No individual terminal or proof
# source is distributed with the paper. Keep its qualifications separate from graph edges.
CORES = {
    'prop:full-weyl-marginal': 'The abstract axis criterion. The concrete marginal argument is in the paper.',
    'lem:pauli-phase-correction': 'Stabilizer-character algebra. The correction of the state ray is in the paper.',
    'cor:transversal-clifford': 'Choi orientation and Clifford closure. The complete encoder argument is in the paper.',
    'cor:relative-intertwiner-rounding': 'Exact line transport, defect invariance and transfer of a supplied threshold and coefficient.',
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
    if key in FRAGMENTS:
        relation = FRAGMENTS[key]['relation']
        node.update(coverage=relation, statusText='Lean · ' + relation, detail=FRAGMENTS[key]['scope'])
    elif kind == 'remark':
        node.update(coverage='remark', statusText='Remark')
    elif key in CORES:
        node.update(coverage='reported_partial_core',
                    statusText='Partial steps reported',
                    detail='Appendix D reports formal work on the following part of this argument. '
                           + CORES[key] + ' The paper does not include a self-contained replay of these steps.')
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


# These four public blobs were compared byte-for-byte with the GitHub
# contents API at this commit. No working-tree or private sources are read.
FORMAL_PIN = 'af763be7ce35be43937f75be20b8f24d03057208'
DIGEST = {
    'EncodedPhaseResidual': '3e7bdf7757a90efcf908a2d914f4b2d2897e57c6cc551bad49a9316f7babcfca',
    'GenericDiagonalTensor': '7a066ccae0835ed334afb09ca5b9ec56d58f5102bec8b71beebe261cc0b35396',
    'HolonomyCentralizer': '54eb17b3cccba774a65bc18bd137cf278da1bc385e5eadd149fe3a4e8fa2fa1d',
    'StabilizerAMERigidity': 'a38117c4d1c23cfd2f51a0f3af194c0f6a04c442255cb7f0c94c508e24aa748f',
}
STATES = (
    'The Lean state supplies an additive projector with prescribed label dimensions, '
    'no small supports and nonzero lift coefficients. Its marginal Weyl expansion is '
    'a field of the structure. The prime-power Weyl construction and these inputs '
    'must be justified for concrete states.'
)

# This is a reader cross-reference, separate from Appendix D's historical
# disclosure. List the exact declarations and distinguish stronger inputs.
FRAGMENTS = {
    'thm:lu-lc-rigidity': dict(
        relation='conditional step',
        scope='The public theorem gives exact Cliffordness once the support ranks, Weyl expansion and relabelled state are supplied. It gives no bound for approximate transport.',
        objects='A Weyl convention, additive stabilizer states on 2m parties and a product of unitary matrices.',
        hypotheses='Assume m ≥ 2 and exact state transport up to a unit phase. For a permutation, provide a bundled state representing the permuted vector.',
        conclusion='Each local matrix is Clifford in the given Weyl convention. The fixed-party corollary reuses the same matrices and phase.',
        cautions=STATES,
        terminals=[
            ('StabilizerAMERigidity', 'additiveStabilizer_all_isClifford_of_permutedLocalAction'),
            ('StabilizerAMERigidity', 'additiveStabilizer_all_isClifford_of_localAction'),
            ('StabilizerAMERigidity', 'additiveStabilizer_locallyUnitaryEquivalent_implies_locallyCliffordEquivalent'),
        ]),
    'prop:stabilizer-ame-support': dict(
        relation='fragment',
        scope='For a bundled additive projector, every retained party reads the full supported label uniquely.',
        objects='A projector P, its supported kernel on S, and the projection to the two local field coordinates at i.',
        hypotheses='The set S has m + 1 parties and contains i. The projector supplies the label-space rank and excludes nonzero labels supported on at most m parties.',
        conclusion='The projection is bijective. Every local label has a unique supported preimage.',
        cautions='This checks a linear-algebra step. The projector structure carries support and rank hypotheses that the paper derives for the physical AME state.',
        terminals=[('StabilizerAMERigidity', 'supportedLocalProjection_bijective')]),
    'lem:diagonal-axes': dict(
        relation='fragment',
        scope='A diagonal flattening detects coordinate axes by purity of a nonzero contraction.',
        objects='A diagonal coefficient array and a complex coordinate vector. The flattening is a two-index array.',
        hypotheses='The coefficients are nonzero. For transport, assume an invertible linear map preserving the nonzero pure-array criterion in both directions.',
        conclusion='Purity is equivalent to lying on a nonzero coordinate axis. The map therefore carries axes to axes.',
        cautions='The transport theorem takes preservation of the purity test as input. The passage from a product map on the full tensor to that test is a separate step.',
        terminals=[
            ('GenericDiagonalTensor', 'diagonalTensorFlattening_pure_iff_coordinateAxis'),
            ('GenericDiagonalTensor', 'coordinateAxes_preserved_of_diagonalTensor_equivalent'),
        ]),
    'prop:marginal-axes': dict(
        relation='related only',
        scope='This public specialization assumes transport of the entire state, a stronger hypothesis than the marginal equality in the proposition.',
        objects='Two bundled additive states, an m + 1 party set, a base party and a retained party.',
        hypotheses='Assume m ≥ 2 and a product of local unitaries carrying one full state to the other up to phase.',
        conclusion='After reindexing the marginal arrays, the retained party’s unitary is Clifford.',
        cautions='This does not establish the marginal-only implication in full. ' + STATES,
        terminals=[
            ('StabilizerAMERigidity', 'additiveStabilizer_marginal_party_isClifford'),
            ('StabilizerAMERigidity', 'additiveStabilizer_reindexedMarginalArray_intertwining'),
        ]),
    'thm:atlas-classification': dict(
        relation='related only',
        scope='Two related results cover generation by minimum supports and a loop test. They do not establish the classification or exact sequence.',
        objects='A supported-subspace profile for a bundled stabilizer projector, and an abstract transition atlas with a base vertex.',
        hypotheses='Use the projector support ranks for generation. In the atlas, assume the local gauges are propagated from the base along the chosen transports.',
        conclusion='Minimum-support subspaces span the label space. For each transition, intertwining is equivalent to the base gauge commuting with the associated loop holonomy.',
        cautions='The paper also needs the physical equivalence, phase correction, exact sequence and prime-field identification of the automorphism group. These declarations do not establish those conclusions.',
        terminals=[
            ('StabilizerAMERigidity', 'minimumSupportSpan_univ_eq_top'),
            ('HolonomyCentralizer', 'transition_intertwines_iff_commute_holonomy'),
        ]),
    'cor:average-leakage-rounding': dict(
        relation='conditional step',
        scope='The public operator-norm step assumes the scalar Gram identity. It does not construct a logical Clifford or establish the rounding radius.',
        objects='Real spectral coordinates, a continuous linear encoding into complex Euclidean space, and a finite list of singular values.',
        hypotheses='The encoded generator has Gram operator equal to c² times the identity with c ≥ 0. The finite-sum inequalities require singular values in [0,1].',
        conclusion='The phase residual is dominated by the generator. Its encoded operator norm is at most c. The scalar leakage and squared-defect sums agree within a factor of two after normalization.',
        cautions='Appendix D leaves the Gram identity for AME encoders, polar optimization, Choi lift, global branch selection and four-party estimate to the paper.',
        terminals=[
            ('EncodedPhaseResidual', 'opNorm_encodedPhaseResidual_le_of_scalar_gram'),
            ('EncodedPhaseResidual', 'norm_phaseResidual_le_generator'),
            ('EncodedPhaseResidual', 'singularValue_leakage_sandwich'),
        ]),
}


def _module(module):
    path = f'RelativeConicArcs/AMELU/{module}.lean'
    checkout = Path.home() / 'src/lean/finitegeom'
    blob = None
    if (checkout / '.git').exists():
        job = subprocess.run(['git', '--no-lazy-fetch', '-C', str(checkout), 'show',
                              f'{FORMAL_PIN}:{path}'], capture_output=True)
        if job.returncode == 0:
            blob = job.stdout
    if blob is None:
        url = f'https://api.github.com/repos/tavisrudd/finitegeom/contents/{path}?ref={FORMAL_PIN}'
        with urlopen(url, timeout=20) as response:
            blob = base64.b64decode(json.load(response)['content'])
    if sha256(blob).hexdigest() != DIGEST[module]:
        raise ValueError(f'Unexpected public source for {module}')
    return path, blob.decode('utf-8')


def _declaration(source, name):
    path, text = source
    matches = list(re.finditer(r'^theorem ' + re.escape(name) + r'\b[^\n]*(?:\n[ \t][^\n]*)*', text, re.M))
    if len(matches) != 1 or not text[matches[0].end():].lstrip().startswith(('/--', 'end ', 'omit ')):
        raise ValueError(f'Check extent of {name}')
    match = matches[0]
    # The Gram hypothesis itself contains a let binding with an assignment.
    boundary = re.search(r' :=(?= by\b|\n  ⟨)', match[0])
    if not boundary:
        raise ValueError(f'Check proof boundary for {name}')
    line = text.count('\n', 0, match.start()) + 1
    return dict(name=name, signature=match[0][:boundary.start()],
                proof=match[0][boundary.end():].lstrip(),
                url=f'https://github.com/tavisrudd/finitegeom/blob/{FORMAL_PIN}/{path}#L{line}')


def claims(nodes):
    modules = {name: _module(name) for name in DIGEST}
    result = {}
    for key, entry in FRAGMENTS.items():
        if nodes[key]['coverage'] != entry['relation']:
            raise ValueError(f'Check public source status for {key}')
        record = {field: entry[field] for field in ('objects', 'hypotheses', 'conclusion', 'cautions')}
        record['cautions'] += (' This is a source comparison with finitegeom at ' + FORMAL_PIN[:12] +
                               '. The reader has not replayed these proofs against the current paper.')
        result[key] = dict(coverage=entry['relation'], scope=entry['scope'], record=record,
                           declarations=[_declaration(modules[m], n) for m, n in entry['terminals']])
    return result
