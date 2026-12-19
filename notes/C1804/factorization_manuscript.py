"""Render Clebsch II, quadratic trade rigidity and cubic orientation, from the released manuscript.

The manuscript is one file. Theorem 1.1 has no proof environment: the reading map of the introduction says which
results prove each of its parts, so it links to them. Every other statement with a proof carries it as an
environment. The reading map and the programme map are drawn from the PDF.
"""
from html import unescape
from pathlib import Path
import re
import subprocess

import pymupdf

import clebsch_series as series
import figure_svg
from factorization_scopes import PASSAGES

ROOT = Path(__file__).resolve().parents[2] / 'papers/clebsch-factorization'
SYMBOLS = ROOT / 'notation/symbols.tex'
PDF = ROOT / 'clebsch_factorization.pdf'
MAIN = 'thm:factorization-recovery'
MAP = 'reading-map'

# Theorem 1.1 links to the sections that the reading map of the introduction gives for its proof.
ROUTES = {
    MAIN: [('sec:matching-products', 'Section 2'), ('sec:rank-three', 'Section 3'),
           ('app:modular-detectors', 'Appendix A'), ('sec:balanced', 'Section 4')],
}

# Headings that carry no label in the paper. The anchor is the Reader's own.
HEADINGS = {
    r'\section{Introduction}': 'sec:introduction',
    r'\section{Conclusion}': 'sec:conclusion',
    r'\subsection{Trade reduction and the modular obstruction}': 'sec:trade-reduction',
    r'\subsection{Detector modules and their outer parity}': 'sec:detector-modules',
    r'\subsection{Uniform sheet exclusion}': 'sec:uniform-exclusion',
    r'\subsection{Balanced-orbit completeness}': 'sec:balanced-completeness',
    r'\subsection{The decorated parent correspondence}': 'app:decorated-parent',
    r'\subsection{Incidence profiles}': 'app:incidence-profiles',
}

# The reading map of the introduction is a centred table of boxes and arrows. It begins at the block below and ends
# with the table, so the pane draws it from the PDF in its place.
MAP_START = '\\begin{center}\n\\small\n\\setlength{\\tabcolsep}{3pt}'
MAP_END = '\\end{tabular}\n\\end{center}'


TAGGED = re.compile(r'\\\[((?:(?!\\\]).)*?)\\tag\{((?:[^{}]|\{[^{}]*\})*)\}\s*\\\]', re.S)
TAGS = {}


def tagged(m):
    key = f'eqno-{len(TAGS) + 1}'
    TAGS[key] = m[2]
    return '\\begin{scope}{' + key + '}\\[' + m[1].rstrip() + '\\]\\end{scope}'


def number_beside(html):
    """Set each tag beside its display, in the wrapper of a numbered equation."""
    for key, tag in TAGS.items():
        label = '(' + tag.replace('$_0$', '<sub>0</sub>') + ')'
        assert '$' not in label, tag
        html, count = re.subn(rf'<div id="{key}">\s*<p>\s*(<span class="math display">.*?</span>)\s*</p>\s*</div>',
            lambda m: f'<div class="equation" id="{key}"><div class="expressions"><div>{m[1]}</div></div><a href="#{key}">{label}</a></div>',
            html, count=1, flags=re.S)
        assert count == 1, key
    return html


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one occurrence of {old[:70]!r}, found {text.count(old)}')
    return text.replace(old, new)


def cut_map(text, replacement=''):
    a = text.index(MAP_START)
    assert text.count(MAP_START) == 1
    b = text.index(MAP_END, a) + len(MAP_END)
    return text[:a] + replacement + text[b:]


def assembled():
    return (ROOT / 'clebsch_factorization.tex').read_text()


def source_text():
    main = assembled()
    source = main.split(r'\end{abstract}')[1]
    source = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', source)
    for heading, label in HEADINGS.items():
        source = replace_once(source, heading, heading + r'\label{' + label + '}')
    # One remark has no label in the paper.
    source = replace_once(source, '\\begin{remark}[Ambient and intrinsic sheet recovery]',
                          '\\begin{remark}[Ambient and intrinsic sheet recovery]\\label{rem:ambient-intrinsic}')
    source = re.sub(r'\\[Nn]eedspace\{[^}]*\}\n?', '', source)
    source = source.replace(r'\clearpage', '')
    source = cut_map(source, '\\begin{scope}{' + MAP + '}\\end{scope}')
    # The tag of a display is the paper's own number. The pane sets it beside the formula, as for a numbered equation.
    source = TAGGED.sub(tagged, source)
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
          'section', 'sections', 'i', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'references', 'and', 'for', 'ii', 'iii', 'iv', 'v', 'vi'}
LOST = {'a', 'b', 'c', 'theorem', 'lemma', 'proposition', 'corollary', 'remark', 'definition', 'proof', 'of', 'and', 'for'}


def check_text(html, main):
    """The prose of the pane is the manuscript's, up to the headings of statements and proofs."""
    import difflib
    raw = re.sub(r'\\(?:eq)?ref\{[^}]*\}|\\cite(?:\[[^]]*\])?\{[^}]*\}', '', main)
    raw = raw.replace(r'\begin{abstract}', '\n\n').replace(r'\end{abstract}', '\n\n')
    raw = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'{\1}', raw)
    raw = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', raw, flags=re.S)
    raw = cut_map(raw)
    raw = re.sub(r'\\[Nn]eedspace\{[^}]*\}', '', raw)
    # The pane shows the caption of the table below it, as in print, and pandoc puts it above.
    raw = re.sub(r'\\begin\{table\}\[ht\](.*?)\\caption\{(.*?)\}\s*\\label\{[^}]*\}\s*\\end\{table\}', r'\1\n\n\2', raw, flags=re.S)
    raw = re.sub(r'(?:\\small)?\\path\{([^}]*)\}', r' \1 ', raw)
    ref = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--wrap=none'], input=raw, text=True,
                         capture_output=True)
    assert ref.returncode == 0, ref.stderr[:400]
    a, b = words(ref.stdout), words(html)
    bad = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        gained = {w.lower() for w in b[j1:j2]}
        lost = {w.lower() for w in a[i1:i2]}
        if not (gained <= GAINED and lost <= LOST and j2 - j1 <= 7 and i2 - i1 <= 8):
            bad.append((a[i1:i2], b[j1:j2], b[max(0, j1 - 6):j2 + 6]))
    assert not bad, bad[:40]


def manuscript_formulas(main):
    """Formulas of the TeX in order. Left out: the TikZ source of the programme map and the table of the reading map."""
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1]
    body = main.split(r'\begin{document}')[1]
    body = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '', body, flags=re.S)
    body = cut_map(body)
    body = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', body)
    pattern = (r'\\begin\{equation\}(.*?)\\end\{equation\}|\\begin\{align\*\}(.*?)\\end\{align\*\}'
               r'|\\\[(.*?)\\\]|\\\((.*?)\\\)|(?<!\\)\$(.*?)(?<!\\)\$')
    found = [next(g for g in m.groups() if g is not None)
             for text in (title, body) for m in re.finditer(pattern, text, re.S)]
    return [normal(f) for f in found]


def normal(formula):
    """Only labels, whitespace that TeX ignores in math and the wrapper of an aligned display are dropped."""
    formula = re.sub(r'\\label\{[^}]*\}', '', formula)
    formula = re.sub(r'\\tag\{(?:[^{}]|\{[^{}]*\})*\}', '', formula)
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
    return len(a)


def squash(text):
    for ligature, letters in (('\ufb03', 'ffi'), ('\ufb04', 'ffl'), ('\ufb00', 'ff'), ('\ufb01', 'fi'), ('\ufb02', 'fl')):
        text = text.replace(ligature, letters)
    return re.sub(r'[^a-z0-9]', '', text.lower())


def check_numbers(html, labels, main):
    """Each statement, figure and table number of the pane is the number printed on its PDF page, and the
    displays carry the manuscript's own tags, in order, as the PDF prints them."""
    with pymupdf.open(PDF) as pdf:
        pages = [squash(page.get_text()) for page in pdf]
    kinds = ('theorem', 'proposition', 'corollary', 'remark', 'lemma', 'definition')
    checked = dict.fromkeys(('statement', 'figure', 'table', 'tag'), 0)
    for key, info in labels.items():
        if not info.get('page'):
            continue
        page = pages[info['page'] - 1]
        if info['kind'] in kinds:
            heading = re.search(rf'<h3><a href="#{re.escape(key)}">([^<]*)</a>([^<]*(?:<a[^>]*>[^<]*</a>[^<]*)*)</h3>', html)
            assert heading, key
            shown = unescape(re.sub('<[^>]+>', '', heading[1] + heading[2]))
            # A title with mathematics is compared up to its first formula.
            name = (shown.split(None, 2)[2] if len(shown.split(None, 2)) > 2 else '').split('\\(')[0]
            assert squash(heading[1]) in page, (key, heading[1])
            if name.strip():
                assert squash(name)[:18] in page, (key, name)
            checked['statement'] += 1
        elif info['kind'] == 'figure':
            assert squash(f'Figure {info["number"]}:') in page, (key, info['number'])
            checked['figure'] += 1
        elif info['kind'] == 'table':
            assert squash(f'Table {info["number"]}:') in page, (key, info['number'])
            checked['table'] += 1
    # The tags are set by hand in the paper. Each is printed in the PDF, in the paper's order.
    whole = ''.join(pages)
    at = 0
    for tag in re.findall(r'\\tag\{((?:[^{}]|\{[^{}]*\})*)\}', main):
        text = squash('(' + tag.replace('$_0$', '0').replace('$', '') + ')')
        at = whole.find(text, at)
        assert at >= 0, tag
        checked['tag'] += 1
    assert checked == dict(statement=38, figure=1, table=1, tag=checked['tag']), checked
    return checked


def article(dest):
    TAGS.clear()
    main, source = source_text()
    labels = extract(source)
    diagrams = {}
    html = series.article(dest, main, source, labels, feedback='Clebsch-Factorization',
                          symbol_file=SYMBOLS, counts=(38, 30), own_papers=1, pdf_path=PDF, diagrams=diagrams)
    check_numbers(html, labels, main)
    check_text(html, main)
    check_formulas(html, main)
    # KaTeX has no @{...} column spacing in an array. Those displays lose that gap, nothing else.
    def spacing(m):
        return re.sub(r'@\{(?:[^{}]|\{[^{}]*\})*\}', '', m[0])
    html = re.sub(r'\\begin\{array\}\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}', spacing, html)
    for key, targets in ROUTES.items():
        heading = re.search(rf'<h3><a href="#{re.escape(key)}">.*?</h3>', html, re.S)[0]
        links = ' · '.join(f'<a data-passage href="@route/#{anchor}">{name}</a>' for anchor, name in targets)
        html = replace_once(html, heading, heading + f'<div class="jumpbar">Proof in {links}</div>')
    html = number_beside(html)
    # The pane sets the tags of the displays beside them, in the order of the paper.
    assert re.findall(r'<a href="#eqno-\d+">\((.*?)\)</a>', html) == [t.replace('$_0$', '<sub>0</sub>') for t in TAGS.values()]
    html, count = re.subn(rf'<div id="{MAP}">\s*</div>', lambda m: reading_map(), html)
    assert count == 1
    return html


# Drawn from the PDF, each box linked to the passage it names. A box is found by one word that only it holds.
MAP_LINKS = {
    'common': ('sec:matching-products', 'Section 2'),
    'ranks': ('sec:rank-three', 'Section 3, quotient ranks'),
    'two-valued': ('sec:rank-three', 'Section 3, the two sheets'),
    'Faber\u2019s': ('app:modular-detectors', 'Appendix A, the detectors'),
    'Dickson\u2019s': ('sec:rank-three', 'Section 3, necessity'),
    'converse': ('sec:balanced', 'Section 4, converse and orientation'),
    '\ufb01xed': ('sec:balanced', 'Section 4, the fixed line'),
}
MAP_ALT = ('The proof and reading map. Matching products with a common conic restriction lead, on the left, to the '
           'three quotient ranks 3, 6 and 10 and, on the right, to the two PSL2(q) sheets of a two-valued quadratic '
           'trade. The right-hand chain continues through Faber\u2019s subgroup split and the detectors, then Dickson\u2019s '
           'classification, to the two survivors. The rank data and that chain merge in the moment identities, which '
           'give the converse, the unordered sheets, the cubic orientation and Gorenstein duality, and then the '
           'fixed affine line and the sharp carrier boundary.')


def boxes(page, top, bottom):
    """The framed boxes of a band. A frame is drawn as four rules, so match rules that close a rectangle."""
    lines = [d['rect'] for d in page.get_drawings() if top < d['rect'].y0 and d['rect'].y1 < bottom]
    across = [r for r in lines if r.height < 1 and r.width > 40]
    found = []
    for a in across:
        below = [b for b in across if abs(b.x0 - a.x0) < 1 and abs(b.x1 - a.x1) < 1 and b.y0 > a.y0 + 10]
        if below:
            b = min(below, key=lambda r: r.y0)
            if any(abs(v.x0 - a.x0) < 1 and v.height > 10 and abs(v.y0 - a.y0) < 1 for v in lines):
                found.append(pymupdf.Rect(a.x0, a.y0, a.x1, b.y0))
    return found


def reading_map():
    """Redraw the printed reading map, arrows included, with each box linked to the section it names."""
    with pymupdf.open(PDF) as pdf:
        page = next(p for p in pdf if 'Proof and reading map.' in p.get_text())
        number = page.number + 1
        top = next(b[3] for b in page.get_text('blocks') if b[4].startswith('Proof and reading map.')) + 2
        bottom = next(b[1] for b in page.get_text('blocks') if b[4].startswith('The right-hand chain')) - 3
        frames = boxes(page, top, bottom)
        assert len(frames) == 7, frames
        words = [w for w in page.get_text('words') if top < w[1] < bottom]
        links = []
        for name, (target, title) in MAP_LINKS.items():
            hits = [f for f in frames if any(w[4] == name and f.contains(pymupdf.Rect(w[:4])) for w in words)]
            assert len(hits) == 1, (name, hits)
            links.append((hits[0], f'@route/#{target}', title))
        assert len({tuple(l[0]) for l in links}) == 7
        svg = figure_svg.inline(pdf, number, top, bottom, 'reading-map', MAP_ALT, links)
    return f'<figure id="{MAP}">{svg}</figure>'
