"""Connections for Clebsch VI. Edges are written out and each is checked against the text.

A result's proof is its proof environment, or the subsection that proves Theorem 3.2. An edge from a result
to another result is recorded where its statement or proof names that result or relies on it, a source only
where a passage cites it, and the evidence of a computation through the paper's evidence table. The released
manuscript mentions no formal development, so nothing here claims Lean coverage.
"""
from html import unescape
import re

from pencil_manuscript import extract as labels, source_text, PFAFFIAN, PROOF

PROVED = 'Manuscript'
COMPUTED = 'Computer-assisted'
IMPORTED = 'Imported'

# key: (title, status, note, uses, context, sources). A note is at most two sentences of mathematics.
RESULTS = {
    'thm:A': ('Every member is equivariantly Pfaffian', COMPUTED,
        'This is Theorem 3.2(1)–(3) and (5) in summary: the Pfaffian map of degree three is an exact computation, and the classification of representations is by hand.',
        ['thm:pfaffian'], [], []),
    'thm:B': ('The presentations form a torsor of order three', COMPUTED,
        'The torsor, its order and its Galois module are proved by hand from the instanton description and the discriminant. The class over the field of the parameter is an exact computation.',
        ['thm:torsor'], [], []),
    'thm:C': ('The Jacobian, the Fermat cubic and Klein’s cubic', COMPUTED,
        'The isogeny of the Jacobian comes from the edge maps of a companion paper. The Fermat and Klein locations are proved by hand up to exact computations of one parameter each.',
        ['prop:isogeny', 'prop:fermat', 'thm:klein'], [], []),
    'prop:singular': ('The singular members', IMPORTED,
        'The five singular members are quoted from Paper V. The list is used only in characteristic p ≥ 7.',
        [], [], ['RuddChordal2026']),
    'def:presentation': ('An equivariant Pfaffian presentation', PROVED,
        'A presentation is a six-dimensional representation with an equivariant linear map whose Pfaffian is the cubic. Schur’s lemma reduces equivalence classes with V′ ≅ V to points of a projective space of equivariant maps.',
        [], [], []),
    PFAFFIAN: ('The Pfaffian map has degree three', COMPUTED,
        'Items (1)–(4) are an exact computation in the binary model, checked over seven primes by a second method. Item (5) is a hand classification of the six-dimensional representations.',
        ['eq:pfaffian', 'eq:pfaffian-map', 'eq:discriminant'], ['prop:singular', 'tab:fibres', 'tab:evidence'], []),
    'cor:unirational': ('A second proof of unirationality', PROVED,
        'Every smooth member is Pfaffian by Theorem 3.2(5), and the cited theorem of Ballard, Duncan and Zhang turns an equivariant Pfaffian presentation into unirationality.',
        [PFAFFIAN], [], ['BDZ2026']),
    'rem:singular-members': ('Which members other representations present', PROVED,
        'The classification of Theorem 3.2 shows that the two chordal members come from the other six-dimensional representations. The Segre and conference cubics come from the sum of the two three-dimensional ones.',
        [], [PFAFFIAN], []),
    'rem:chordal-sl2': ('The choice of a chordal member', PROVED,
        'At β = 0 the presentation is the SL₂-equivariant one, so a chordal member amounts to a choice of embedding of the binary icosahedral group in SL₂. The outer automorphism exchanges the two embeddings and the two chordal members.',
        [], ['tab:fibres'], ['RuddChordal2026', 'TschinkelZhang2024']),
    'lem:rational-rho': ('Presentations are the roots of the fibre cubic', PROVED,
        'A descent datum on the space of equivariant maps, compatible with the Pfaffian map, identifies the Galois set of presentations with the roots of the fibre cubic. The identification is unique because a cover with monodromy S₃ has no non-trivial automorphisms.',
        ['eq:pfaffian-map'], [], []),
    'prop:hauptmodul': ('The Hauptmodul and the Fricke involution', IMPORTED,
        'The j-invariants of the two curves and their identification with the modular curve X₀(3) are quoted from companion papers, and the identities are exact computations. The Fricke involution is z ↦ 729/z.',
        [], ['tab:evidence'], ['RuddFamily2026', 'RuddResolvent2026']),
    'prop:isogeny': ('The Jacobian is isogenous to R_z⁵', IMPORTED,
        'The isogeny over the generic member is quoted from the edge maps of a companion paper, and a homomorphism of abelian schemes over a normal base extends it to every smooth member. The point counts for primes up to 23 are evidence only.',
        ['eq:Rz'], ['tab:evidence'], ['RuddSelmer2026', 'ClemensGriffiths', 'FaltingsChai']),
    'prop:equivariant-siegel': ('One elliptic curve governs the pencil', PROVED,
        'Schur’s lemma identifies the centralizer of A₅ with SL₂ and the fixed locus of the Siegel space with the upper half-plane, by hand. The residue description of the cohomology shows the Jacobians of the pencil fill a modular curve.',
        ['prop:isogeny'], [], ['Griffiths1969', 'Hartlieb2023']),
    'thm:marked-period': ('The marked period map', COMPUTED,
        'The integral centralizer is computed from the gluing of the six axes, and its degree 8 over the j-line is compared with the degree of the map from the pencil. The identification of the axis uses the cubic–modular resolvent theorem of a companion paper.',
        ['prop:equivariant-siegel'], [], ['RuddSixAxis2026', 'RuddResolvent2026']),
    'prop:z-determined': ('The isomorphism class determines z', PROVED,
        'If the A₅ subgroups of the automorphism group form one conjugacy class, an isomorphism of smooth members normalizes A₅ and so is induced by PGL₂(F₅), which gives z = z′. Klein’s cubic has two classes.',
        [], ['thm:klein'], ['MatsumuraMonsky']),
    'cor:cm-dense': ('Members with Jacobians of CM type', PROVED,
        'At a CM point of X₀(3) other than z = −27 the member is smooth, so its Jacobian is isogenous to the fifth power of a CM elliptic curve.',
        ['prop:isogeny'], [], ['Hartlieb2023']),
    'lem:fixed-instantons': ('Fixed points are invariant instanton bundles', PROVED,
        'A fixed point of the torsor of Abel–Jacobi classes is not on the surface of lines or on the divisor of pairs of lines, because the irreducible representation has no invariant line and A₅ has no subgroup of index two. An invariant bundle lifts to the binary group, and its resolution is an equivariant presentation.',
        ['imp:open', 'imp:beauville', 'imp:blowup', PFAFFIAN], [], []),
    'prop:no-smooth-branch': ('No smooth member is a branch value', PROVED,
        'The number of presentations equals the order of H¹(A₅, H₁(J, ℤ)), which is constant on the connected smooth locus. A branch value has a smaller reduced fibre, so it is singular.',
        ['prop:equivariant-siegel', 'lem:fixed-instantons', 'imp:open'], [PFAFFIAN], []),
    'thm:torsor': ('The presentation torsor', COMPUTED,
        'Parts (i) and (ii) are proved by hand: the fixed set has three points, the Galois action is by affine permutations of F₃, and its sign is the character of the discriminant of the fibre cubic. Part (iii) rests on exact computation over the function field and at two specializations.',
        ['prop:isogeny', 'lem:fixed-instantons', 'imp:open', PFAFFIAN, 'prop:no-smooth-branch',
         'lem:rational-rho', 'eq:discriminant'], ['tab:evidence'], ['ACMV', 'ClemensGriffiths', 'BlochSrinivas']),
    'cor:specialization': ('Specializing the torsor', PROVED,
        'Over the open set where the member and both curves are smooth the isomorphism of Theorem 5.3(iii) extends, because a finite étale cover of a normal base is the normalization in its generic fibre. At h = 1 both torsors are trivial.',
        ['thm:torsor'], [], []),
    'rem:p2-origin': ('The sections P₁ and P₂', PROVED,
        'The eight rational points of the genus-two curve map to ±P₁ and ±P₂ in R_z. Theorem 5.3(iii) singles out ±P₂, and no geometric reason is known.',
        [], ['thm:torsor'], ['RuddFamily2026']),
    'prop:golden': ('Golden selection', COMPUTED,
        'For each of the twenty gluing kernels an exact Smith normal form computes the fixed group, and order three selects the golden points. This confirms Theorem 5.3(i) against the companion paper’s result.',
        ['thm:torsor'], ['tab:evidence'], ['RuddSixAxis2026']),
    'prop:cm-table': ('Members with CM at both ends', COMPUTED,
        'The six pairs of discriminants compatible with a cyclic three-isogeny are found by hand, and the values of z by a resultant computation.',
        ['prop:hauptmodul', 'tab:cm'], ['tab:evidence'], []),
    'prop:fermat': ('The Fermat cubic', COMPUTED,
        'The member at z = −3 is exhibited by an eigenform argument, and the converse is a computation of H¹(A₅, T) by Shapiro’s lemma. A computer calculation confirms the location.',
        [], ['tab:evidence'], []),
    'thm:klein': ('Klein’s cubic', COMPUTED,
        'The Weil representation of PSL₂(F₁₁) gives an A₅ acting as H, and the member is found by an exact computation over ℚ(ζ₁₁). The two conjugacy classes of A₅ give the two conjugate values of z.',
        ['prop:fermat'], ['tab:evidence'], ['Adler1978']),
    'prop:klein-11': ('Klein’s member modulo 11', COMPUTED,
        'The reduction is arithmetic in F₁₁. The identification of the resulting cubic with the matching-quotient cubic of Paper II is imported, not proved.',
        ['thm:klein'], ['tab:evidence'], ['RuddChordal2026', 'RuddFactorization2026']),
    'rem:hartlieb': ('A lemma of Hartlieb', PROVED,
        'The unique A₅ in C₃ × S₅ acts as 4 ⊕ 1, so the cubic with that automorphism group is not in the pencil. The results of Hartlieb used here do not depend on the lemma.',
        [], [], ['Hartlieb2023']),
    'thm:one-prime': ('Recovering a member from one prime', COMPUTED,
        'The first assertion follows from the isogeny of the Jacobian and an independent open-set argument with Chebotarev’s theorem, by hand. The example at p = 17 is an exact computation.',
        ['prop:isogeny', 'lem:fricke-only'], ['tab:evidence'], ['DLR2017', 'Faltings']),
    'lem:fricke-only': ('Only Fricke partners are isogenous', COMPUTED,
        'The twist is computed in the short equations, and the isogeny classification of rational cyclic isogenies is imported. The uniqueness of the three-line ends in a descent on Y² = U³ − 27 with exact computations.',
        ['tab:cm', 'prop:hauptmodul'], [], ['Lozano', 'SilvermanAEC']),
    'rem:lookup': ('Looking a member up', PROVED,
        'Testing successive good primes terminates by Theorem 7.1. A rational three-line makes every trace divisible by three, and Hasse’s bound then limits the length of the list.',
        ['thm:one-prime'], [], []),
}

OTHER = {
    'eq:pfaffian': ('Equation', 'The Pfaffian of the equivariant pencil', COMPUTED,
        'The coefficients are an exact symbolic computation and are checked over seven primes by a different method.'),
    'eq:pfaffian-map': ('Equation', 'The Pfaffian map', PROVED,
        'It is the quotient of the two coefficients of the previous equation, a rational function of degree three with resultant 2¹⁰·3²·5.'),
    'eq:discriminant': ('Equation', 'The discriminant of the fibre cubic', PROVED,
        'It is a direct substitution, and its square class −3(z − 5)(z + 27) is the character of the dual kernel.'),
    'eq:binary-pfaffian': ('Equation', 'The Pfaffian in the binary model', COMPUTED,
        'Two coefficients are forced by invariance and the others are computed; the two binary cubics have no common root.'),
    'eq:Rz': ('Equation', 'The elliptic curve R_z', IMPORTED,
        'The model of the curve and its three-isogeny to E_z are quoted from companion papers.'),
    'tab:fibres': ('Table', 'Presentations of the special members', COMPUTED,
        'Each row lists the roots of the fibre cubic over the special member.'),
    'tab:cm': ('Table', 'Members with complex multiplication at both ends', COMPUTED,
        'The values of z come from a class-number-one search by resultants.'),
    'tab:evidence': ('Table', 'Evidence for the computational statements', PROVED,
        'Each computational statement of the paper is matched with the script that computes it and, where there is one, the script that checks it independently.'),
    'imp:beauville': ('Item', 'Presentations are instanton bundles', IMPORTED,
        'Linear Pfaffian presentations correspond bijectively to the instanton bundles of the cubic threefold.'),
    'imp:open': ('Item', 'The second Chern class is an open immersion', IMPORTED,
        'The moduli space of instanton bundles embeds in the torsor of Abel–Jacobi classes with image the complement of the divisor of pairs of lines.'),
    'imp:blowup': ('Item', 'The compactified moduli space is a blow-up', IMPORTED,
        'The closure of the moduli space is the blow-up of the torsor along a surface isomorphic to the Fano surface of lines.'),
    PROOF: ('Section', 'Proof of Theorem 3.2', COMPUTED,
        'The basis of equivariant matrices, their Pfaffian and the six-point coordinates are computed explicitly; the classification of the representations is by hand.'),
    'sec:curves': ('Section', 'The curves R_z and E_z', IMPORTED,
        'The model of the curve and the kernel of its three-isogeny are taken from companion papers. The characters of the two kernels are stated here without proof.'),
}
OTHER_EDGES = {
    'eq:binary-pfaffian': ([], [], []), PROOF: (['eq:binary-pfaffian'], [PFAFFIAN], []),
    'sec:curves': (['eq:Rz'], ['prop:hauptmodul'], ['RuddFamily2026', 'RuddSelmer2026', 'Velu']),
    'imp:beauville': ([], [], ['BeauvilleDet', 'BeauvilleVB']),
    'imp:open': ([], [], ['IlievMarkushevich', 'Druel', 'BeauvilleVB']),
    'imp:blowup': ([], [], ['Druel', 'BeauvilleVB']),
}

SOURCES = {
    'ACMV': ('Achter, Casalaina-Martin and Vial · distinguished models', 'Models of intermediate Jacobians',
        'Used in the proof. The model over a finitely generated field makes the Abel–Jacobi map Galois-equivariant, which gives the Galois structure of the fixed group.'),
    'Adler1978': ('Adler · automorphisms of Klein’s cubic', 'Automorphism group',
        'Used in the proof. The automorphism group of Klein’s cubic is PSL₂(F₁₁), so every isomorphism carries the pencil’s A₅ to one of two classes.'),
    'BDZ2026': ('Ballard, Duncan and Zhang · equivariant unirationality', 'Theorems 3.3 and 5.4, Remark 5.6',
        'Used in the corollary. Remark 5.6 is the expectation that Theorem 3.2 proves, and Theorem 3.3 turns a Pfaffian presentation into the unirationality of Theorem 5.4.'),
    'BeauvilleDet': ('Beauville · determinantal hypersurfaces', 'Theorem B and Propositions 8.2, 8.5',
        'Used in the proofs. Part of the correspondence between presentations and instanton bundles.'),
    'BeauvilleVB': ('Beauville · vector bundles on the cubic threefold', 'Proposition 1.1, Corollaries 1.3 and 6.4, Proposition 5.2, Theorem 6.3',
        'Used in the proofs. The correspondence, the openness of the second Chern class and the blow-up description.'),
    'BlochSrinivas': ('Bloch and Srinivas · correspondences and cycles', 'Theorem 1',
        'Used in the proof. Homologically trivial one-cycles on the cubic threefold are algebraically trivial.'),
    'ClemensGriffiths': ('Clemens and Griffiths · the cubic threefold', 'Intermediate Jacobian and Torelli theorem',
        'Used in the proofs. The Jacobian is the Albanese variety of the Fano surface, and the Torelli theorem decides when two members are isomorphic.'),
    'DLR2017': ('Debarre, Laface and Roulleau · lines over finite fields', 'Theorem 4.1',
        'Used in the proof. The third Frobenius polynomial of a smooth cubic threefold is that of the Fano surface with the variable multiplied by p.'),
    'Druel': ('Druel · moduli of rank-two sheaves', 'Corollary 2.6 and Theorem 4.8',
        'Used in the proofs. The second Chern class is an open immersion and the closure is a blow-up.'),
    'Faltings': ('Faltings · finiteness theorems', 'Endomorphism theorem',
        'Used in the proof. Isogenous curves have isomorphic Tate modules, and inequivalent representations follow from the absence of isogenies.'),
    'FaltingsChai': ('Faltings and Chai · degeneration of abelian varieties', 'Proposition I.2.7',
        'Used in the proof. A homomorphism of abelian schemes over a normal base extends from the generic fibre.'),
    'Griffiths1969': ('Griffiths · periods of rational integrals', 'Residue description',
        'Used in the proof. The part of Hodge type (2,1) is the space of linear forms.'),
    'Hartlieb2023': ('Hartlieb · special subvarieties of intermediate Jacobians', 'Proposition 5.7, Remarks 5.8 and Lemma 5.5',
        'Credit and context. The conclusions of Proposition 4.3(2) for the pencil are theirs, and the proof here is direct. Lemma 5.5 is corrected in Remark 6.5.'),
    'IlievMarkushevich': ('Iliev and Markushevich · the Abel–Jacobi map', 'Theorem 3.2 and Corollary 5.1',
        'Used in the proofs. The second Chern class of an instanton bundle embeds the moduli space in the torsor of Abel–Jacobi classes.'),
    'Lozano': ('Lozano-Robledo · torsion points over the rationals', 'Theorem 9.5 and Table 4',
        'Used in the proof. The classification of rational cyclic isogenies limits the degrees that can occur.'),
    'MatsumuraMonsky': ('Matsumura and Monsky · automorphisms of hypersurfaces', 'Automorphisms of cubic threefolds',
        'Used in the proof. Isomorphisms of smooth cubic threefolds are induced by PGL₅.'),
    'RuddChordal2026': ('Rudd · Paper V of the series', 'Section 5, “Singular members” and “Placement”',
        'Credit and context. It gives the list of singular members and identifies c with the triangle cubic. The identification of 2s + 7c with the cubic of Paper II is imported there.'),
    'RuddFactorization2026': ('Rudd · Paper II of the series', 'Matching-quotient cubic',
        'Context only. The identification with the reduction of Klein’s member is not proved here.'),
    'RuddFamily2026': ('Rudd · Selmer rank in a symmetric fifth-power family', 'The curve R_z and the genus-two curve',
        'Used in the definitions. The model of R_z, its isogeny and the sections come from this paper.'),
    'RuddResolvent2026': ('Rudd · the discriminant resolvent', 'Cubic–modular resolvent theorem',
        'Used in the proof. It identifies the elliptic axis in the proof of Theorem 4.4 and the Hauptmodul of Proposition 4.1.'),
    'RuddSelmer2026': ('Rudd · Fano surfaces and a Selmer group', 'Edge maps and Calibration lemma',
        'Used in the proof. The edge maps give the isogeny of the Jacobian with R_z⁵ over the generic member.'),
    'RuddSixAxis2026': ('Rudd · integral divisor products', 'Relative six-axis construction and gluing packet',
        'Used in the proofs. The overlattice of the Jacobian and its gluing kernel at the primes 2 and 3.'),
    'SilvermanAEC': ('Silverman · arithmetic of elliptic curves', 'Section X.4',
        'Used in the proof. Descent by a two-isogeny, and the Kummer map of the Conventions.'),
    'TschinkelZhang2024': ('Tschinkel and Zhang · stable equivariant birationalities', 'Sections 4 and 7',
        'Context only. Pfaffian presentations equivariant for the Schur cover of S₅ and for SL₂(F₁₁).'),
    'Velu': ('Vélu · isogenies between elliptic curves', 'Formulas',
        'Used in the definition. The curve E_z is given by Vélu’s formulas.'),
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
        number = f"{info[key]['kind'].title()} {info[key]['number']}" if key in info and info[key]['kind'] != 'item' else (
            f"Item {info[key]['number']}" if key in info else kind)
        if key in (PROOF, 'sec:curves'):
            number = 'Section ' + {PROOF: '3.3', 'sec:curves': '4.1'}[key]
        node(key, title, number, detail, status, uses, context, sources) if key in info else None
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
    end = re.search(r'<div class="statement"|<h[24] id=|<figure class="table"', rest)
    text = article[start:start+10+(end.start() if end else len(rest))]
    if f'id="proof-{key}"' in article:
        proof = article.split(f'id="proof-{key}"')[1]
        text += proof[:proof.index('class="qed"')]
    return text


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
    # A result names what it uses in its statement or proof, except for these edges that only the argument shows.
    implicit = {('lem:fixed-instantons', 'imp:blowup'), ('lem:rational-rho', 'eq:pfaffian-map'),
                ('prop:cm-table', 'prop:hauptmodul'), ('cor:cm-dense', 'prop:isogeny'),
                ('prop:klein-11', 'thm:klein'), ('prop:golden', 'thm:torsor'),
                ('thm:torsor', 'eq:discriminant'), ('thm:one-prime', 'lem:fricke-only'),
                (PFAFFIAN, 'eq:pfaffian-map'), (PFAFFIAN, 'eq:discriminant'), (PFAFFIAN, 'eq:pfaffian'),
                ('prop:no-smooth-branch', 'prop:equivariant-siegel'), (PFAFFIAN, 'prop:singular'),
                (PFAFFIAN, 'tab:fibres'), ('cor:unirational', PFAFFIAN), ('rem:singular-members', PFAFFIAN)}
    missing = []
    for key, n in nodes.items():
        if 'bib' in n or key not in RESULTS:
            continue
        text = region(article, key)
        for group in ('uses', 'context'):
            for target in n[group]:
                if (key, target) not in implicit and target != 'tab:evidence' and f'href="#{target}"' not in text:
                    missing.append((key, group, target))
        for target in n['sources']:
            if (key, target) not in {('prop:singular', 'bib-RuddChordal2026'),
                                     ('prop:equivariant-siegel', 'bib-Hartlieb2023')} and f'href="#{target}"' not in text:
                missing.append((key, 'sources', target))
    assert not missing, missing
    # Edges that carry no reference link need the phrase of the manuscript that shows them.
    phrases = {
        ('lem:fixed-instantons', 'imp:blowup'): 'unique preimage',
        ('prop:cm-table', 'prop:hauptmodul'): 'solving',
        ('cor:cm-dense', 'prop:isogeny'): 'isogenous to',
        ('prop:klein-11', 'thm:klein'): 'Klein members',
        ('prop:golden', 'thm:torsor'): 'selects the golden points',
        ('lem:rational-rho', 'eq:pfaffian-map'): 'formula',
        ('prop:no-smooth-branch', 'prop:equivariant-siegel'): 'proof of Proposition',
        (PFAFFIAN, 'prop:singular'): 'as reductions of singular members',
        (PFAFFIAN, 'tab:fibres'): 'href="#tab:fibres"',
        ('cor:unirational', PFAFFIAN): 'equivariantly Pfaffian, as',
        ('rem:singular-members', PFAFFIAN): 'count of item',
    }
    assert 'The conclusions of' in article and 'href="#bib-Hartlieb2023"' in article
    for (a, b), phrase in phrases.items():
        scope = region(article, a) + (region(article, PROOF) + article.split('id="tab:evidence"')[1] if a == PFAFFIAN else '')
        assert phrase in scope and b in nodes[a]['uses'] + nodes[a]['context'], (a, b)
    # Evidence: the table names each of these statements.
    table = region(article, 'tab:evidence')
    for key, n in nodes.items():
        if 'tab:evidence' in n['context']:
            assert f'href="#{key}"' in table or f'href="#{key}"' in article.split('id="tab:evidence"')[1], key
    assert 'Proof modes' not in article


def claims(nodes):
    return {}
