"""Connections for Clebsch IV. Edges are written out and each is checked against the text.

The paper has two statements. Its proofs run through Sections 2 to 5, so a proof edge is
recorded only where a passage of that proof names the result or relies on it, and every
reference to a source says whether a proof uses it or the introduction only credits it.
"""
from html import unescape
import re

from q13_manuscript import extract as labels, source_text, MAIN, FIELD

STATUS = 'Computer-assisted'
PROOF_MODES = (
    'The paper’s Table 1 divides the proof of Theorem 1.1 into human reductions, exact finite certificates and Lean. '
    'Proved in the text: the tangent-product reduction, the line moment, the conic-pencil construction of the toric words, '
    'the weighted-pair arguments and the adjoint-model identification of the plane. '
    'Rest on exact computation: the rank-28 positive semidefinite certificate, the four line-stabilizer and thirty-three '
    'point-stabilizer leaves in weight ten, the exhaustion of the 56 fixed-point words, the pair counts, the four-anchor '
    'test and the Sylow and involution census, replayed by the programs under verification/.')
LEAN = ('Lean: the manuscript says that its terminals are checked in a separately distributed Lean package, that some '
        'terminals are kernel-checked relative to printed axioms and that others are native evaluation. '
        'The formal package is not part of this release and the Reader records no Lean claim for this statement. '
        'Three transports stay human: projective transitivity and double counting for the 364 words, weighted-pair '
        'equivariance for the polar scheme, and the adjoint trace model for the plane. Segre’s lemma is a cited classical input.')

SECTIONS = {
    'sec:minimum-geometry': ('Minimum geometry and weighted pairs', 'Section 3',
        'Exhausts the fixed-point domains by exact computation and transports the 56 words to all 364 by transitivity. '
        'Part (d) of the proof of Theorem 1.1.', ['thm:main'], []),
    'sec:minimum-families': ('One octahedral and three toric families', 'Section 3.1',
        'The toric words are proved to be codewords by a discriminant argument in the text. The octahedral family is '
        'identified by an exact matching-profile check and a stabilizer computation. Part (e) of the proof of Theorem 1.1.',
        ['thm:main'], []),
    'sec:pair-reconstruction': ('Exact arity-two reconstruction', 'Section 3.2',
        'The concurrence table comes from direct counting on the four orbits, checked by the replay '
        'verification/verify_pair_reconstruction.py. The deductions from it are in the text. '
        'Part (f) of the proof of Theorem 1.1.', ['thm:main', 'sec:minimum-families'], []),
    'sec:hidden-field': ('The hidden field, spanning, and automorphisms', 'Section 4',
        'Reads the relation matrices as operators on K. The intersection rows come from exact counting at one point, the '
        'rank of B + I from exact elimination, and the algebra from the text. Parts (g) and (h) of the proof of Theorem 1.1 '
        'and the proof of Proposition 4.1.', ['thm:main'], ['sec:pair-reconstruction']),
    'sec:ambient-plane': ('Recovery of the ambient conic plane', 'Section 5',
        'The Sylow and involution rules are identified with trace polarity in the adjoint model by a proof in the text. '
        'The group-theoretic census and the 183-point plane axioms are exact finite checks. '
        'Part (i) of the proof of Theorem 1.1.', ['thm:main'], []),
}
SECTION_USES = {'sec:ambient-plane': ['sec:minimum-geometry', 'sec:hidden-field']}

SOURCES = {
    'BallLavrauw2019': ('Ball and Lavrauw · Segre’s lemma of tangents', 'Lemma 27',
        'Used in the proof. The coordinate-free lemma gives h(P,Q,R) = 1 for every triple of a hypothetical weight-eight support, '
        'which produces the seven-clique excluded by the positive semidefinite form.'),
    'DromsMellingerMeyer2006': ('Droms, Mellinger and Meyer · conic LDPC codes', 'Theorem 4.9 and its proof; Table 8',
        'Credit and context. The code family, the interval 8 ≤ d ≤ 12 and the parameters at q = 13 are theirs. '
        'The second-conic construction of low-weight words is due to them, and the paper proves its own discriminant argument for each parameter.'),
    'MadisonWu2012': ('Madison and Wu · binary codes from conics', 'Corollary 5.4 and Theorem 5.1(i)',
        'The nullity formula (q − 1)²/4 gives dim K = 36, which the paper checks independently by exact elimination of rank 42. '
        'The module theorem is used only in the descent paragraph after Proposition 4.1, not in the proof of the proposition.'),
    'MaLiuTian2024': ('Ma, Liu and Tian · quadric codes', 'Table 1', 'Context only. Their table records the same interval for the minimum distance.'),
    'HollmannXiang2006': ('Hollmann and Xiang · the elliptic scheme', 'Sections 3 to 5 and Theorem 5.3',
        'Context and comparison. The paper proves its scheme computations itself. Their cross-ratio formula is used only to give a dictionary between their labels and the paper’s relations A₀ to A₁₂.'),
    'HollmannThesis1982': ('Hollmann · association schemes', 'Master’s thesis',
        'Attribution only: the first description of the scheme.'),
    'Tranchida2024': ('Tranchida · triples of involutions', 'Section 2',
        'Context only. The identification of involutions with off-conic points and of the axis with the polar line is classical; the paper proves it again in the adjoint model.'),
    'RuddPencil2026': ('Rudd · Paper VI of the series', 'Series coda',
        'The coda says that Paper VI studies the pencil of Paper V and that no map to the present construction is asserted.'),
}
CITED_BY = {MAIN: ['BallLavrauw2019', 'DromsMellingerMeyer2006', 'MadisonWu2012', 'MaLiuTian2024',
                   'HollmannXiang2006', 'HollmannThesis1982', 'Tranchida2024'],
            FIELD: ['MadisonWu2012']}


def extract(article):
    info = labels(source_text()[1])
    nodes = {}

    def node(key, title, number, detail, status, uses=(), context=(), sources=()):
        nodes[key] = dict(title=title, number=number, page=info[key]['page'], coverage='absent',
                          statusText=status, detail=detail, uses=list(uses), context=list(context),
                          sources=['bib-'+s for s in sources])

    node(MAIN, 'Minimum words recover the conic plane', 'Theorem 1.1', PROOF_MODES + '\n\n' + LEAN, STATUS,
         uses=[FIELD, 'eq:weight-ten-moment', 'eq:scheme'], context=['tab:trust'],
         sources=CITED_BY[MAIN])
    node(FIELD, 'The operator field', 'Proposition 4.1',
         'Proved in the text from the parity reductions of the intersection rows, with the rank of B + I from exact elimination '
         '(verification/verify_hidden_field.py). Table 1 lists the hidden field and spanning as human algebra, a finite certificate and a Lean theorem. '
         'The manuscript records no Lean statement here that the Reader reproduces.', STATUS,
         uses=['eq:scheme'], context=[MAIN], sources=CITED_BY[FIELD])
    for key, (title, number, detail, parents, uses) in SECTIONS.items():
        node(key, title, number, detail, STATUS, uses=uses + SECTION_USES.get(key, []), context=parents)
    node('eq:weight-ten-moment', 'The line moment', 'Equation 1',
         'The identity 4n₄ + 12n₆ + 24n₈ + … = 10 − m, proved in the text from incidence counting and pencil parity.', 'Manuscript',
         context=[MAIN])
    node('eq:scheme', 'Parity reductions of the intersection rows', 'Equation 2',
         'The mod-two identities of the six relation matrices. They are the parity reductions of integral rows computed at one point '
         'and transported by transitivity on each relation.', STATUS, uses=['sec:pair-reconstruction'], context=[MAIN, FIELD])
    node('tab:trust', 'Proof modes and trust boundaries', 'Table 1',
         'The paper’s own division of the proof of Theorem 1.1 into human reductions, finite certificates and Lean, row by row.',
         'Manuscript', context=[MAIN])

    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>', article, re.S))
    for key, (title, where, detail) in SOURCES.items():
        target = 'bib-' + key
        entry = entries[target]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip().replace(r'\PG', r'\mathrm{PG}')
        nodes[target] = dict(title=title, number='Source', bib=target, detail=where + '\n\n' + detail,
                             citation=text, urls=re.findall(r'href="(https?://[^"]+)"', entry),
                             uses=[], context=[], sources=[])
    check(article, nodes)
    return nodes


def block(article, key, kind='statement'):
    """Every block of one kind owned by a result."""
    return re.findall(rf'<div class="{kind}"(?: data-part="[^"]+")? id="[^"]+" data-for="{re.escape(key)}">(.*?)(?=<div class="(?:statement|written)"|<h[24] id=)',
                      article, re.S)


def check(article, nodes):
    """Each recorded edge must be anchored in the manuscript text."""
    assert all(t in nodes for n in nodes.values() for g in ('uses', 'context', 'sources') for t in n[g])
    intro = article.split('id="sec:introduction"')[1].split('id="sec:distance"')[0]
    proofs = ''.join(block(article, MAIN, 'written'))
    field_proof = ''.join(block(article, FIELD, 'written'))
    # Sources: the proof cites Ball and Lavrauw; the introduction credits the rest.
    assert 'href="#bib-BallLavrauw2019"' in proofs
    for key in CITED_BY[MAIN]:
        assert f'href="#bib-{key}"' in intro + proofs, key
    assert 'href="#bib-MadisonWu2012"' in article.split('id="sec:hidden-field"')[1].split('id="sec:ambient-plane"')[0]
    assert 'href="#bib-RuddPencil2026"' in article.split('id="clebsch-rigidity-from-sparse-shadows"')[1]
    # Uses: the proofs name both equations, and the proposition's proof names the scheme.
    assert 'href="#eq:weight-ten-moment"' in proofs and 'href="#eq:scheme"' in proofs
    assert 'href="#eq:scheme"' in field_proof
    # The spanning part reads the operators as scalars of F8^12, which is Proposition 4.1.
    assert 'nonzero scalars' in proofs and r'\F_8^{12}' in proofs
    # Section uses: the hidden field part builds on the relation representatives of Section 3.2,
    # and the ambient plane part names Sections 3 and 4.
    assert 'href="#sec:pair-reconstruction"' in article.split('id="sec:hidden-field"')[1].split('id="sec:ambient-plane"')[0]
    ambient = article.split('id="sec:ambient-plane"')[1].split('id="sec:boundary"')[0]
    assert 'href="#sec:minimum-geometry"' in ambient and 'href="#sec:hidden-field"' in ambient
    # The table caption names the theorem.
    assert 'Proof modes and trust boundaries for Theorem' in article


def claims(nodes):
    return {}
