"""Render Clebsch IV, whose proofs run through its sections, from the released manuscript.

The paper has no proof environments. Its closing sentence of Section 5 says that the
argument of Sections 2 to 5 completes the proof of Theorem 1.1. The Reader therefore
cuts those sections at their headings into lettered parts of that proof, and treats the
paragraphs after Proposition 4.1 up to the orbit-Gram count as that proposition's proof.
"""
from pathlib import Path
import re

import clebsch_series as series
from clebsch_series import KINDS

ROOT = Path.home() / 'src/math-papers/q13-passant-code'
SYMBOLS = Path(__file__).resolve().parents[2] / 'papers/q13-passant-code/notation/symbols.tex'
PDF = ROOT / 'passant_code_q13.pdf'
MAIN = 'thm:main'
FIELD = 'prop:hidden-field'

# Each part starts after the label of its section, and ends before the next heading.
THEOREM = r'Proof of Theorem~\ref{thm:main} \textup{(%s)}: %s'
PARTS = [
    (r'\label{sec:distance}', 'a', 'every word has weight at least eight',
     r'\subsection{The tangent obstruction in weight eight}'),
    (r'\label{sec:tangent-weight-eight}', 'b', 'weight eight does not occur',
     r'\subsection{The two weight-ten profiles}'),
    (r'\label{sec:weight-ten}', 'c', 'weight ten does not occur and weight twelve does',
     r'\section{Minimum geometry and weighted pairs}'),
    (r'\label{sec:minimum-geometry}', 'd', 'there are 364 minimum supports',
     r'\subsection{One octahedral and three toric families}'),
    (r'\label{sec:minimum-families}', 'e', 'the four families',
     r'\subsection{Exact arity-two reconstruction}'),
    (r'\label{sec:pair-reconstruction}', 'f', 'weighted pairs recover the scheme, the rows and the code',
     r'\section{The hidden field, spanning, and automorphisms}'),
    (r'\label{sec:hidden-field}', 'g', r'the operator \(B=A_9\) on \(K\)',
     r'\begin{proposition}[The operator field]'),
    (r'\label{sec:ambient-plane}', 'i', 'the ambient plane, conic and polarity',
     r'\section{Proof and verification boundary}'),
]
SPANNING = ('If \\(N_i\\) is the 91-by-78 support matrix', 'h',
            r'every orbit spans and the automorphism group is \(\PGL(2,13)\)',
            r'\section{Recovery of the ambient conic plane}')

MAP = [
    (r'Weight eight gives a seven-clique in the tangent graph; the rank-28 positive semidefinite form bounds its cliques by five.', 'sec:distance'),
    (r'The line moment reduces weight ten to two shapes; stabilizer calculations exclude both.', 'sec:distance'),
    (r'Distance is twelve.  Fixed-point exhaustion and projective transport give 364 minimum supports in four geometric orbits.', 'sec:minimum-geometry'),
    (r'Weighted pairs in the minimum supports recover the six elliptic relations.', 'sec:minimum-geometry'),
    (r'Concurrence-eight neighborhoods recover the incidence rows; pair parity recovers the code.', 'sec:minimum-geometry'),
    (r'Relation operators recover the \(\F_8\)-action, orbit spanning, and \(\PGL(2,13)\).', 'sec:hidden-field'),
    (r'Sylow-13 subgroups and involutions recover the ambient plane, conic, and polarity.', 'sec:ambient-plane'),
]


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one occurrence of {old[:70]!r}, found {text.count(old)}')
    return text.replace(old, new)


def source_text():
    main = PDF.with_suffix('.tex').read_text()
    source = main.split(r'\end{abstract}')[1]
    # Three numbered sections and two subsections carry no label in the paper.
    for heading, label in [(r'\section{Introduction and statement}', 'sec:introduction'),
                           (r'\subsection{The tangent obstruction in weight eight}', 'sec:tangent-weight-eight'),
                           (r'\subsection{The two weight-ten profiles}', 'sec:weight-ten'),
                           (r'\section{Proof and verification boundary}', 'sec:boundary'),
                           (r'\section{Conclusion}', 'sec:conclusion')]:
        source = replace_once(source, heading, heading + r'\label{' + label + '}')
    # The printed reading map is a diagram of boxes. Keep its boxes, in reading order.
    start = source.index(r'\medskip' + '\n' + r'\noindent\textbf{Proof and reading map.}')
    end = source.index(r'\end{center}', start) + len(r'\end{center}')
    items = ''.join(rf'\item {text}\\' + '\n' + rf'\emph{{Section~\ref{{{key}}}}}' + '\n' for text, key in MAP)
    source = (source[:start] + r'\textbf{Proof and reading map.}' + '\n\n'
              + r'\begin{enumerate}[leftmargin=2.4em]' + '\n' + items + r'\end{enumerate}' + source[end:])
    source = source.replace(r'\nolinkurl', r'\path')
    source = source.replace(r'[label=(\roman*)]', r'[label=\textup{(\roman*)},leftmargin=2.4em]')
    source = re.sub(r'\\(?:Needspace|clearpage|medskip|smallskip)\b(?:\{[^}]*\})?', '', source)
    source = re.sub(r'\\small\b|\\footnotesize\b', '', source)
    source = source.replace(r'\begin{flushleft}', '').replace(r'\end{flushleft}', '')
    source = source.replace(r'\begin{center}' + '\n\n' + r'\texttt{make check}', r'\texttt{make check}')
    # Cut the argument of Sections 2 to 5 into proofs, at headings and at Proposition 4.1.
    for anchor, letter, what, end in PARTS:
        source = replace_once(source, anchor, anchor + '\n' + r'\begin{proof}[' + THEOREM % (letter, what) + ']')
        source = replace_once(source, end, r'\end{proof}' + '\n\n' + end)
    # The paragraphs after Proposition 4.1 prove it, up to the orbit-Gram count.
    source = replace_once(source, r'\end{proposition}', r'\end{proposition}' + '\n' + r'\begin{proof}')
    anchor, letter, what, end = SPANNING
    source = replace_once(source, anchor, r'\end{proof}' + '\n' + r'\begin{proof}[' + THEOREM % (letter, what) + ']\n' + anchor)
    source = replace_once(source, end, r'\end{proof}' + '\n\n' + end)
    for key, (name, start, end) in PASSAGES.items():
        a = source.index(start)
        b = source.index(end, a) + len(end)
        source = source[:a] + r'\begin{scope}{' + key + '}' + source[a:b] + r'\end{scope}' + source[b:]
    return main, source


# Passages where a letter is rebound inside a subsection. Each gets an element id.
PASSAGES = {
    'par:psd-certificate': ('the positive semidefinite certificate',
        'The matrix is positive semidefinite.', 'positive pivots.'),
    'par:clique-bound': ('the clique bound',
        'If \\(v\\) is the characteristic vector of a clique', 'cannot occur.'),
}


def extract(source):
    labels = series.extract(source, PDF)
    for key, (name, start, end) in PASSAGES.items():
        labels[key] = dict(kind=name, number='', page=0)
    return labels


def article(dest):
    main, source = source_text()
    html = series.article(dest, main, source, extract(source), feedback='Q13-Passant-Code',
                          symbol_file=SYMBOLS, counts=(2, 10), own_papers=1, pdf_path=PDF)
    html = html.replace('<ol type="1">', '<ol class="reading-map">', 1)
    # The desk follows the last element with data-for. Headings and the opening of the proof parts
    # that sit under an illustrated subsection or under the hidden-field section name it there.
    for key in ('sec:minimum-families', 'sec:pair-reconstruction'):
        html = replace_once(html, f'<h4 id="{key}">', f'<h4 id="{key}" data-for="{key}">')
    for part, key in (('e', 'sec:minimum-families'), ('f', 'sec:pair-reconstruction'),
                      ('g', FIELD), ('i', 'sec:ambient-plane')):
        html = replace_once(html, f'id="proof-{MAIN}-{part}" data-for="{MAIN}"><h4>',
                            f'id="proof-{MAIN}-{part}" data-for="{MAIN}"><h4 data-for="{key}">')
    return html
