"""Visual guide plates for Clebsch VI, attached to the results and sections they illustrate."""
import re
from pathlib import Path

from pencil_manuscript import ROOT, PDF, PFAFFIAN, PROOF
from pencil_manuscript import SYMBOLS  # noqa: F401  (the paper-owned notation map)

ASSETS = 'plates'
EXTRA = 'pencil'
PAPER = Path(__file__).resolve().parents[2] / 'papers/icosahedral-cubic-pencil'

# Printed plate number, tab, title. Plate n is page n+1 of the guide.
STEPS = {
    PROOF: (1, 'Pfaffian', 'Pairings of six indices make a cubic, and the symmetry leaves a pencil of matrices'),
    PFAFFIAN: (2, 'Fibres', 'A horizontal line meets the Pfaffian map three times, and twice at four branch values'),
    'thm:torsor': (3, 'Torsor', 'The three presentations are a torsor under a group of order three, and a permutation sign gives its character'),
    'sec:curves': (4, 'Isogeny', 'The character of the discriminant is that of the kernel of the dual three-isogeny'),
    'thm:marked-period': (5, 'Marked period', 'An even cycle and a swap show why the group is the even subgroup of Γ₀(3)'),
    'thm:one-prime': (6, 'One prime', 'At p = 17 the counts fold onto distances from 5220, and Fricke partners coincide'),
}

LESSONS = {
    PROOF: (
        'The plate pairs the six indices of a skew matrix, counts the 15 matchings, and recalls that ∧²V contains two copies of H. The second panel gives N₀ and N∞ and the Pfaffian of aN₀ + bN∞ in the cubics s and c.',
        'The plate does not show the transvectant formulas or the binary model, which the proof computes. The Pfaffian identity is an exact symbolic calculation checked over seven primes.'),
    PFAFFIAN: (
        'Intersecting the graph of t(ρ) with a horizontal line gives the fibre cubic 3ρ³ + 9tρ² + 9ρ − 5t = 0, and the discriminant 972(3t² + 1)(5t² − 9) marks the four branch values. The table lists the chordal and five-cusp members.',
        'Only real roots and real parameters are drawn; the complex roots are shown at three real parameters as an illustration. Item (5), that a smooth member has no other presentation, is not in the plate.'),
    'thm:torsor': (
        'A fixed set of an affine action is a torsor under the fixed subgroup, so three presentations give a group of order three. The sign of an affine permutation of F₃ is its linear part, and for the fibre cubic that sign is the quadratic character of the discriminant.',
        'The plate shows the algebra after the identification of presentations with fixed classes, which is the argument with instanton bundles in Section 5.1 and is not drawn.'),
    'sec:curves': (
        'The j-invariants of R_z and E_z are exchanged by z ↦ 729/z, and the kernel point of the isogeny has x = 3d(z + 27). The kernel of the dual isogeny has the character of −3(z − 5)(z + 27), which is the character of the presentation translations.',
        'The identification of z ↦ 729/z with the Fricke involution of X₀(3) is the paper’s; the j-function identity is algebra. The comparison of the torsor class with a point of R_z is Theorem 5.3(iii), not shown.'),
    'thm:marked-period': (
        'Two moves on the slope u = y/x of the two-primary gluing generate all six permutations of P¹(F₂) and fix the golden slope ω only when even. With the four lines modulo 3 this gives the degree 4 × 2 = 8 over the j-line.',
        'The plate illustrates the proof, not the integrality arguments for the lattice, which are in the text. The coordinate T = 729/z selects the other elliptic endpoint of plate 4.'),
    'thm:one-prime': (
        'At p = 17 the counts for z = 729, 1 and 9 are 4965, 5475 and 5730. Folding at B = 5220 gives distances 255, 255 and 510, so the distance identifies the Fricke pair 729 and 1 but not which member of it.',
        'The plate is one prime for one list. The theorem chooses the prime after the list and uses Chebotarev’s theorem, which the plate does not show.'),
}

SECTIONS = {
    'paper-start': PFAFFIAN, 'sec:intro': PFAFFIAN, 'sec:main-results': PFAFFIAN, 'sec:idea': PFAFFIAN,
    'sec:trust': PFAFFIAN, 'sec:earlier': PFAFFIAN, 'sec:pencil': PFAFFIAN, 'sec:pfaffian': PFAFFIAN,
    'sec:definitions': PFAFFIAN, 'sec:theorem': PFAFFIAN, PROOF: PROOF, 'sec:fields': 'thm:torsor',
    'sec:modular': 'sec:curves', 'sec:curves': 'sec:curves', 'sec:jacobian': 'sec:curves',
    'sec:siegel': 'sec:curves', 'sec:marking': 'thm:marked-period', 'sec:torsor': 'thm:torsor',
    'sec:fixed-points': 'thm:torsor', 'sec:sections': 'thm:torsor', 'sec:torsor-theorem': 'thm:torsor',
    'sec:special': 'sec:curves', 'sec:cm': 'sec:curves', 'sec:fermat': 'sec:curves', 'sec:klein': 'sec:curves',
    'sec:z27': 'sec:curves', 'sec:recover': 'thm:one-prime', 'sec:open': 'thm:torsor',
    'sec:verification': PFAFFIAN,
}


def profile():
    main = PDF.with_suffix('.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}(?:\[\d+\])?\{(.+)\}$', main, re.M))
    labels = re.findall(r'!\[([^\]]+)\]\(visual_proof/pages/page-(\d+)\.png\)', (PAPER/'README.md').read_text())
    visuals = {}
    for key, (n, tab, title) in STEPS.items():
        alt = labels[n][0]
        if not alt.startswith(f'Plate {n}. '):
            raise ValueError(f'Plate number mismatch {key}')
        intro, lesson = LESSONS[key]
        visuals[key] = dict(tab=tab, title=title, plate=n, alt=alt, intro=intro, lesson=lesson)
    assert [v['plate'] for v in visuals.values()] == list(range(1, len(labels)))
    return dict(directory='../icosahedral-cubic-pencil/', pdf='icosahedral_cubic_pencil.pdf', macros=macros,
                start=PFAFFIAN, sections=SECTIONS | {k: k for k in STEPS},
                notationScopes=['sec:siegel', 'sec:marking', 'sec:klein'],
                products=['hs', 'aN', 'bN', 'uv', 'Ax', 'Bx', 'gU', 'vu'], visuals=visuals, guidePDF='guide.pdf', guidePages=[name for _, name in labels])
