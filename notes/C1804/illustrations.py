"""Extract the six floats from the published conference-noise-metastability paper."""
from html import escape
from pathlib import Path
import re

import pymupdf
import figure_svg

PAPER = Path(__file__).resolve().parents[2] / 'papers/conference-noise-metastability'

# These five figures were published before the house palette. One caption says
# teal. Delete this table once they are redrawn in house colours.
UNTIL_REDRAWN = {
    'paper': ('ffffff', 'f2eee3', '181819'),
    'ink': ('000000 1f2a36', '282820', 'eae4d8'),
    'muted': ('475569 626e77 8a9399', '666458', 'b1afab'),
    'rule': ('cbd5e1 b0b0b0', 'c6c0b2', '585859'),
    'arcs': ('94a3b8', '8e8b83', '959390'),
    'grey': ('b8c0c8', '928e84', '959390'),
    'teal': ('0f766e', '236d68', '87c9ba'),
    'orange': ('b45309', 'b05020', 'ef9f69'),
    'purple': ('6d28d9', '674f91', 'bdabed'),
    'wash': ('e6f2f1 dfeeec', 'dce2e9', '293241'),
    'red': ('c0392b b16c2e b5813f', 'ad3d28', 'dd8873'),
    'blue': ('2e6aa8 176b70 1f8a80 156b70 193c52', '254c87', '9db8e5'),
    'blue1': ('9ec5e8', '92b2d1', '527da3'),
    'blue2': ('5b9bd5', '578aba', '78a0ca'),
    'blue4': ('0b3a6e', '162f50', 'd6e6fa'),
}

# Numbers in the published main.pdf (pp. 4, 12, 13, 15, 16).
REFS = {'fig:switching': '2', 'eq:arcmass': '16', 'thm:cap': '5.1',
        'thm:time': '6.1', 'thm:poincare': '7.1', 'thm:markov': '7.2'}
ALT = {
    'model': 'Two rows of oscillators turn through half a turn between binary states while the apex and the third row stay fixed.',
    'switching': 'Simulated valley changes, agreement over time and the fraction of samples outside the overlap sets compared with predictions.',
    'tube': 'Transverse volume grows towards both ends of the arc while resistance density peaks at its midpoint.',
    'quartic': 'An infinite-area planar slice of the quartic beside a sketch of three shrinking transverse widths in four dimensions.',
    'landscapes': 'Twenty isolated minima for six oscillators beside six junctions joined by thirty flat arcs for ten oscillators.',
}


def _inline(text):
    def reference(match):
        kind, key = match.groups()
        number = REFS[key]
        label = f'({number})' if kind == 'eqref' else number
        return f'<a href="#{escape(key)}">{label}</a>'

    parts = text.strip().split('$')
    if len(parts) % 2 == 0:
        raise ValueError('Unpaired math delimiter in float')
    for i, part in enumerate(parts):
        if i % 2:
            parts[i] = r'\(' + escape(part) + r'\)'
        else:
            plain = escape(part).replace('--', '–').replace('~', '\u00a0')
            parts[i] = re.sub(r'\\(eqref|ref)\{([^}]+)\}', reference, plain)
    return ''.join(parts)


def _table(body):
    lines = body.split(r'\toprule')[1].split(r'\bottomrule')[0].splitlines()
    rows = []
    for line in lines:
        if not line.strip() or line.strip() == r'\midrule':
            continue
        cells = line.strip().removesuffix(r'\\').split(' & ')
        if len(cells) != 4:
            raise ValueError('Unexpected neighbourhood table structure')
        if not rows:
            rows.append(''.join(f'<th scope="col">{_inline(s)}</th>' for s in cells))
        else:
            rows.append(f'<th scope="row">{_inline(cells[0])}</th>' +
                        ''.join(f'<td>{_inline(s)}</td>' for s in cells[1:]))
    return ('<div role="region" aria-label="Neighbourhoods of a binary state" '
            'tabindex="0" style="overflow-x:auto"><table><thead><tr>' + rows[0] +
            '</tr></thead><tbody>' + ''.join(f'<tr>{r}</tr>' for r in rows[1:]) +
            '</tbody></table></div>')


def extract(dest):
    """Write theme-aware SVGs to dest and return labelled HTML in body.tex source order."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    letters = figure_svg.lettering(dest.parents[2]/'assets')
    text = (PAPER / 'body.tex').read_text(encoding='utf-8')
    counts = {'figure': 0, 'table': 0}
    result = []
    for kind, body in re.findall(r'\\begin\{(figure|table)\}(.*?)\\end\{\1\}', text, re.S):
        counts[kind] += 1
        caption, label = re.search(r'\\caption\{(.*)\}\s*\\label\{([^}]+)\}', body, re.S).groups()
        if kind == 'table':
            content = _table(body)
        else:
            stem = re.search(r'\\includegraphics\[[^]]+\]\{figures/(\w+)\.pdf\}', body)[1]
            alt = escape(ALT[stem])
            with pymupdf.open(PAPER / 'figures' / f'{stem}.pdf') as doc:
                if len(doc) != 1:
                    raise ValueError(f'Expected a single page for {stem}')
                page = doc[0]
                width, height, boxes = figure_svg.render(page, letters, dest/f'{stem}.svg', UNTIL_REDRAWN)
            targets = ''.join(
                f'<button class="diagram-symbol" data-scope="{scope}" data-spelling="{escape(form)}" '
                f'style="left:{x:.4%};top:{y:.4%};width:{w:.4%};height:{h:.4%}"></button>'
                for scope,form,(x,y,w,h) in boxes)
            content = (f'<span class="diagram"><button class="enlarge" data-figure="Figure {counts[kind]}" title="Enlarge figure">'
                       f'<img src="@route/{stem}.svg" alt="{alt}" loading="lazy" '
                       f'width="{width}" height="{height}"></button>{targets}</span>')
        result.append(f'<figure id="{escape(label)}">{content}'
                      f'<figcaption>{kind.title()} {counts[kind]}. {_inline(caption)}</figcaption></figure>')
    if counts != {'figure': 5, 'table': 1}:
        raise ValueError('Unexpected float count in body.tex')
    return result
