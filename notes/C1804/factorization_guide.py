"""Visual guide plates for Clebsch II, attached to the results and sections they illustrate."""
import re
from pathlib import Path

from factorization_manuscript import ROOT, PDF, MAIN
from factorization_manuscript import SYMBOLS  # noqa: F401  (the paper-owned notation map)
from factorization_manuscript import assembled
from factorization_scopes import NOTATION_SCOPES

ASSETS = 'plates'
EXTRA = 'factorization'
PAPER = ROOT

SWITCH = 'prop:matching-secant-quotient'
HADAMARD = 'prop:radical-hadamard'
CUBIC = 'thm:balanced-cubic'
COMPLETE = 'thm:balanced-orbit-completeness'
FIXED = 'thm:fixed-line-chow-rigidity'

# Printed plate number, tab, title. Plate n is page n+1 of the guide.
STEPS = {
    SWITCH: (1, 'Restriction', 'Switching the pairs changes the secant products but not their restriction to the conic'),
    MAIN: (2, 'Trade', 'Equal low-degree moments are a signed relation among the columns of the evaluation matrix'),
    HADAMARD: (3, 'Sheets', 'Two sheets with equal first and second moments leave a one-dimensional space of quadratic relations'),
    CUBIC: (4, 'Cubic', 'The first signed moment that survives is a cubic, unchanged by translation and negated by the swap'),
    COMPLETE: (5, 'Character', 'The outer coset exchanges the two levels of the trade, so the trade carries the determinant character'),
    FIXED: (6, 'Fixed line', 'Along the fixed line the trade survives while all but one point stops splitting into secants'),
}

LESSONS = {
    SWITCH: (
        'The four points 0, 1, 2, ∞ are paired in two ways. The two products of secants differ by exactly the conic equation, (Z−Y)(2X−Y) − (Z−2Y)(X−Y) = Q, so they agree on the conic.',
        'The plate shows one four-point switch with its explicit factors. That every two matchings are joined by switches, the Veronese pullback, and the equivariance factor det(g)^(2m−2) are in the proof and not drawn.'),
    MAIN: (
        'The sets A = {0,3,5,6} and B = {1,2,4,7} have the same size, sum and sum of squares but different sums of cubes. The sign vector that is +1 on A and −1 on B therefore kills the evaluation rows of 1, x and x², and not of x³.',
        'The plate is an integer example, not a matching orbit. It illustrates what a strength-two trade is, and the theorem’s classification of the orbits over odd finite fields is not drawn.'),
    HADAMARD: (
        'Over 𝔽₇ the fourteen quotient points split into two sheets of seven. The first thirteen evaluation rows of degree at most two have determinant 1 modulo 7, so the rank is thirteen and the only quadratic relation is the sheet sign, which does not choose the positive sheet.',
        'The plate certifies the rank by one minor of the 𝔽₇ example. The proposition proves the same space for both configurations from the moment hypotheses, and the 𝔽₁₁ rows are not drawn.'),
    CUBIC: (
        'Over 𝔽₇ the signed moments of the quotient coordinate v₄ in degrees 0, 1, 2, 3 are 0, 0, 0 and 1. Translating all points mixes in only the lower moments, so the cubic moment is unchanged, and exchanging the two halves negates it.',
        'The plate computes one coordinate of μ₃ for 𝔽₇ and quotes the corresponding value 5 for 𝔽₁₁. That the tensor is nonzero for every reference, the Gorenstein pairing and the stabilizers (4.6) are in the theorem and not drawn.'),
    COMPLETE: (
        'Three maps of the 𝔽₇ orbit are checked: x ↦ x+1 has square determinant and preserves the sheet, while x ↦ 3x and x ↦ 1/x have nonsquare determinant and exchange the two sheets. So PSL₂(q) fixes each level of the trade and the outer coset exchanges the two levels.',
        'The plate illustrates this character action in one orbit. The exclusion of every other field and stabilizer by the modular detectors and Faber’s subgroup list is not drawn.'),
    FIXED: (
        'For M = 02|14|3∞|56 over 𝔽₇ the forms F_t = P_M − tQ² have four rational secant factors at t = 0 and none for t = 1, …, 6. A split quartic would use secants of marked points. On a matching secant P_M vanishes and Q² does not, and on any other secant P_M has simple zeros at the endpoints that tQ² cannot cancel.',
        'The plate shows the 𝔽₇ line and the divisibility test for each secant. The invariant-space dimensions, the normalizers and the q−2 trade orbits on the line are proved in the theorem and not drawn.'),
}

# Runs of letters that are products of symbols of the paper, so the notation lookup splits them.
PRODUCTS = ['xy', 'ef', 'fx', 'ff', 'ge', 'ke', 'xs', 'gsg', 'eF', 'kG', 'gS', 'ax', 'cx', 'az', 'jw', 'rw', 'wrw', 'zwz', 'bg', 'gh', 'gv', 'Qf', 'Qh', 'cQ', 'cu', 'fg', 'qt', 'rs', 'sx', 'uY', 'jY', 'fh', 'dE', 'dL', 'tX', 'zY', 'zX', 'kX', 'kY', 'tz', 're', 'at', 'da', 'db', 'ab', 'st']

SECTIONS = {
    'paper-start': MAIN, 'sec:introduction': MAIN,
    'sec:matching-products': SWITCH, 'sec:switches': SWITCH,
    'sec:rank-three': COMPLETE, 'sec:trade-reduction': COMPLETE, 'sec:detector-modules': COMPLETE,
    'sec:uniform-exclusion': COMPLETE, 'sec:balanced-completeness': COMPLETE,
    'sec:balanced': HADAMARD, 'sec:conclusion': CUBIC,
    'app:modular-detectors': COMPLETE, 'app:linear-detectors': COMPLETE,
    'app:outer-parity-proof': COMPLETE, 'app:contraction-proof': COMPLETE,
    'sec:six-profiles': CUBIC, 'app:decorated-parent': CUBIC, 'app:incidence-profiles': CUBIC,
    'sec:modular-depth': CUBIC, 'sec:arithmetic-splitting': CUBIC,
    'app:profile-cubic': CUBIC, 'app:tate-plane': CUBIC, 'sec:verification': MAIN,
}


def profile():
    main = assembled()
    # Only the preamble defines macros for the paper. A \\newcommand inside a display belongs to that display.
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}(?:\[\d+\])?\{(.+)\}$', main.split(r'\begin{document}')[0], re.M))
    # KaTeX has no \\lhook or \\joinrel. The TeX of the formulas is unchanged, and this renders the long hooked arrow of the
    # paper as a subset sign joined to the arrow. The paper's own preamble macros are not touched.
    macros |= {r'\lhook': r'\mathrel{\subset}', r'\joinrel': r'\mkern-14mu'}
    labels = re.findall(r'!\[([^\]]+)\]\(visual_proof/pages/page-(\d+)\.png\)', (PAPER / 'README.md').read_text())
    visuals = {}
    for key, (n, tab, title) in STEPS.items():
        alt = labels[n][0]
        if not alt.startswith(f'Plate {n}. '):
            raise ValueError(f'Plate number mismatch {key}')
        intro, lesson = LESSONS[key]
        visuals[key] = dict(tab=tab, title=title, plate=n, alt=alt, intro=intro, lesson=lesson)
    assert [v['plate'] for v in visuals.values()] == list(range(1, len(labels)))
    return dict(directory='../clebsch-factorization/', pdf='clebsch_factorization.pdf', macros=macros,
                start=MAIN, sections=SECTIONS | {k: k for k in STEPS},
                notationScopes=NOTATION_SCOPES, products=PRODUCTS, visuals=visuals,
                guidePDF='guide.pdf', guidePages=[name for _, name in labels])
