"""Connections for Clebsch IV. Edges are written out and each is checked against the text.

The paper has two statements. Its proofs run through Sections 2 to 5, so a proof edge is
recorded only where a passage of that proof names the result or relies on it, and every
reference to a source says whether a proof uses it or the introduction only credits it.
"""
from html import unescape
import re

from q13_manuscript import extract as labels, source_text, MAIN, FIELD

STATUS = 'Computer-assisted'
MAIN_NOTE = ('The reductions are proved by hand: the tangent-product and line-moment arguments, the toric construction, '
             'the weighted-pair arguments and the adjoint model of the plane. The rank-28 certificate, the stabilizer and '
             'fixed-point exhaustions, the pair counts and the group census rest on exact computation, with Lean status per step in Table 1.')
SECTIONS = {
    'sec:distance': ('Distance twelve', 'Section 2',
        'Weights eight and ten are excluded by hand, through a clique bound and a line moment. The rank of the clique matrix and the stabilizer leaves rest on exact computation.',
        ['thm:main'], []),
    'sec:minimum-geometry': ('Minimum geometry and weighted pairs', 'Section 3',
        'The 364 minimum words are obtained by transporting an exact exhaustion of the fixed-point domains, by transitivity.',
        ['thm:main'], []),
    'sec:minimum-families': ('One octahedral and three toric families', 'Section 3.1',
        'The toric words are codewords by a discriminant argument done by hand. The octahedral family rests on an exact matching-profile check.',
        ['thm:main'], []),
    'sec:pair-reconstruction': ('Exact arity-two reconstruction', 'Section 3.2',
        'The deductions from the pair table are done by hand. The table itself rests on exact counting.',
        ['thm:main', 'sec:minimum-families'], []),
    'sec:hidden-field': ('The hidden field, spanning, and automorphisms', 'Section 4',
        'The algebra of the relation operators is done by hand. The intersection rows and the rank of B + I rest on exact computation.',
        ['thm:main'], ['sec:pair-reconstruction']),
    'sec:ambient-plane': ('Recovery of the ambient conic plane', 'Section 5',
        'The identification of the Sylow and involution rules with trace polarity is proved by hand in the adjoint model. The group census and the 183-point plane axioms rest on exact computation.',
        ['thm:main'], []),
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
        'The nullity formula (q − 1)²/4 gives dim K = 36, which exact elimination confirms. The module theorem is used only for the descent from the closure, after Proposition 4.1.'),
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

    node(MAIN, 'Minimum words recover the conic plane', 'Theorem 1.1', MAIN_NOTE, STATUS,
         uses=[FIELD, 'eq:weight-ten-moment', 'eq:scheme'], context=['tab:trust'], sources=CITED_BY[MAIN])
    node(FIELD, 'The operator field', 'Proposition 4.1',
         'The cubic identity for B is proved by hand from the parity reductions of the intersection rows. '
         'The rank of B + I and the intersection rows rest on exact computation, with a Lean theorem listed in Table 1.',
         STATUS, uses=['eq:scheme'], sources=CITED_BY[FIELD])
    for key, (title, number, detail, parents, uses) in SECTIONS.items():
        node(key, title, number, detail, STATUS, uses=uses + SECTION_USES.get(key, []), context=parents)
    node('eq:weight-ten-moment', 'The line moment', 'Equation 1',
         'The identity 4n₄ + 12n₆ + 24n₈ + … = 10 − m is proved by hand from incidence counting and pencil parity.', 'Manuscript')
    node('eq:scheme', 'Parity reductions of the intersection rows', 'Equation 2',
         'The mod-two identities of the relation matrices follow by hand from integral rows that exact counting computes at one point.',
         STATUS, uses=['sec:pair-reconstruction'])
    node('tab:trust', 'Proof modes and trust boundaries', 'Table 1',
         'Each step of Theorem 1.1 is marked as a hand reduction, a finite certificate, or Lean.', 'Manuscript')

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


def check(article, nodes):
    """Each recorded edge must be anchored in the manuscript text."""
    assert all(t in nodes for n in nodes.values() for g in ('uses', 'context', 'sources') for t in n[g])
    # Nothing is listed twice, and no pair is related in both directions.
    pairs = set()
    for key, n in nodes.items():
        for g in ('uses', 'context', 'sources'):
            for t in n[g]:
                assert (key, t) not in pairs and (t, key) not in pairs, (key, t)
                pairs.add((key, t))

    def between(a, b=None):
        text = article.split(f'id="{a}"')[1]
        return text.split(f'id="{b}"')[0] if b else text

    intro = between('sec:introduction', 'sec:distance')
    tangent = between('sec:tangent-weight-eight', 'sec:weight-ten')
    moment = between('sec:weight-ten', 'sec:minimum-geometry')
    hidden = between('sec:hidden-field', 'sec:ambient-plane')
    ambient = between('sec:ambient-plane', 'sec:conclusion')
    # Sources: Ball and Lavrauw in the weight-eight argument, the others in the introduction.
    assert 'href="#bib-BallLavrauw2019"' in tangent
    for key in CITED_BY[MAIN]:
        assert f'href="#bib-{key}"' in intro + tangent + between('sec:minimum-geometry', 'sec:hidden-field'), key
    assert 'href="#bib-MadisonWu2012"' in hidden
    assert 'href="#bib-RuddPencil2026"' in between('clebsch-rigidity-from-sparse-shadows')
    # Uses: the weight-ten argument names its moment, Section 4 names the scheme, and the proposition's proof does too.
    assert 'href="#eq:weight-ten-moment"' in moment and 'href="#eq:scheme"' in hidden
    proof = hidden.split('Exact elimination gives')[1].split('The module statement')[0]
    assert 'href="#eq:scheme"' in proof
    # The spanning argument reads the Gram matrices as nonzero scalars of F8^12, which is Proposition 4.1.
    assert 'nonzero scalars' in hidden and r'\F_8^{12}' in hidden
    # Section uses: Section 4 builds on the relation representatives of Section 3.2, Section 5 names Sections 3 and 4.
    assert 'href="#sec:pair-reconstruction"' in hidden
    assert 'href="#sec:minimum-geometry"' in ambient and 'href="#sec:hidden-field"' in ambient
    assert 'Proof modes and trust boundaries for Theorem' in article


def claims(nodes):
    return {}
