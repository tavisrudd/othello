"""Visual guide plates for Clebsch IV, attached to the results and sections they illustrate."""
import re

from q13_manuscript import ROOT, source_text, extract, PDF
from q13_manuscript import SYMBOLS  # noqa: F401  (the paper-owned notation map)
from pathlib import Path

ASSETS = 'plates'
EXTRA = 'q13'
PAPER = Path(__file__).resolve().parents[2] / 'papers/q13-passant-code'

# Printed plate number, tab, title. Plate n is page n+1 of the guide.
STEPS = {
    'sec:minimum-families': (1, 'Even words', 'A line missing the first conic meets the second in zero or two points'),
    'sec:pair-reconstruction': (2, 'Pair counts', 'Concurrence eight marks the polar line'),
    'thm:main': (3, 'Parity', 'Pair parity gives the code and a second count separates the relations'),
    'sec:ambient-plane': (4, 'Whole plane', 'Involutions and Sylow subgroups give the plane, conic and polarity'),
}

LESSONS = {
    'sec:minimum-families': (
        'The right-hand panel repeats the discriminant argument of Section 3.1 for the punctured conic Y² = rXZ with r = 2, 5, 11. '
        'The left panel draws a twelve-point set of this kind on the 13 × 13 residue board with the fourteen points at infinity.',
        'The plate proves nothing beyond the algebra. It does not show the octahedral family, which Section 3.1 identifies by a matching profile and a finite check.'),
    'sec:pair-reconstruction': (
        'Fix P = (1:0:2) and Q = (1:0:11). Exactly eight of the 364 minimum supports contain both, and the plate shows the polar line of P as the set of internal points Q with c(P,Q) = 8.',
        'One pair is drawn. The paper obtains the count for every pair from transitivity of PGL(2,13) on each relation, and checks the global pair counts 273, 1092, 546, 546, 546.'),
    'thm:main': (
        'Reducing the pair counts modulo two gives the matrix R with im R = K, and the common-neighbour count d₇ separates the two relations that both have concurrence six.',
        'The plate draws one concurrence-six pair with two common concurrence-seven neighbours, which is the value of d₇ on A₁, and one column of R. The inclusion im R ⊆ K is the identity A₀R = 0 of Section 3.2; equality comes from the rank of R, an exact computation.'),
    'sec:ambient-plane': (4, 'Whole plane', 'Involutions and Sylow subgroups give the plane, conic and polarity'),
}

LESSONS = {
    'sec:minimum-families': (
        'The right-hand panel repeats the discriminant argument of Section 3.1 for the punctured conic Y² = rXZ with r = 2, 5, 11. '
        'The left panel draws a twelve-point set of this kind on the 13 × 13 residue board with the fourteen points at infinity.',
        'The plate proves nothing beyond the algebra. It does not show the octahedral family, which Section 3.1 identifies by a matching profile and a finite check.'),
    'sec:pair-reconstruction': (
        'Fix P = (1:0:2) and Q = (1:0:11). Exactly eight of the 364 minimum supports contain both, and the plate shows the polar line of P as the set of internal points Q with c(P,Q) = 8.',
        'One pair is drawn. The paper obtains the count for every pair from transitivity of PGL(2,13) on each relation, and checks the global pair counts 273, 1092, 546, 546, 546.'),
    'thm:main': (
        'Reducing the pair counts modulo two gives the matrix R with im R = K, and the common-neighbour count d₇ separates the two relations that both have concurrence six.',
        'The plate shows the pair P, Q from the paper’s table and one column of R. The ranks 42 and 36 and the equality im R = K are exact computations as well as the argument in Section 3.2.'),
    'sec:ambient-plane': (
        'A point of the plane is a traceless two-by-two matrix up to scalar. Its square is the scalar Δ(P), which sorts the 183 points into 14 conic points, 78 internal points and 91 external points.',
        'The plate checks one product of involutions modulo 13. The paper’s proof of the full incidence structure is the adjoint-model argument in Section 5 together with an exact census.'),
}

SECTIONS = {
    'paper-start': 'thm:main', 'sec:introduction': 'thm:main', 'sec:distance': 'thm:main',
    'sec:tangent-weight-eight': 'thm:main', 'sec:weight-ten': 'thm:main',
    'sec:minimum-geometry': 'thm:main', 'sec:minimum-families': 'sec:minimum-families',
    'sec:pair-reconstruction': 'sec:pair-reconstruction', 'sec:hidden-field': 'prop:hidden-field',
    'sec:ambient-plane': 'sec:ambient-plane', 'sec:boundary': 'thm:main', 'sec:conclusion': 'thm:main',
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
    return dict(directory='../q13-passant-code/', pdf='passant_code_q13.pdf', macros=macros, start='thm:main',
                sections=SECTIONS | {k: k for k in STEPS},
                notationScopes=['sec:tangent-weight-eight', 'sec:weight-ten', 'sec:minimum-families',
                                'sec:pair-reconstruction'],
                products=['Cv', 'rxz', 'yt', 'zt', 'Ax', 'Bx'],
                visuals=visuals, guidePDF='guide.pdf', guidePages=[name for _, name in labels])
