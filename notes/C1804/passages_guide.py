"""Visual guide plates for Clebsch III, attached to the results and sections they illustrate."""
import re
from pathlib import Path

from passages_manuscript import ROOT, PDF, MAIN
from passages_manuscript import SYMBOLS  # noqa: F401  (the paper-owned notation map)
from passages_manuscript import assembled
from passages_scopes import NOTATION_SCOPES

ASSETS = 'plates'
PAPER = ROOT

# Printed plate number, tab, title. Plate n is page n+1 of the guide.
STEPS = {
    'prop:incidence-fibre': (1, 'Six axes', 'Six axes of the icosahedron are a six-arc, and the conjugate configuration is a second one'),
    MAIN: (2, 'Square class', 'The branch divisor leaves a constant, and the fibre over xyz fixes its square class'),
    'thm:operator-shadows': (3, 'Pfaffian', 'A triangle product is the coefficient of a Pfaffian of a skew commutator'),
    'sec:reconstruct-signing': (4, 'Switching', 'Switching keeps every triangle product, and alignment keeps one bit of each four-set'),
    'thm:aligned-faithfulness': (5, 'Cuts', 'An aligned four-set reduces each outside vertex to a sign cut'),
    'rem:six-point-witness': (6, 'Seven', 'Three outside vertices remove the last ambiguity, and six vertices admit two different two-graphs'),
}

LESSONS = {
    'prop:incidence-fibre': (
        'The six axes through opposite vertices of an icosahedron are drawn with the three coordinate planes. The Gram determinant of three of them is 4t⁴ or 4t², according to the product of the signs of their inner products, so no three are dependent.',
        'The plate shows the six-arc argument only. That these two configurations are the whole fibre over [xyz] is Hitchin’s compact trichotomy together with the argument of Section 2.3, and is not drawn.'),
    MAIN: (
        'The covers w² = t and w² = 5t have the same branch points but different fibres at t = 1. On the projective space of harmonic cubics a divisor with twice its class zero is principal, which leaves the equation d = c·j·g² with a constant c, and the fibre over xyz fixes c = 5 modulo squares.',
        'The plate shows the square-class argument. The ramification-cycle calculation that makes the reduced sextic the branch divisor, the Stein algebra O ⊕ O(−3) and the pullback 16σ₃² to the Clebsch chart are not drawn.'),
    'thm:operator-shadows': (
        'In the Pfaffian of the skew matrix [D_x, C], the coefficient of a monomial in three variables sums six signed matchings of the three variables with their complement, which is a complementary minor. For the drawn triple this equals the triangle product of C up to the factor 4.',
        'The plate fixes a different orientation of the label space from the theorem, so its coefficient is −4 where the theorem’s Hodge convention gives +4. It shows one triple, not the twenty, the spectral-block determinant or the Segre and Igusa identifications.'),
    'sec:reconstruct-signing': (
        'Switching at one vertex of a signed K₄ changes two edges of each triangle through it and leaves all four triangle products unchanged, whose product is +1. A four-set is aligned when its four triangle signs agree, and reversing every edge keeps alignment.',
        'The plate fixes the definitions and the two-graph that the theorem works with. The reconstruction itself is on the next two plates.'),
    'thm:aligned-faithfulness': (
        'With an aligned four-set Q normalized to all-zero edges, each outside vertex has a sign cut in F₂⁴. The four tests meeting Q in three points recover it except for the three balanced cuts, and tests on a pair of outside vertices recover the pair of cuts and the edge between them except for swapping two distinct balanced cuts.',
        'The counts 128, 116 and six come from the plate’s own enumeration of the pair tests. The paper states only that the sole loss is the order of two distinct balanced cuts, and the third outside vertex that removes it is on the next plate.'),
    'rem:six-point-witness': (
        'If one outside vertex changes from a balanced cut a to b, the pair tests force each of the other two to change from b to a. Those two then had equal cuts, and a pair of equal cuts cannot be a swap of distinct cuts. On six points the graphs G and H have the same two aligned four-sets and are neither equal nor complementary.',
        'The left panel is the three-outside-vertex step of the proof of Theorem 5.6 and the right panel is the witness of this remark. Neither is a statement about conference matrices, which enter through the determinant of a four-by-four minor.'),
}

SECTIONS = {
    'paper-start': MAIN, 'sec:introduction': MAIN, 'sec:cover': MAIN, 'sec:clebsch-chart': MAIN,
    'sec:rational-incidence-model': MAIN, 'sec:arithmetic-main-proof': MAIN,
    'sec:marked-sheet-transport': MAIN, 'sec:marked-normalization': MAIN,
    'sec:exchanger-negation': 'prop:incidence-fibre', 'sec:transport-degree-six': 'thm:operator-shadows',
    'sec:arithmetic': 'prop:incidence-fibre', 'sec:incidence-fibre': 'prop:incidence-fibre',
    'sec:configuration-exchanger': 'prop:incidence-fibre', 'sec:finite-field-specialization': 'prop:incidence-fibre',
    'sec:conference-operator': 'thm:operator-shadows', 'sec:four-shadows': 'thm:operator-shadows',
    'sec:exchange-spectra': 'thm:operator-shadows', 'sec:reconstruct-signing': 'sec:reconstruct-signing',
    'sec:harmonic': 'thm:operator-shadows', 'sec:harmonic-proof': 'thm:operator-shadows',
    'sec:conclusion': MAIN, 'app:marking-ambiguities': 'thm:operator-shadows', 'sec:verification': MAIN,
}


def profile():
    main = assembled()
    # Only the preamble defines macros for the paper. A \\newcommand inside a display belongs to that display.
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}(?:\[\d+\])?\{(.+)\}$', main.split(r'\begin{document}')[0], re.M))
    labels = re.findall(r'!\[([^\]]+)\]\(visual_proof/pages/page-(\d+)\.png\)', (PAPER / 'README.md').read_text())
    visuals = {}
    for key, (n, tab, title) in STEPS.items():
        alt = labels[n][0]
        if not alt.startswith(f'Plate {n}. '):
            raise ValueError(f'Plate number mismatch {key}')
        intro, lesson = LESSONS[key]
        visuals[key] = dict(tab=tab, title=title, plate=n, alt=alt, intro=intro, lesson=lesson)
    assert [v['plate'] for v in visuals.values()] == list(range(1, len(labels)))
    return dict(directory='../clebsch-passages/', pdf='clebsch_passages.pdf', macros=macros,
                start=MAIN, sections=SECTIONS | {k: k for k in STEPS},
                notationScopes=NOTATION_SCOPES, products=[], visuals=visuals,
                guidePDF='guide.pdf', guidePages=[name for _, name in labels])
