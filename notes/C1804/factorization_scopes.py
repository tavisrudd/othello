"""Scopes of the notation map of Clebsch II.

Each section and appendix opens its own scope. A heading listed here, which is a subsection that rebinds a letter,
opens a scope of its own until the next heading. Every other subsection shares the scope of its section.
"""

NOTATION_SCOPES = [
    'sec:trade-reduction', 'sec:detector-modules', 'sec:uniform-exclusion', 'sec:balanced-completeness',
    'app:linear-detectors', 'app:outer-parity-proof', 'app:contraction-proof',
    'app:decorated-parent', 'app:incidence-profiles',
]

# A passage where letters are rebound inside one subsection gets an element id. A passage runs from the first text
# to the end of the second, both of which occur once in the manuscript. An entry is the name of the passage, the
# text where it begins and the text where it ends.
PASSAGES = {
    'par:plethysm': ('the plethystic normalization and the last two sources',
        'We make the plethystic normalization explicit.', 'This proves Lemma~\\ref{lem:opposite-parity-quadratic}.'),
    'par:radical-hadamard': ('the radical--Hadamard recovery and its proof',
        '\\begin{proposition}[Radical--Hadamard recovery]', '\\end{proof}'),
    'par:sheet-mechanism': ('the modular-permutation mechanism and its proof',
        '\\begin{proposition}[The modular-permutation mechanism]', '\\end{proof}'),
    'par:cubic-orientation': ('the cubic orientation theorem and its proof',
        '\\begin{theorem}[Balanced sheets and cubic-first orientation]', '\\end{proof}'),
    'par:classification-proof': ('the classification theorem and its proof',
        '\\begin{theorem}[Uniform balanced-orbit classification]', '\\end{proof}'),
    'par:alternating-cycle': ('the alternating-cycle lemma and its proof',
        '\\begin{lemma}[The edge-selected alternating cycle]', '\\end{proof}'),
    'par:rank-proof': ('the rank theorem and its proof',
        '\\begin{theorem}[The \\(3,6,10\\) quotient ranks]', '\\end{proof}'),
    'par:dihedral': ('the transitive dihedral stabilizer',
        'It remains among cyclic and dihedral groups only to consider a transitive',
        'can only be a reflection matching with \\(n\\)\neven.'),
    'par:points': ('the points of the projective line',
        'For $q\\in\\{5,7,11\\}$, index', 'denotes $(0:1)$.'),
    'par:matrix-action': ('the action of a matrix on the line',
        'For a direct check, with', 'may be chosen as'),
    'par:generators': ('the displayed generators',
        '\\[\n\\begin{array}{c|c|c|c}', 'standard triangle presentations of \\(S_4,S_4,A_5\\);'),
    'par:fixed-line': ('the fixed line theorem and its proof',
        '\\begin{theorem}[The fixed line and its Chow point]', '\\end{proof}'),
    'par:profile-plane': ('the equations of the profile plane',
        'over \\(\\F_{11}\\) it is the plane', '\\]\\end{scope}'),
}
