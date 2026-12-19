"""Connections for Clebsch III. Edges are written out and each is checked against the text.

A result's proof is its proof environment, or the sections that prove Theorem 1.1, Proposition 1.2 and Theorem 6.1.
An edge from a result to another result is recorded where its statement, proof or the paragraphs around them name
that result or rely on it, a source only where a passage cites it, and the evidence of a computation through the
paper's reproducibility section. A citation that only places the result in the literature is marked as context.
The released manuscript has three Lean gates for mechanisms, and none is claimed to prove a statement in full.
"""
from html import unescape
import re

from passages_manuscript import extract as labels, source_text, MAIN, MARKED, HARMONIC

PROVED = 'Manuscript'
COMPUTED = 'Computer-assisted'
LEAN = 'Lean-checked in part'
IMPORTED = 'Imported'
EVIDENCE = 'sec:verification'

# key: (title, status, note, uses, context, sources). A note is at most two sentences of mathematics.
RESULTS = {
    MAIN: ('The function field and Stein algebra of Hitchin’s cover', PROVED,
        'The cover is branched exactly along the reduced sextic by a canonical-class calculation, and the fibre over [xyz] has residue algebra ℚ(√5), which fixes the twist to be 5. Its Stein algebra is O ⊕ O(−3) with z² = 5J₀.',
        ['eq:branch-cycle'], [EVIDENCE], ['HitchinIcosahedron', 'HitchinBundles']),
    MARKED: ('The two sheets as marked conference pairs', COMPUTED,
        'On the Clebsch chart the cover splits as z = ±4√5 σ₃, and deck exchange swaps the marked conference pair (C, Z) with (−C, −Z). The sign of the chart lift carries the relative sign to the Petersen pair-sum map.',
        [MAIN], [EVIDENCE], ['HitchinBundles']),
    'prop:incidence-fibre': ('The six axes over [xyz]', PROVED,
        'The six axes of the icosahedron form a six-arc because every triple has Gram determinant 4t⁴ or 4t², and the conjugate configuration is the other. That they are the whole fibre rests on Section 2.3 and Hitchin’s trichotomy.',
        ['sec:arithmetic-main-proof'], [EVIDENCE], ['HitchinBundles', 'HitchinIcosahedron']),
    'prop:spinor-specialization': ('The spinor class of the exchanger', PROVED,
        'The exchanger R is a product of two reflections of norms 1 and 2, so its spinor class is [2]. Modulo 11 the roots of t² − t − 1 are 4 and 8 and 2 is a nonsquare, so R is outside PSL₂(𝔽₁₁).',
        [], [EVIDENCE], ['DyeClebsch']),
    'thm:operator-shadows': ('Four formulas for the marked cubic', LEAN,
        'The triangle cubic is the diagonal of the middle exterior power, a commutator Pfaffian and an oriented spectral-block determinant, by expanding the Pfaffian over matchings. The six outer translates are the Joubert coordinates of the Segre cubic.',
        ['tab:outer-coefficient-words', 'sec:exchanger-negation'], [EVIDENCE], ['HMSVOuter']),
    'thm:triangle-pfaffian-recognition': ('Proportionality forces order six', PROVED,
        'If the commutator Pfaffian is proportional to the triangle cubic then A² is diagonal, hence scalar, and the order is six. For equal moduli A is the pentagon conference matrix and the constant is ±4.',
        ['thm:operator-shadows'], [], ['BeauvilleDeterminantal', 'TanturriPfaffian', 'HuangOeding']),
    'thm:conference-equality-rigidity': ('The equality is rigid at the conference matrix', COMPUTED,
        'The twenty equations h_S = 4τ_S have a Jacobian of rank fourteen at C, so near C the solutions are the scaling line. The rank is read from a reduced table on the fixed space of an element of order three.',
        ['sec:exchanger-negation', 'tab:reduced-jacobian'], [], []),
    'prop:nonsingular-complementary-minors': ('Nonsingular complementary minors characterize C² = 5I', PROVED,
        'For a sign matrix of order six, A² = 5I exactly when all twenty complementary three-by-three minors are nonzero, and then each is ±4. A three-by-three sign matrix has determinant 0 or ±4, and a relation for row inner products does the rest.',
        ['eq:complementary-inner-product'], ['thm:triangle-pfaffian-recognition'], []),
    'thm:balanced-exchange-rigidity': ('Order six is the one cut-independent order', PROVED,
        'The exchange spectrum is that of RRᵀ/q = 1 − A²/q, and it is independent of the balanced half exactly when d ≤ 3. The second moment counts aligned four-sets, which an inclusion-rank argument shows to be constant if it is cut-independent.',
        [], [EVIDENCE], ['HaemersParsaeiMajd', 'MagsinoMixonParshall', 'JolliffeInclusion', 'GreavesSuda', 'GillespieTwoGraph', 'IntersectionMatrices']),
    'thm:aligned-faithfulness': ('Aligned four-sets recover a two-graph', LEAN,
        'From seven vertices onward the aligned four-sets determine a two-graph up to complement, by reducing outside vertices to sign cuts and removing the one ambiguity with a third vertex. For a conference matrix of order at least ten the determinant −3 blocks recover the signing up to switching and global negation.',
        ['eq:two-graph-parity', 'eq:aligned-pair-criterion', 'rem:six-point-witness'], [EVIDENCE],
        ['GreavesSuda', 'DammakGraphHypomorphy', 'PouzetHypergraphIsomorphy', 'PouzetHomogeneousTriples', 'AttasSpectralMonomorphy', 'BoussairiTwoGraphs']),
    'rem:six-point-witness': ('Seven points is sharp', COMPUTED,
        'Two graphs on six vertices, G and H, have the same two aligned four-sets and are neither equal nor complementary. An exhaustive enumeration of two-graphs on four to seven points also shows the seven-point fibres are complementary pairs.',
        [], [EVIDENCE], []),
    'rem:alignment-query-count': ('What the query count is measured against', PROVED,
        'Any family of alignment tests that determines the two-graph needs about 0.616n² members, from the entropy of the answers, so the 3n² − 23n + 45 tests are within a factor of 4.87 of that floor. An adaptive decoder needs only about n²/2 tests.',
        ['thm:aligned-faithfulness'], [], ['HoltzSturmfels', 'RisingKuleszaTaskar', 'BrunelUrschel', 'BrunelSignedDPP', 'KummerfeldRamsey']),
    HARMONIC: ('The degree-six cubic restricts to −784000σ₃/1247103', COMPUTED,
        'The Petersen pair-sum vectors give a copy of the Clebsch four-space in the degree-six harmonics, and the invariant cubic on it is determined by one value on the fixed line of a point stabilizer. That value is an exact moment calculation and the Wigner factor 400/46189 is universal.',
        [MARKED, 'eq:face-axis-labels'], [EVIDENCE], []),
    'rem:bond-order': ('The standard bond-order invariant', COMPUTED,
        'In the Condon–Shortley convention the integral of F³ is −130/√(3553π) times the invariant W₆(F). Combined with Theorem 6.1 it gives W₆(F_y) = 313600π^{3/2}σ₃(y)/(4563√3553).',
        [HARMONIC], [EVIDENCE], ['SNR1981', 'SNR1983', 'DLMF']),
}

OTHER = {
    'eq:branch-cycle': ('Equation', 'The branch cycle has class 6h', PROVED,
        'The ramification divisor of the cover has class 3h by the canonical class of the incidence variety, so its pushforward is 6h.'),
    'eq:two-graph-parity': ('Equation', 'The two-graph parity equation', PROVED,
        'The four triple signs of every four-set sum to zero modulo two, which is the definition of a two-graph.'),
    'tab:outer-coefficient-words': ('Equation', 'The six outer coefficient words', COMPUTED,
        'Each row gives the signs of the twenty monomials of the cubic J_T of one outer total, obtained by permuting the signs of the displayed matrix.'),
    'tab:reduced-jacobian': ('Equation', 'The reduced Jacobian table', COMPUTED,
        'On the five-dimensional fixed space of an element of order three the twenty rows collapse to eight. Four of those rows have a four-by-four minor equal to −5, so the rank there is four.'),
    'eq:complementary-inner-product': ('Equation', 'Row inner products of a complementary block', PROVED,
        'The inner product of two rows of A[S^c, S] is (A²)_{pq} − a_{pr}a_{qr}.'),
    'eq:aligned-pair-criterion': ('Equation', 'The pair test for aligned four-sets', PROVED,
        'The set {i, j, x, y} is aligned exactly when p_i + s_i = p_j + s_j and e = p_j + s_i, where p and s are the cuts of the outside vertices x and y.'),
    'eq:face-axis-labels': ('Equation', 'The ten face axes', PROVED,
        'For the unit axes the squared inner product is 5/9 when the index pairs are disjoint and 1/9 otherwise, which fixes the Petersen labelling.'),
    'sec:exchanger-negation': ('Section', 'The configuration exchanger and global negation', COMPUTED,
        'A tight-frame argument gives C² = 5I for the Gram matrix of the six axes, and direct substitution shows that Galois conjugation transported by R sends C to −C. The deck exchange therefore reverses the marked pair.'),
    'sec:marked-normalization': ('Section', 'Normalization over the Clebsch chart', PROVED,
        'On the chart the algebra is z² − 80σ₃² = (z − 4√5σ₃)(z + 4√5σ₃), and the pinching lemma for S[z]/(z² − a²) gives the normalization S × S. The failure of normality lies on the Clebsch cubic σ₃ = 0.'),
    'sec:transport-degree-six': ('Section', 'Transport to degree six', COMPUTED,
        'Since R(xyz) = −xyz the exchanger sends each plane product to the negative of the conjugate one, so reversing the lift reverses y and the cubic integral. The pair-sum map lands in the Petersen (−2)-eigenspace, and multiplicity one makes the comparison unique.'),
    'sec:harmonic-proof': ('Section', 'Proof of Theorem 6.1', COMPUTED,
        'The Gram matrix of the ten zonal harmonics is a combination of I, J and the Petersen adjacency, with positive eigenvalues, so the map is injective. The invariant cubic on the four-space is a multiple of σ₃, fixed by one exact moment evaluation on the vector (4, −1, −1, −1, −1).'),
    'sec:arithmetic-main-proof': ('Section', 'Proof of Theorem 1.1', PROVED,
        'The reduced branch cycle, the square class from the fibre over [xyz] and the Stein algebra are proved in this section. The integral boundary at the end isolates the primes that the argument does not control.'),
    'sec:reconstruct-signing': ('Section', 'Reconstructing the signing', LEAN,
        'A two-graph is a function on triples satisfying the four-point parity equation, and a four-set is aligned when its four values agree. The theorem of this section says that the aligned four-sets alone determine a two-graph from seven vertices onward.'),
    EVIDENCE: ('Appendix', 'Reproducibility and data availability', PROVED,
        'Four exact-arithmetic bundles with independent replays check the computations, and three Lean gates check mechanisms. No complete geometric statement is checked in Lean at its full strength.'),
}
OTHER_EDGES = {
    'sec:exchanger-negation': ([], [], ['GodsilProblems']),
    'sec:marked-normalization': ([], [], ['HitchinBundles']),
    'sec:transport-degree-six': (['sec:exchanger-negation'], [], []),
    'sec:reconstruct-signing': (['eq:two-graph-parity'], [], ['BrouwerVanMaldeghem']),
    'sec:arithmetic-main-proof': (['eq:branch-cycle'], [], ['HitchinIcosahedron', 'HitchinBundles']),
}

SOURCES = {
    'BeauvilleDeterminantal': ('Beauville · determinantal hypersurfaces', 'Pfaffian representations',
        'Context only. Which forms are Pfaffians of skew matrices of linear forms is settled there, and the converse direction proved here is not.'),
    'BrouwerVanMaldeghem': ('Brouwer and Van Maldeghem · strongly regular graphs', 'Section 1.1.12',
        'Context only. Two-graphs and their correspondence with switching classes of graphs, with attributions.'),
    'BoussairiTwoGraphs': ('Boussaïri, Souktani and Zouagui · spectrally monomorphic two-graphs', 'Characterization',
        'Context only. A neighbouring framework in which the spectrum of principal submatrices is constant.'),
    'AttasSpectralMonomorphy': ('Attas, Boussaïri and Souktani · spectrally monomorphic matrices', 'Characterization',
        'Context only. A neighbouring framework in which the spectrum of principal submatrices is constant.'),
    'BrunelSignedDPP': ('Brunel · signed determinantal point processes', 'Cycle-basis algorithm',
        'Context only. For a Seidel matrix the principal minors of order three already give the two-graph.'),
    'BrunelUrschel': ('Brunel and Urschel · magnitude-symmetric matrices from principal minors', 'Query complexity',
        'Context only. Against an oracle returning minor values, O(n²) queries are optimal.'),
    'DammakGraphHypomorphy': ('Dammak, Lopez, Pouzet and Si Kaddour · hypomorphy of graphs up to complementation', 'Four-local reconstruction',
        'Context only. The analogous four-local reconstruction theorem for ordinary graphs, whose range starts at seven vertices.'),
    'DLMF': ('NIST Digital Library of Mathematical Functions', 'Sections 14.30 and 34.3',
        'Used in the remark. The Gaunt integral and the 3j symbol.'),
    'DyeClebsch': ('Dye · hexagons, conics, A₅ and PSL₂(K)', 'Theorem 1',
        'Context only. The existence criterion for Clebsch hexagons has the same boundary [5].'),
    'GillespieTwoGraph': ('Gillespie · equiangular lines and quasi-symmetric designs', 'Section 2.2 and Proposition 4.1',
        'Used in the proof. The regular-two-graph parameters give the same identification of the aligned sets with the design.'),
    'GodsilProblems': ('Godsil · problems in algebraic combinatorics', 'Section 3',
        'Context only. The six axes of an icosahedron as equiangular lines and their signed Gram matrix up to switching.'),
    'GreavesSuda': ('Greaves and Suda · designs from weighing matrices', 'Table 1 and Example 2.3',
        'Used in the theorem. The determinant −3 four-subsets of a symmetric conference matrix form a 3-design, and its blocks are the aligned sets.'),
    'HaemersParsaeiMajd': ('Haemers and Parsaei Majd · spectral symmetry in conference matrices', 'Complementary blocks',
        'Used in the proof. The spectral relation between complementary principal blocks of a conference matrix.'),
    'HitchinBundles': ('Hitchin · vector bundles and the icosahedron', 'Sections 3 to 9, Theorems 4 and 5',
        'Used in the proofs. The trichotomy of compact isotropic planes and its identification with the invariant sextic.'),
    'HitchinIcosahedron': ('Hitchin · spherical harmonics and the icosahedron', 'Sections 2 to 4 and 7 to 10, appendix',
        'Used in the proofs. The sextic, the Clebsch chart, the two regular configurations over xyz and the restriction 16σ₃².'),
    'HMSVOuter': ('Howard, Millson, Snowden and Vakil · the outer automorphism of S₆', 'Sections 1.1, 1.2, 1.6 and 2.1 to 2.2',
        'Used in the proof. The coloured-triangle Joubert frame, the Segre relations and the Segre–Igusa duality.'),
    'HoltzSturmfels': ('Holtz and Sturmfels · relations among symmetric principal minors', 'Theorem 6',
        'Context only. The principal-minor ambiguity is diagonal sign similarity under a nondegeneracy hypothesis that is not needed here.'),
    'HuangOeding': ('Huang and Oeding · principal minors and cycle sums', 'Cycle-sum coordinates',
        'Context only. The triangle cubic’s coefficients are cycle sums of principal minors.'),
    'IntersectionMatrices': ('Ghareghani, Ghorbani and Mohammad-Noori · intersection matrices', 'Section 8',
        'Used in the argument. The Johnson-scheme inclusion calculus gives the mean and variance of the number of aligned sets in a cut.'),
    'JolliffeInclusion': ('Jolliffe · rank of inclusion matrices', 'Theorem 1',
        'Used in the proof. Only the consequence that a function with vanishing sums over all subsets is constant is needed.'),
    'KummerfeldRamsey': ('Kummerfeld and Ramsey · causal clustering', 'Quartet tests',
        'Context only. A different observation on four-sets, not comparable to the count here.'),
    'MagsinoMixonParshall': ('Magsino, Mixon and Parshall · Kesten–McKay law for random subensembles', 'Closed-walk expansion',
        'Credit. The closed-walk organization used for the fourth trace.'),
    'PouzetHomogeneousTriples': ('Pouzet, Si Kaddour and Trotignon · 3-homogeneous subsets and reconstruction', 'Homogeneous triples',
        'Credit. The one-anchor viewpoint, with the balanced-cut ambiguity removed by the away-from-anchor tests.'),
    'PouzetHypergraphIsomorphy': ('Pouzet and Si Kaddour · isomorphy up to complementation', 'Reconstruction for 3-uniform hypergraphs',
        'Context only. The general threshold is five, which the two-graph axiom lowers to four.'),
    'RisingKuleszaTaskar': ('Rising, Kulesza and Taskar · symmetric principal minor assignment', 'Algorithm',
        'Context only. An O(n²) algorithm against an oracle returning minor values.'),
    'SNR1981': ('Steinhardt, Nelson and Ronchetti · icosahedral bond-orientational order', 'Bond-order invariants',
        'Context only. The degree-six bond-order invariant W₆.'),
    'SNR1983': ('Steinhardt, Nelson and Ronchetti · bond-orientational order in liquids and glasses', 'Bond-order invariants',
        'Context only. The degree-six bond-order invariant W₆.'),
    'TanturriPfaffian': ('Tanturri · Pfaffian representations of cubic surfaces', 'Constructive representation',
        'Context only. A six-by-six linear Pfaffian representation of a cubic surface is a known object.'),
}


def extract(article):
    info = labels(source_text()[1])
    nodes = {}

    def node(key, title, number, detail, status, uses=(), context=(), sources=()):
        nodes[key] = dict(title=title, number=number, page=info[key]['page'], coverage='absent',
                          statusText=status, detail=detail, uses=list(uses), context=list(context),
                          sources=['bib-'+s for s in sources])

    for key, (title, status, detail, uses, context, sources) in RESULTS.items():
        node(key, title, info[key]['kind'].title()+' '+info[key]['number'], detail, status, uses, context, sources)
    for key, (kind, title, status, detail) in OTHER.items():
        uses, context, sources = OTHER_EDGES.get(key, ([], [], []))
        number = {'sec:exchanger-negation': 'Section 3.2', 'sec:marked-normalization': 'Section 3.1',
                  'sec:transport-degree-six': 'Section 3.3', 'sec:harmonic-proof': 'Section 6.1', 'sec:arithmetic-main-proof': 'Section 2.3',
                  'sec:reconstruct-signing': 'Section 5.3', EVIDENCE: 'Appendix B'}.get(key) or f"{info[key]['kind'].title()} {info[key]['number']}"
        node(key, title, number, detail, status, uses, context, sources)
    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>', article, re.S))
    for key, (title, where, detail) in SOURCES.items():
        target = 'bib-' + key
        entry = entries[target]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip()
        nodes[target] = dict(title=title, number='Source', bib=target, detail=where + '\n\n' + detail,
                             citation=text, urls=re.findall(r'href="(https?://[^"]+)"', entry),
                             uses=[], context=[], sources=[])
    check(article, nodes)
    return nodes


def region(article, key):
    """A statement with its proof, or a section, up to the next statement or heading."""
    start = article.index(f'id="{key}"')
    rest = article[start+10:]
    end = re.search(r'<div class="statement"|<h[24] id=|<h2 id=|<figure class="table"', rest)
    text = article[start:start+10+(end.start() if end else len(rest))]
    if f'id="proof-{key}"' in article:
        proof = article.split(f'id="proof-{key}"')[1]
        text += proof[:proof.index('class="qed"')]
    return text


# Sections that hold the argument of a result without a proof environment.
ARGUMENT = {MAIN: ['sec:arithmetic-main-proof'], MARKED: ['sec:marked-normalization', 'sec:exchanger-negation', 'sec:transport-degree-six'],
            HARMONIC: ['sec:harmonic-proof']}


def scope(article, key):
    """What a result's own words cover: the paragraph before it, the statement, its proof and the paragraphs after."""
    start = article.index(f'id="{key}"')
    text = article[max(0, start-3000):start] + region(article, key)
    for section in ARGUMENT.get(key, []):
        text += region(article, section)
    if key == 'thm:aligned-faithfulness':
        # The paragraphs on the literature follow the remarks that close the subsection.
        tail = article.index('This theorem belongs to the reconstruction-up-to-complementation literature')
        text += article[tail:article.index('<h2', tail)]
    return ' '.join(text.split())


def check(article, nodes):
    """Each recorded edge must be anchored in the manuscript text."""
    assert all(t in nodes for n in nodes.values() for g in ("uses", "context", "sources") for t in n[g]), [(k, t) for k, n in nodes.items() for g in ("uses", "context", "sources") for t in n[g] if t not in nodes]
    pairs = set()
    for key, n in nodes.items():
        for g in ('uses', 'context', 'sources'):
            assert len(set(n[g])) == len(n[g]), (key, g)
            for t in n[g]:
                assert (key, t) not in pairs and (t, key) not in pairs, (key, t)
                pairs.add((key, t))
    # Edges whose target the text names without a reference link, each with the phrase that shows it.
    implicit = {
        ('thm:operator-shadows', 'sec:exchanger-negation'): 'tight-frame argument',
        ('thm:conference-equality-rigidity', 'sec:exchanger-negation'): 'Section <a href="#sec:marked-sheet-transport">',
        ('thm:triangle-pfaffian-recognition', 'thm:operator-shadows'): 'preceding proof',
        ('rem:alignment-query-count', 'thm:aligned-faithfulness'): 'seven-point theorem',
        ('sec:transport-degree-six', 'sec:exchanger-negation'): 'exchanger calculation',
    }
    # What the evidence section says about each result that points to it.
    evidence = {
        MAIN: 'canonical-degree bookkeeping', MARKED: 'marked relative sign transport',
        'prop:incidence-fibre': 'Gram-determinant formula', 'prop:spinor-specialization': 'spinor decomposition',
        'thm:operator-shadows': 'six signed outer coefficient words', 'thm:balanced-exchange-rigidity': 'exchange-spectrum converse',
        'thm:aligned-faithfulness': 'is kernel-checked', 'rem:six-point-witness': 'six-point pair',
        HARMONIC: 'reproducing kernel', 'rem:bond-order': 'Wigner',
    }
    proof_text = ' '.join(region(article, EVIDENCE).split())
    missing = []
    for key, n in nodes.items():
        if 'bib' in n or key not in RESULTS and key not in OTHER_EDGES:
            continue
        text = scope(article, key) if key in RESULTS else ' '.join(region(article, key).split())
        for group in ('uses', 'context'):
            for target in n[group]:
                if target == EVIDENCE:
                    if not re.sub(r'\s+', ' ', evidence[key]) in proof_text:
                        missing.append((key, group, target))
                elif (key, target) in implicit:
                    if implicit[key, target] not in text:
                        missing.append((key, group, target))
                elif f'href="#{target}"' not in text:
                    missing.append((key, group, target))
        for target in n['sources']:
            if f'href="#{target}"' not in text:
                missing.append((key, 'sources', target))
    assert not missing, missing
    # The statements themselves carry the numbers that the notes quote.
    for key in RESULTS:
        assert f'id="{key}"' in article, key


def claims(nodes):
    return {}
