"""Selected proof passages from the shared library pinned by clebsch-rigidity."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen

PAPER = Path.home() / 'src/math-papers/clebsch-rigidity'
LIBRARY = Path.home() / 'src/lean/finitegeom'
PIN = 'f7b974379b91cff98b6399312bf2030d9c2d6f1e'
MANIFEST_HASH = '6d46e7ec4ac603fd1f63daf61c50e3215684513b86d47ec5febd53435dcc7b9d'


def public_blob(path, digest):
    result = subprocess.run(['git', '--no-lazy-fetch', '-C', str(LIBRARY), 'show', f'{PIN}:{path}'],
                            capture_output=True)
    if result.returncode:
        with urlopen(f'https://raw.githubusercontent.com/tavisrudd/finitegeom/{PIN}/{path}',
                     timeout=20) as response:
            data = response.read()
    else:
        data = result.stdout
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'Check the published source of {path}')
    return data.decode()


def declaration(module, text, name):
    # Include blank lines inside a proof but stop before the next top-level command.
    pattern = r'^theorem ' + re.escape(name) + r'\b.*?(?=^\S|\Z)'
    (match,) = re.finditer(pattern, text, re.M | re.S)
    block = match[0].rstrip()
    signature, sep, proof = block.partition(' := by')
    if sep:
        proof = 'by' + proof
    else:
        signature, sep, proof = block.partition(' :=\n')
    assert sep and proof.strip(), name
    first = text.count('\n', 0, match.start()) + 1
    last = first + block.count('\n')
    return dict(name=name, signature=signature, proof=proof.lstrip(),
                url=f'https://github.com/tavisrudd/finitegeom/blob/{PIN}/{module}#L{first}-L{last}')


def claims(nodes):
    pins = json.loads((PAPER / 'FORMAL_COMPANION.json').read_text())
    library, = (a for a in pins['artifacts'] if a['kind'] == 'shared-library')
    assert library['commit'] == PIN
    manifest = json.loads(public_blob(library['manifest'], MANIFEST_HASH))
    assert manifest['roots'] == [library['gate']]
    sources = {s['path']: s['sha256'] for s in manifest['sources']}
    results = {}

    @lru_cache(None)
    def source(path):
        return public_blob(path, sources[path])

    def add(label, coverage, scope, objects, hypotheses, conclusion, cautions, **groups):
        declarations = []
        for module, names in groups.items():
            path = 'RelativeConicArcs/' + module + '.lean'
            declarations.extend(declaration(path, source(path), name) for name in names.split())
        nodes[label].update(coverage=coverage, statusText='Lean · '+coverage)
        cautions += ' Source comparison with finitegeom at '+PIN[:12]+'. The reader does not replay Lean.'
        results[label] = dict(coverage=coverage, scope=scope, declarations=declarations,
                              record=dict(objects=objects, hypotheses=hypotheses,
                                          conclusion=conclusion, cautions=cautions))

    add('thm:rigidity', 'fragment',
        'Containment in a quadratic locus forces the Clebsch hexagon. A second theorem transports the code.',
        'Six points in the projective plane over the field of order eleven.',
        'An arc of size six with all uncovered points in a PlaneQuadraticLocus. The code version also takes six nonzero columns representing distinct points.',
        'Lean gives the implication from (i) to (iii). The column map factors through a row equivalence, a permutation and nonzero coordinate scales.',
        'The reverse implications are separate. The coordinate witness appears in the proof of the syndrome conic.',
        Q11RigiditySpine='isClebschHexagon_of_uncovered_subset_planeConic',
        Q11CodeRigidityBridge='deepHoleLocus_rigidifies_witnessCode')
    add('lem:chord-defect', 'fragment',
        'The six-arc identity follows by eliminating two incidence counts. A geometric proof specializes it to order eleven.',
        'The uncovered count u and counts n1, n2, n3 of points on one, two or three chords.',
        'The algebraic lemma takes the incidence, pair and partition equations as hypotheses. The geometric theorem takes a six-arc in PG(2,11).',
        'For six vertices, u = q² − 14q + 55 − n₃. At order eleven the uncovered and Brianchon counts sum to 22.',
        'These declarations cover the six-arc specialization. The general weighted defect for arbitrary k is outside their scope.',
        ClebschChordDefect='chordDefect_identity_of_moments',
        SixArcDefectBridge='sixArc_uncovered_add_brianchon_card')
    add('lem:six-arc-line-bound', 'complete',
        'Every line contains at most q − 5 uncovered points.',
        'A finite field K and a line of its projective plane, represented by dual coordinates.',
        'Six distinct points forming an arc and 2 ≠ 0 in K.',
        'The number of uncovered points on the given line is bounded by the plane order minus five.',
        'The section variables include a finite field and decidable equality. Lean uses natural-number subtraction.',
        OddSixArcPrismExtraction='sixArc_uncoveredOnLine_card_le_order_sub_five')
    add('cor:conic-filling-window', 'fragment',
        'For a six-arc the prescribed uncovered count factors the concurrence number.',
        'The order q, concurrence count c and uncovered count u.',
        'Supply the six-arc defect equation and u = q + 1. The second lemma assumes q is a prime power and c ≤ 15.',
        'The equality gives c = (q − 6)(q − 9). The coarse candidate orders are 4, 5, 9 and 11.',
        'These arithmetic deductions leave the geometric exclusions and the general field window to other arguments.',
        ClebschChordDefect='chordDefect_equation_of_uncovered_card primePower_candidates_of_chordDefect')
    add('prop:clebsch-family-uncovered', 'fragment',
        'Substituting ten Brianchon points gives the family count.',
        'Field order q, concurrence count c and uncovered count u.',
        'The six-arc identity and c = 10 are supplied.',
        'The uncovered count is q² − 14q + 45.',
        'This calculation uses the geometric inputs as hypotheses. It does not address the associated conic.',
        ClebschChordDefect='clebsch_uncovered_formula')
    add('prop:deep-holes-conic', 'complete',
        'For the displayed order-eleven witness, the distance-three directions form the standard conic and the covering radius is three.',
        'The coordinate witness q11Witness, its columns witnessVec and the standard conic over ZMod 11.',
        'The conic and radius declarations specialize directly to the fixed witness.',
        'The projective distance-three directions coincide with the uncovered points, and for this witness they equal the standard conic.',
        'The formal proof uses checked finite witness data. The paper uses exteriority and a count.',
        Q11Coding='projective_distanceThreeDirections_eq_standardConic witness_code_coveringRadius_three',
        Q11CodeRigidityBridge='uncovered_eq_distanceThreeDirections')
    add('prop:decoding-oracle', 'fragment',
        'The decoder separates the four distances and counts the four ambiguity classes.',
        'Syndromes of the fixed order-eleven parity check.',
        'The distance test accepts every syndrome. Its projective branches require a nonzero vector.',
        'The four classes have 960, 150, 100 and 120 syndromes, with 1, 2, 3 and 20 nearest leaders respectively.',
        'Lean branches on the raw secant index. The separate certificate package for the projective action is outside these excerpts.',
        Q11DecodingSynthesis='totalSyndromeDistance_exact totalSyndromeDistance_zero_iff totalSyndromeDistance_nonzero_branches ambiguity_strata_sound ambiguity_strata_counts distanceThree_leader_count_twenty distanceThree_leaderSupports_eq_allTriples')
    add('cor:decoder-brianchon', 'fragment',
        'The ten directions of index three recover the ten complementary perfect matchings.',
        'Projective representatives and pairs of the six column indices.',
        'The displayed witness and its ten indexed Brianchon directions.',
        'The three weight-two supports at each representative form the indicated perfect matching. The ten matchings complement the five distinguished ones.',
        'This theorem is stated for chosen representatives of the directions.',
        Q11DecodingSynthesis='brianchon_decoder_matching_dictionary')
    add('prop:invariant-support-bipartition', 'fragment',
        'Two orbits of ten triples partition the supports of each distance-three syndrome.',
        'Triples of coordinate positions and the two displayed sets of supports.',
        'The support equality takes a syndrome at distance three. The finite partition and generator calculations have no syndrome parameter.',
        'The two sets are disjoint and exhaustive. An explicit permutation exchanges them.',
        'These declarations use concrete generators. The full automorphism and normalizer assertions require additional arguments.',
        Q11DecodingSynthesis='supportChirality_partition distanceThree_leaderSupports_eq_chiralitySheets supportChirality_generatorOrbits_and_exchange')
    add('thm:conference-two-graphs', 'fragment',
        'Triangle signs survive switching and recover the switching class. Pair balance is equivalent to the conference square identity.',
        'A symmetric signed matrix on six labels, triangle products and the support cubic.',
        'The balance equivalence assumes zero diagonal and off-diagonal entries squaring to one over a commutative ring. The moment identities use the displayed signs.',
        'The three lower signed moments vanish. The difference between the determinant pencil at x and at −x is −4 times the support cubic.',
        'These excerpts start from the matrix and sign data. They omit the construction of the antipodal cover.',
        SupportOrientationHolonomy='pairBalance_iff_sq_five supportSign_eq_triangleProduct supportSign_switching_invariant supportSign_complementary fourPoint_twoGraph_identity supportSign_reconstructs_switchingClass supportMomentTwo_eq_zero supportMomentOne_eq_zero supportMomentZero_eq_zero supportCubic_translation_invariant',
        SupportOrientationDeterminant='determinantPencil_oddPart_eq_supportCubic')
    add('cor:conference-cubic-geometry', 'fragment',
        'The pinned source identifies the six ordinary nodes in characteristic zero. It also computes the integral commutant.',
        'The gradient in five quotient coordinates, six centered node vectors and the odd lattice.',
        'The singular-locus statements here require a characteristic-zero field. The determinant comparison uses a root of t² = t + 1.',
        'Nonzero gradient zeros lie on exactly the six frame lines. The chart Hessians are nonsingular. The lattice-preserving commutant is the order ℤ[√5].',
        'Section 9 describes a broader field result and a specialization to order eleven. The pinned node module requires CharZero for the singular locus and lacks the cited order-eleven specialization. The index calculation alone does not identify the groups.',
        SupportOrientationNodes='supportCubic_singularLocus_eq_frame supportCubic_framePoints_ordinaryNodes derivative_crossGoldenDeterminantLine_eval singularPoints_crossGoldenDeterminant_eq_axisClasses',
        SupportOrientationSymmetry='orientedSupportCubic_index_two',
        SupportOrientationCommutant='oddModule_rationalCommutant_eq_adjoinGoldenOperator oddLattice_integralCommutant_eq_ZsqrtFive')
    return results
