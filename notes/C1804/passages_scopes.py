"""Scopes of the notation map of Clebsch III.

Each subsection that rebinds a letter opens its own scope until the next heading. Each passage inside one subsection
where a letter is rebound again gets an element id. A passage runs from the first text to the end of the second,
both of which occur once in the manuscript. An entry is the name of the passage, the text where it begins and the
text where it ends.
"""

# Headings that open their own scope until the next heading. Every other subsection shares its section's scope.
NOTATION_SCOPES = [
    'sec:clebsch-chart', 'sec:rational-incidence-model', 'sec:arithmetic-main-proof',
    'sec:marked-normalization', 'sec:exchanger-negation', 'sec:transport-degree-six',
    'sec:incidence-fibre', 'sec:finite-field-specialization',
    'sec:four-shadows', 'sec:exchange-spectra', 'sec:reconstruct-signing', 'sec:harmonic-proof',
]

PASSAGES = {
    'par:quadratic-pinching': ('quadratic pinching',
        '\\noindent\\emph{Quadratic pinching.}\\par', 'two conjugate branches after completed base change.'),
    'par:descent-lemma': ('the descent fact for quadratic covers',
        'Let \\(X\\) be a normal, geometrically integral', 'with the given branch divisor.'),
    'par:stein-algebra': ('the Stein algebra',
        '\\emph{The Stein algebra.}', 'the remaining choices differ by \\(z\\mapsto-z\\), the deck involution.'),
    'par:recognition': ('the triangle--Pfaffian recognition theorem',
        '\\begin{theorem}[Triangle--Pfaffian recognition]', 'not these complementary \\(3\\times3\\) minors.'),
    'par:rigidity': ('the rigidity at the conference representative',
        '\\paragraph{Rigidity of the equality.}', 'carrying the whole argument to \\(X_{-1}\\).\n\\end{proof}'),
    'par:module-form': ('the module form of the rigidity',
        'The rigidity has a module form', 'statement about the four-dimensional constituent.'),
    'par:nonsingular': ('nonsingular complementary minors',
        '\\begin{proposition}[Nonsingular complementary minors]', 'twenty determinants are \\(\\pm4\\).\n\\end{proof}'),
}
