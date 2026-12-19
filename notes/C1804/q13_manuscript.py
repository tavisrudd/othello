"""Render Clebsch IV, whose proofs run through its sections, from the released manuscript.

The paper has no proof environments. The text is shown as written. Theorem 1.1 and Proposition 4.1
link to the sections that carry their arguments, as the Readers of other section-proved papers do.
"""
from html import unescape
from pathlib import Path
import re
import subprocess

import pymupdf

import clebsch_series as series
import figure_svg
from clebsch_series import KINDS

ROOT = Path.home() / 'src/math-papers/q13-passant-code'
SYMBOLS = Path(__file__).resolve().parents[2] / 'papers/q13-passant-code/notation/symbols.tex'
PDF = ROOT / 'passant_code_q13.pdf'
MAIN = 'thm:main'
FIELD = 'prop:hidden-field'

ROUTES = {MAIN: [('sec:distance', 'Section 2'), ('sec:minimum-geometry', 'Section 3'),
                 ('sec:minimum-families', 'Section 3.1'), ('sec:pair-reconstruction', 'Section 3.2'),
                 ('sec:hidden-field', 'Section 4'), ('sec:ambient-plane', 'Section 5')],
          FIELD: [('sec:hidden-field', 'Section 4')]}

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


def reading_map_span(text):
    start = text.index(r'\medskip' + '\n' + r'\noindent\textbf{Proof and reading map.}')
    return start, text.index(r'\end{center}', start) + len(r'\end{center}')


def reading_map():
    """Draw the printed map of the proof, with each box linked to its section."""
    with pymupdf.open(PDF) as pdf:
        page, = [page for page in pdf if page.search_for('Proof and reading map.')]
        heading, = page.search_for('Proof and reading map.')
        # Each box is drawn as four rules. Two level rules with the same ends are its top and bottom.
        rules = sorted((d['rect'] for d in page.get_drawings()
                        if d['rect'].height < 1 and d['rect'].width > 90 and d['rect'].y0 > heading.y1),
                       key=lambda r: r.y0)
        frames = []
        while rules:
            top = rules.pop(0)
            bottom = next(r for r in rules if abs(r.x0-top.x0) < .5 and abs(r.x1-top.x1) < .5)
            rules.remove(bottom)
            frames.append(pymupdf.Rect(top.x0, top.y0, top.x1, bottom.y1))
        links = []
        for text, key in MAP:
            first = ' '.join(re.sub(r'\\\(.*', '', text).split()[:3])
            frame, = [f for f in frames if ' '.join(page.get_textbox(f).split()).startswith(first)]
            links.append((frame, f'@route/#{key}', plain(text)))
        assert len(frames) == len(MAP)
        drawing = figure_svg.inline(pdf, page.number+1, min(f.y0 for f in frames)-3, max(f.y1 for f in frames)+3,
            'reading-map', 'Map of the proof. Weights eight and ten are excluded separately, so the distance is twelve. '
            'The minimum supports give weighted pairs, which recover the code on one side and the field action and group '
            'on the other. Both lead to the ambient plane, conic and polarity.', links)
    return f'<figure class="reading-map">{drawing}</figure>'


def plain(text):
    text = text.replace(r'\(\F_8\)', 'F₈').replace(r'\(\PGL(2,13)\)', 'PGL(2,13)')
    assert '\\' not in text, text
    return ' '.join(text.split())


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
    # The printed reading map is a diagram. It is drawn from the PDF after conversion.
    start, end = reading_map_span(source)
    source = source[:start] + r'\textbf{Proof and reading map.}' + '\n\nREADINGMAP\n\n' + source[end:]
    source = source.replace(r'\nolinkurl', r'\path')
    source = source.replace(r'[label=(\roman*)]', r'[label=\textup{(\roman*)},leftmargin=2.4em]')
    source = re.sub(r'\\(?:Needspace|clearpage|medskip|smallskip)\b(?:\{[^}]*\})?', '', source)
    source = re.sub(r'\\small\b|\\footnotesize\b', '', source)
    source = source.replace(r'\begin{flushleft}', '').replace(r'\end{flushleft}', '')
    source = source.replace(r'\begin{center}' + '\n\n' + r'\texttt{make check}', r'\texttt{make check}')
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


def words(html):
    """Prose words of a page, without math, links to labels, diagrams and the Reader's own lines."""
    html = re.sub(r'<script.*?</script>|<svg.*?</svg>|<a href="#[^"]*">.*?</a>'
                  r'|<div class="(?:reader-feedback|jumpbar)">.*?</div>|<h1.*?class="byline">.*?</p>'
                  r'|<h4>Abstract</h4>|<figcaption>(?:Figure|Table) \d+\.', '', html, flags=re.S)
    html = re.sub(r'<span class="math[^"]*">.*?</span>|\\\(.*?\\\)|\\\[.*?\\\]', '', html, flags=re.S)
    html = re.sub(r'(<h[24][^>]*>)[A-Z]\u2002', r'\1', html)  # the letter of an appendix
    html = unescape(re.sub(r'<[^>]+>', ' ', html))
    return re.findall(r'[A-Za-z]+', html)


# Words that the converted text may gain or lose against pandoc's reading of the TeX: the locators of citations,
# the statement headings with their names, and the captions' run-in numbers.
LOST = {'theorem', 'proposition', 'proof', 'modes', 'and', 'trust', 'boundaries', 'for'}
GAINED = LOST | {'table', 'corollary', 'i', 'sections', 'section', 'lemma', 'of', 'references'}


def check_text(html, main):
    """The paper pane holds the manuscript's text and nothing else: no added headings or proof markers."""
    import difflib
    assert 'class="written"' not in html and 'class="qed"' not in html and html.count('<h4>') == 1
    raw = re.sub(r'\\(?:eq)?ref\{[^}]*\}|\\cite(?:\[[^]]*\])?\{[^}]*\}', '', main)
    raw = raw.replace(r'\begin{abstract}', '\n\n').replace(r'\end{abstract}', '\n\n')
    ref = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--wrap=none'], input=raw, text=True,
                         capture_output=True, check=True).stdout
    a, b = words(ref), words(html)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        gained = {w.lower() for w in b[j1:j2]}
        lost = {w.lower() for w in a[i1:i2]}
        assert gained <= GAINED and lost <= LOST and j2 - j1 <= 7 and i2 - i1 <= 8, (a[i1:i2], b[j1:j2])


def manuscript_formulas(main):
    """Formulas of the TeX in order. Left out: the two diagrams, which are drawn from the PDF."""
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1]
    body = main.split(r'\begin{document}')[1]
    body = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', body, flags=re.S)
    start, end = reading_map_span(body)
    body = re.sub(r'\\\\\[[^\]]*\]', '', body[:start] + body[end:])
    pattern = r'\\begin\{equation\}(.*?)\\end\{equation\}|\\\[(.*?)\\\]|\\\((.*?)\\\)|(?<!\\)\$(.*?)(?<!\\)\$'
    found = [next(g for g in m.groups() if g is not None)
             for text in (title, body) for m in re.finditer(pattern, text, re.S)]
    return [normal(f) for f in found]


def normal(formula):
    """Only labels and whitespace that TeX ignores in math are dropped."""
    return re.sub(r'\s+', '', re.sub(r'\\label\{[^}]*\}', '', formula))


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
    html = series.article(dest, main, source, extract(source), feedback='Q13-Passant-Code',
                          symbol_file=SYMBOLS, counts=(2, 0), own_papers=1, pdf_path=PDF)
    html = replace_once(html, '<p>READINGMAP</p>', reading_map())
    check_text(html, main)
    check_formulas(html, main)
    # Headings of the illustrated subsections name themselves as the desk context.
    for key in ('sec:minimum-families', 'sec:pair-reconstruction'):
        html = replace_once(html, f'<h4 id="{key}">', f'<h4 id="{key}" data-for="{key}">')
    # Each result links to the sections that carry its argument.
    for key, targets in ROUTES.items():
        heading = re.search(rf'<h3><a href="#{re.escape(key)}">.*?</h3>', html, re.S)[0]
        links = ' · '.join(f'<a data-passage href="@route/#{anchor}">{name}</a>' for anchor, name in targets)
        html = replace_once(html, heading, heading + f'<div class="jumpbar">Proof in {links}</div>')
    return html
