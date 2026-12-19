"""Render Clebsch III, the Clebsch cubic and Hitchin's icosahedral cover, from the released manuscript.

The manuscript is assembled from its included sections in document order. Theorem 1.1's proof is Section 2.3,
Proposition 1.2 is proved through Sections 3.1 to 3.3 and Theorem 6.1 in Section 6.1, so those statements link to
their sections as the Readers of other section-proved papers do. Every other proof is an environment of the
manuscript. The three diagrams are drawn from the PDF.
"""
from html import unescape
from pathlib import Path
import re
import subprocess

import pymupdf

import clebsch_series as series
import figure_svg
from passages_scopes import PASSAGES

ROOT = Path(__file__).resolve().parents[2] / 'papers/clebsch-passages'
SYMBOLS = ROOT / 'notation/symbols.tex'
PDF = ROOT / 'clebsch_passages.pdf'
MAIN = 'thm:arithmetic-main'
MARKED = 'thm:marked-sheet-comparison'
HARMONIC = 'thm:harmonic-main'

# Statements that link to the sections carrying their argument.
ROUTES = {
    MAIN: [('sec:arithmetic-main-proof', 'Section 2.3')],
    MARKED: [('sec:marked-normalization', 'Section 3.1'), ('sec:exchanger-negation', 'Section 3.2'),
             ('sec:transport-degree-six', 'Section 3.3')],
    HARMONIC: [('sec:harmonic-proof', 'Section 6.1')],
}

# Headings that carry no label in the paper. The anchor is the Reader's own.
HEADINGS = {
    r'\section{Introduction}': 'sec:introduction',
    r'\section{Conclusion}': 'sec:conclusion',
    r'\subsection{The Clebsch chart}': 'sec:clebsch-chart',
    r'\subsection{Normalization over the Clebsch chart}': 'sec:marked-normalization',
    r'\subsection{The configuration exchanger and global negation}': 'sec:exchanger-negation',
    r'\subsection{Transport to degree six}': 'sec:transport-degree-six',
    r'\subsection{Proof of Theorem~\ref{thm:harmonic-main}}': 'sec:harmonic-proof',
}


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one occurrence of {old[:70]!r}, found {text.count(old)}')
    return text.replace(old, new)


def assembled():
    """The driver with each included section in its place."""
    main = (ROOT / 'clebsch_passages.tex').read_text()
    return re.sub(r'\\input\{([^}]+)\}', lambda m: (ROOT / (m[1] + '.tex')).read_text(), main)


def source_text():
    main = assembled()
    source = main.split(r'\end{abstract}')[1]
    # The printed heading is the first argument of \texorpdfstring. Math in a heading takes the Reader's delimiters.
    source = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', source)
    source = source.replace('$[xyz]$', r'\([xyz]\)')
    for heading, label in HEADINGS.items():
        source = replace_once(source, heading, heading + r'\label{' + label + '}')
    # The remark on the bond-order invariant has no label in the paper.
    source = replace_once(source, '\\begin{remark}\nIn the orthonormal', '\\begin{remark}\\label{rem:bond-order}\nIn the orthonormal')
    source = re.sub(r'\\needspace\{[^}]*\}\n?', '', source)
    source = source.replace(r'\clearpage', '')
    for key, (name, start, end) in PASSAGES.items():
        assert source.count(start) == 1, key
        a = source.index(start)
        b = source.index(end, a) + len(end)
        source = source[:a] + r'\begin{scope}{' + key + '}' + source[a:b] + r'\end{scope}' + source[b:]
    return main, source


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
    raw = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'{\1}', raw)
    raw = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', raw, flags=re.S)
    raw = raw.replace(r'\input{', '%')
    ref = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--wrap=none'], input=raw, text=True,
                         capture_output=True)
    assert ref.returncode == 0, ref.stderr[:400]
    ref = ref.stdout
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
    """Formulas of the TeX in order. Left out: the TikZ source of the three diagrams."""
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


def check_numbers(html, labels):
    """Each statement, equation and figure number of the pane is the number printed on its PDF page."""
    def squash(text):
        for ligature, letters in (('\ufb03', 'ffi'), ('\ufb04', 'ffl'), ('\ufb00', 'ff'), ('\ufb01', 'fi'), ('\ufb02', 'fl')):
            text = text.replace(ligature, letters)
        return re.sub(r'[^a-z0-9]', '', text.lower())
    with pymupdf.open(PDF) as pdf:
        raw_pages = [page.get_text() for page in pdf]
        pages = [squash(text) for text in raw_pages]
    kinds = ('theorem', 'proposition', 'corollary', 'remark', 'lemma', 'definition')
    checked = dict.fromkeys(('statement', 'equation', 'figure'), 0)
    for key, info in labels.items():
        if not info.get('page'):
            continue
        page = pages[info['page'] - 1]
        if info['kind'] in kinds:
            heading = re.search(rf'<h3><a href="#{re.escape(key)}">([^<]*)</a>([^<]*(?:<a[^>]*>[^<]*</a>[^<]*)*)</h3>', html)
            assert heading, key
            shown = unescape(re.sub('<[^>]+>', '', heading[1] + heading[2]))
            name = re.sub(r'\\\(.*?\\\)', '', shown.split(None, 2)[2] if len(shown.split(None, 2)) > 2 else '')
            assert squash(heading[1]) in page, (key, heading[1])
            if name.strip():
                assert squash(name)[:18] in page, (key, name)
            checked['statement'] += 1
        elif info['kind'] == 'equation':
            assert re.search(rf'(?m)^\({info["number"]}\)$', raw_pages[info['page'] - 1]), (key, info['number'])
            checked['equation'] += 1
        elif info['kind'] == 'figure':
            assert squash(f'Figure {info["number"]}:') in page, (key, info['number'])
            checked['figure'] += 1
    assert checked == dict(statement=14, equation=7, figure=3), checked


def article(dest):
    main, source = source_text()
    labels = extract(source)
    diagrams = {key: (lambda body, key=key: drawing(key, labels[key])) for key in DRAWINGS}
    html = series.article(dest, main, source, labels, feedback='Clebsch-Passages',
                          symbol_file=SYMBOLS, counts=(14, 8), own_papers=2, pdf_path=PDF, diagrams=diagrams)
    check_numbers(html, labels)
    check_text(html, main)
    check_formulas(html, main)
    # KaTeX has no @{...} column spacing. The table of signatures loses that gap, nothing else.
    html = replace_once(html, r'{c|c@{\qquad}c|c}', '{c|cc|c}')
    # Each result with its argument in sections links to them.
    for key, targets in ROUTES.items():
        heading = re.search(rf'<h3><a href="#{re.escape(key)}">.*?</h3>', html, re.S)[0]
        links = ' · '.join(f'<a data-passage href="@route/#{anchor}">{name}</a>' for anchor, name in targets)
        html = replace_once(html, heading, heading + f'<div class="jumpbar">Proof in {links}</div>')
    # The subsection that carries the proof of Theorem 6.1 and the one that defines alignment name themselves
    # as the desk context of their plates.
    html = replace_once(html, '<h4 id="sec:reconstruct-signing">', '<h4 id="sec:reconstruct-signing" data-for="sec:reconstruct-signing">')
    return html


# Drawn from the PDF, each part linked to the passage that it names. A box is found by one word that only it holds.
FIGURES = {
    'fig:source-shadow-return': dict(
        name='source-shadow-return',
        alt='The source, shadow and return scheme. Hitchin\u2019s cover and the marking datum feed the chosen sheet and sign '
            'of the odd generator. From there one arrow leads to six ordered axes with a signed cubic, and then to the four '
            'operator shadows. The other leads to ten labelled face axes, and then to the degree-six harmonic return.',
        links={'Stein': ('thm:arithmetic-main', 'Theorem 1.1'),
               'datum': ('thm:marked-sheet-comparison', 'Proposition 1.2'),
               'chosen': ('sec:marked-sheet-transport', 'Section 3'),
               'ordered': ('sec:exchanger-negation', 'Section 3.2'),
               'face': ('sec:harmonic', 'Section 6'),
               'operator': ('sec:four-shadows', 'Section 5.1'),
               'harmonic': ('thm:harmonic-main', 'Theorem 6.1')}),
    'fig:four-cubic-shadows': dict(
        name='four-cubic-shadows',
        alt='Four constructions of the same marked cubic: the triangle-product cubic, the middle exterior power, the '
            'commutator Pfaffian and the oriented spectral-block determinant. They agree, and give the six outer '
            'coordinates. From these, arrows lead to the Segre cubic and, by centering, to the Segre\u2013Igusa polar '
            'map. A section of the Segre cubic is the diagonal Clebsch cubic.',
        links={'triangle-product': ('thm:operator-shadows', 'Theorem 5.1, part 1'),
               'middle': ('thm:operator-shadows', 'Theorem 5.1, part 1'),
               'commutator': ('thm:operator-shadows', 'Theorem 5.1, part 2'),
               'oriented': ('thm:operator-shadows', 'Theorem 5.1, part 2'),
               'agree': ('thm:operator-shadows', 'Theorem 5.1'),
               'outer': ('tab:outer-coefficient-words', 'Equation 3'),
               'Segre': ('thm:operator-shadows', 'Theorem 5.1, part 3'),
               'centered': ('thm:operator-shadows', 'Theorem 5.1, part 4'),
               'hyperplane': ('thm:operator-shadows', 'Theorem 5.1, part 3')}),
}
DRAWINGS = FIGURES


def drawing(key, info):
    """Redraw one printed diagram, arrows included, with each box linked to the passage it names."""
    spec = FIGURES[key]
    with pymupdf.open(PDF) as pdf:
        top, bottom = figure_svg.region(pdf, info['page'], f'Figure {info["number"]}:')
        frames = figure_svg.boxes(pdf, info['page'], top, bottom, spec['links'])
        links = [(frames[word], f'@route/#{target}', title) for word, (target, title) in spec['links'].items()]
        return figure_svg.inline(pdf, info['page'], top, bottom, spec['name'], spec['alt'], links)
