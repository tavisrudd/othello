"""Render Clebsch VI, the icosahedral cubic pencil, from the released manuscript.

Theorems A to C are unnumbered summaries of Theorems 3.1 and 5.x and of three results of Sections 4 and 6.
Theorem 3.2 is proved in its own subsection, so it links to that subsection as the Readers of other
section-proved papers do. Every other proof is an environment of the manuscript.
"""
from html import unescape
from pathlib import Path
import re
import subprocess

import clebsch_series as series
from clebsch_series import KINDS

ROOT = Path.home() / 'src/math-papers/icosahedral-cubic-pencil'
SYMBOLS = Path(__file__).resolve().parents[2] / 'papers/icosahedral-cubic-pencil/notation/symbols.tex'
PDF = ROOT / 'icosahedral_cubic_pencil.pdf'
PFAFFIAN = 'thm:pfaffian'
PROOF = 'sec:pfaffian-proof'

# Statements that link to the section carrying their argument.
ROUTES = {'thm:A': [(PROOF, 'Section 3.3')], PFAFFIAN: [(PROOF, 'Section 3.3')]}

# Headings that carry no label in the paper. The anchor is the Reader's own.
HEADINGS = {
    'Main results': 'sec:main-results', 'The idea': 'sec:idea', 'Strategy and trust boundary': 'sec:trust',
    'Earlier work': 'sec:earlier', 'Definitions': 'sec:definitions', 'The theorem': 'sec:theorem',
    r'Proof of Theorem~\ref{thm:pfaffian}': PROOF,
    'The curves \\(R_z\\) and \\(E_z\\)': 'sec:curves', 'The intermediate Jacobian': 'sec:jacobian',
    'The equivariant Siegel locus': 'sec:siegel', 'What the marking remembers': 'sec:marking',
    'Fixed points of the Abel--Jacobi torsor': 'sec:fixed-points', 'The sections': 'sec:sections',
    'The torsor theorem': 'sec:torsor-theorem',
    'Complex multiplication points of \\(X_0(3)\\)': 'sec:cm', 'The Fermat cubic': 'sec:fermat',
    "Klein's cubic": 'sec:klein', 'The member \\(z=27\\)': 'sec:z27',
}


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one occurrence of {old[:70]!r}, found {text.count(old)}')
    return text.replace(old, new)


def source_text():
    main = PDF.with_suffix('.tex').read_text()
    source = main.split(r'\end{abstract}')[1]
    # The printed heading is the first argument of \texorpdfstring.
    source = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', source)
    for heading, label in HEADINGS.items():
        source = replace_once(source, r'\subsection{' + heading + '}', r'\subsection{' + heading + r'}\label{' + label + '}')
    # Theorems A to C and two remarks have no label in the paper.
    for letter, key in zip('ABC', ('thm:A', 'thm:B', 'thm:C')):
        pattern = re.compile(r'\\begin\{theorem' + letter + r'\}\[[^\]]*\]')
        found = pattern.findall(source)
        assert len(found) == 1
        source = source.replace(found[0], found[0] + r'\label{' + key + '}')
    source = replace_once(source, r'\begin{remark}[Singular members]', r'\begin{remark}[Singular members]\label{rem:singular-members}')
    source = replace_once(source, '\\begin{remark}\n\\cite[Lem.~5.5]{Hartlieb2023}', '\\begin{remark}\\label{rem:hartlieb}\n\\cite[Lem.~5.5]{Hartlieb2023}')
    source = re.sub(r'\\needspace\{[^}]*\}\n?', '', source)
    # The printed end mark of the proof of Theorem 3.2.
    source = source.replace(r'\qed', '\u25a1')
    for key, (name, start, end) in PASSAGES.items():
        a = source.index(start)
        b = source.index(end, a) + len(end)
        assert source.count(start) == 1, key
        source = source[:a] + r'\begin{scope}{' + key + '}' + source[a:b] + r'\end{scope}' + source[b:]
    return main, source


# Passages where a letter is rebound within a section. Each gets an element id, which the notation map names.
PASSAGES = {
    'par:z-determined': ('the proof that the member determines z',
        '\\begin{proposition}\\label{prop:z-determined}', 'so \\(t\'=\\pm t\\) and \\(z\'=z\\).\n\\end{proof}'),
    'par:p2-origin': ('the sections P1 and P2',
        '\\begin{remark}[The sections \\(P_1\\) and \\(P_2\\)]\\label{rem:p2-origin}', '\\end{remark}'),
    'par:golden': ('golden selection',
        '\\begin{proposition}[Golden selection]\\label{prop:golden}', 'selects the golden points.\n\\end{proof}'),
    'par:three-line': ('the uniqueness of the three-line',
        '\\emph{Uniqueness of the three-line.}', 'giving \\(w=z\\) or \\(729/z\\).'),
    'par:one-prime-proof': ('the proof of Theorem 7.1',
        '\\begin{proof}[Proof of Theorem~\\ref{thm:one-prime}]', 'Discarding finitely many bad primes proves the assertion.\n\\end{proof}'),
}


def extract(source):
    labels = series.extract(source, PDF)
    for key, (name, start, end) in PASSAGES.items():
        labels[key] = dict(kind=name, number='', page=0)
    return labels


def words(html):
    """Prose words of a page, without math, links to labels, diagrams and the Reader's own lines."""
    html = re.sub(r'\[(?:<a href="#bib-[^"]*">\d+</a>(?:, )?)+[^\]]*\]', '', html)
    html = re.sub(r'<script.*?</script>|<svg.*?</svg>|<a href="#[^"]*">.*?</a>'
                  r'|<div class="(?:reader-feedback|jumpbar)">.*?</div>|<h1.*?class="byline">.*?</p>'
                  r'|<h4>Abstract</h4>|<figcaption(?: class="above")?>(?:Figure|Table) \d+\.', '', html, flags=re.S)
    html = re.sub(r'<span class="math[^"]*">.*?</span>|\\\(.*?\\\)|\\\[.*?\\\]', '', html, flags=re.S)
    html = unescape(re.sub(r'<[^>]+>', ' ', html))
    return re.findall(r'[A-Za-z]+', html)


# Words that the converted text gains or loses against pandoc's own reading of the TeX: the headings of statements
# and proofs, the locators of citations and the run-in numbers of captions.
GAINED = {'theorem', 'lemma', 'proposition', 'corollary', 'remark', 'definition', 'proof', 'of', 'table', 'figure',
          'section', 'sections', 'i', 'a', 'b', 'c', 'references', 'and', 'for', 'ii', 'iii', 'iv', 'v', 'vi'}
LOST = {'a', 'b', 'c', 'theorem', 'lemma', 'proposition', 'corollary', 'remark', 'definition', 'proof', 'of', 'and', 'for'}


def check_text(html, main):
    """The prose of the pane is the manuscript's, up to the headings of statements and proofs."""
    import difflib
    raw = re.sub(r'\\(?:eq)?ref\{[^}]*\}|\\cite(?:\[[^]]*\])?\{[^}]*\}', '', main)
    raw = raw.replace(r'\begin{abstract}', '\n\n').replace(r'\end{abstract}', '\n\n')
    raw = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', raw)
    raw = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', raw, flags=re.S)
    ref = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--wrap=none'], input=raw, text=True,
                         capture_output=True, check=True).stdout
    a, b = words(ref), words(html)
    bad = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        gained = {w.lower() for w in b[j1:j2]}
        lost = {w.lower() for w in a[i1:i2]}
        if not (gained <= GAINED and lost <= LOST and j2 - j1 <= 7 and i2 - i1 <= 8):
            bad.append((a[i1:i2], b[j1:j2]))
    assert not bad, bad[:40]


def manuscript_formulas(main):
    """Formulas of the TeX in order. Left out: the TikZ source of the programme map."""
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1]
    body = main.split(r'\begin{document}')[1]
    body = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', body, flags=re.S)
    body = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', body)
    pattern = (r'\\begin\{equation\}(.*?)\\end\{equation\}|\\begin\{align\*\}(.*?)\\end\{align\*\}'
               r'|\\\[(.*?)\\\]|\\\((.*?)\\\)|(?<!\\)\$(.*?)(?<!\\)\$')
    found = [next(g for g in m.groups() if g is not None)
             for text in (title, body) for m in re.finditer(pattern, text, re.S)]
    return [normal(f) for f in found]


def normal(formula):
    """Only labels, whitespace that TeX ignores in math and the wrapper of an aligned display are dropped."""
    formula = re.sub(r'\\label\{[^}]*\}', '', formula)
    formula = re.sub(r'^\\begin\{(?:align\*?|aligned)\}(.*)\\end\{(?:align\*?|aligned)\}$', r'\1', formula.strip(), flags=re.S)
    return re.sub(r'\s+', '', formula)


def pane_formulas(html):
    html = html.split('<script id="notation"')[0]
    return [normal(unescape(next(g for g in m.groups() if g is not None)))
            for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', html, re.S)]


def check_formulas(html, main):
    """Every formula of the pane is the manuscript's, in the same order."""
    a, b = manuscript_formulas(main), pane_formulas(html)
    assert a == b, [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y][:3] or (len(a), len(b))


def article(dest):
    main, source = source_text()
    html = series.article(dest, main, source, extract(source), feedback='Icosahedral-Cubic-Pencil',
                          symbol_file=SYMBOLS, counts=(30, 16), own_papers=5, pdf_path=PDF, elsewhere=True)
    check_text(html, main)
    check_formulas(html, main)
    # Theorem B takes the proof of Theorem 5.3, which is its own statement in Section 5.
    html = replace_once(html, 'id="thm:B" data-for=', 'id="thm:B" data-proof="thm:torsor" data-for=')
    # Each result with its argument in a section links to that section.
    for key, targets in ROUTES.items():
        heading = re.search(rf'<h3><a href="#{re.escape(key)}">.*?</h3>', html, re.S)[0]
        links = ' · '.join(f'<a data-passage href="@route/#{anchor}">{name}</a>' for anchor, name in targets)
        html = replace_once(html, heading, heading + f'<div class="jumpbar">Proof in {links}</div>')
    # The subsection with the proof names itself as the desk context of its plate.
    html = replace_once(html, f'<h4 id="{PROOF}">', f'<h4 id="{PROOF}" data-for="{PROOF}">')
    html = replace_once(html, '<h4 id="sec:curves">', '<h4 id="sec:curves" data-for="sec:curves">')
    return html
