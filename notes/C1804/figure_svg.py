"""Adapt the published PDF drawings for the two reader themes."""
from collections import Counter
import re
import xml.etree.ElementTree as ET

import pymupdf

SVG = '{http://www.w3.org/2000/svg}'
HREF = '{http://www.w3.org/1999/xlink}href'
ET.register_namespace('', SVG[1:-1])
ET.register_namespace('xlink', HREF[1:HREF.index('}')])

# Preserve the colour names in the published captions, including the
# three oscillator groups and the red prediction against a blue scale.
PALETTE = {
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


def lettering(assets):
    """Outline upright STIX labels once. An external SVG can't load site fonts."""
    css = (assets/'fonts.css').read_text()
    face = next(block for block in css.split('}') if "'STIX Two Text'" in block
                and 'font-style: normal' in block and 'font-weight: 400' in block)
    font = pymupdf.Font(fontfile=str(assets/re.search(r'url\(([^)]+)\)', face)[1]))
    with pymupdf.open() as doc:
        page = doc.new_page(width=1200)
        writer = pymupdf.TextWriter(page.rect)
        writer.append((10, 40), ''.join(map(chr, range(33, 127))), font=font, fontsize=10)
        writer.write_text(page)
        root = ET.fromstring(page.get_svg_image())
    defs = {p.get('id'): p.get('d') for p in root.iter(SVG+'path')}
    return {u.get('data-text'): defs[u.get(HREF)[1:]] for u in root.iter(SVG+'use')}


def switching_key(root, width, height):
    """Move panel (b)'s legend below the plots, clear of the 1/6 line."""
    children = list(root)
    labels = ['chain limit', 'ε=0.01', 'ε=0.0025', 'ε=0.000625', 'ε=0.0003125']
    # The PDF exports each key as a path (fill + outline for the symbols)
    # and a run of glyphs. Verify the runs before moving anything.
    def text(nodes):
        return ''.join(n.get('data-text','') for n in nodes)
    start = next(i-1 for i in range(len(children)) if children[i-1].tag==SVG+'path' and text(children[i:i+11])=='chain limit')
    for i, label in enumerate(labels):
        end = start + (1 if i==0 else 2) + len(label)
        items = children[start:end]
        if text(items)!=label or items[0].tag!=SVG+'path':
            raise ValueError(f'Unexpected switching key: {label}')
        x = width/2 + (i-2)*111 - 43
        group = ET.SubElement(root, SVG+'g', transform=(
            f'translate({x:g} {height+10:g}) scale(1.65) translate(-276.175 {-133.431-i*9:g})'))
        group.set('class','legend-entry')
        for item in items:
            root.remove(item)
            group.append(item)
        start=end
    return height+16


# Only mathematical labels with a definition in this particular drawing.
LABELS = {
    'τ': ('sec:bridge', r'\tau'),
    'ε': ('sec:intro', r'\varepsilon'),
    'q': ('sec:junction', 'q'),
    'K': ('sec:intro', 'K_6'),
    's': ('sec:intro', 's_i'),
    **{c: ('fig:quartic', c) for c in 'abr'},
    **{c: ('fig:switching', c) for c in 'utc'},
}


def label_boxes(root, italic, width, height):
    """Map the original glyph coordinates into the padded SVG viewBox."""
    uses = list(root.iter(SVG+'use'))
    moved = {}
    for group in root.iter(SVG+'g'):
        if group.get('class')=='legend-entry':
            x,y,k,u,v = map(float,re.findall(r'-?[\d.]+',group.get('transform')))
            for child in group:
                moved[child] = pymupdf.Matrix(k,0,0,k,x+k*u,y+k*v)
    for i, glyph in enumerate(uses):
        if glyph not in italic:
            continue
        char = glyph.get('data-text')
        matrix = pymupdf.Matrix(*map(float,glyph.get('transform')[7:-1].split(',')))
        if glyph in moved:
            matrix = matrix * moved[glyph]
        area = pymupdf.Rect(-.16,-.28,.78,.92)
        if char=='E':
            if uses[i-1].get('data-text')=='Δ':
                scope, form = 'sec:six', r'\Delta E'
                area.x0=-.86
            else:
                scope, form = ('sec:six' if matrix.e<width/2 else 'sec:intro'), 'E'
        elif char in LABELS:
            scope, form = LABELS[char]
            if char in 'Ks':
                area.x1=1.2
            if char in 'cε':
                area.x0,area.x1=-.04,.52
        else:
            continue
        area = area * matrix
        yield scope, form, ((area.x0+4)/width,(area.y0+4)/height,area.width/width,area.height/height)


def render(page, letters, output):
    root = ET.fromstring(page.get_svg_image())
    # A little breathing room for ascenders on tight PDF crops.
    w,h=page.rect.width,page.rect.height
    # Match the PDF glyphs to their original font styles. Retain the math
    # italics, operators, fraction bars, and the exact baseline positions.
    text = ET.fromstring(page.get_svg_image(text_as_path=False))
    chars = ((c, run.get('font-style')) for run in text.iter(SVG+'text')
             for c in ''.join(run.itertext()))
    glyphs = {}
    italic = set()
    for use, (char, style) in zip(root.iter(SVG+'use'), chars, strict=True):
        if use.get('data-text') != char:
            raise ValueError(f'Unexpected glyph order in {output}')
        if style=='italic':
            italic.add(use)
        if not style and char in letters:
            glyphs[use.get(HREF)[1:]] = letters[char]
    for path in root.iter(SVG+'path'):
        if path.get('id') in glyphs:
            path.set('d', glyphs[path.get('id')])
            path.set('transform', 'scale(1.12)')

    if output.stem=='switching':
        h=switching_key(root,w,h)
    root.set('viewBox',f'-4 -4 {w+8:g} {h+8:g}')
    root.set('width',f'{w+8:g}')
    root.set('height',f'{h+8:g}')
    boxes = list(label_boxes(root,italic,w+8,h+8))
    colors = {'#'+code:'var(--'+key+')' for key,(codes,_,_) in PALETTE.items()
              for code in codes.split()}
    for el in root.iter():
        for prop in ('fill', 'stroke'):
            if el.get(prop,'').startswith('#'):
                el.set(prop,colors[el.get(prop)])
    root.set('fill','var(--ink)')
    def variables(index):
        return ':root{' + ''.join(f'--{k}:#{v[index]};' for k,v in PALETTE.items()) + '}'
    style = ET.Element(SVG+'style')
    style.text = variables(1)+'@media(prefers-color-scheme:dark){'+variables(2)+'}'
    root.insert(0,style)

    # Matplotlib repeats identical marker paths for every simulation sample.
    defs = root.find(SVG+'defs')
    counts = Counter(p.get('d') for p in root.iter(SVG+'path') if not p.get('id'))
    markers = {d:f'marker{i}' for i,(d,n) in enumerate(counts.items()) if n>2 and len(d)>100}
    for d,key in markers.items():
        ET.SubElement(defs,SVG+'path',id=key,d=d)
    for path in root.iter(SVG+'path'):
        if not path.get('id') and path.get('d') in markers:
            path.tag=SVG+'use'
            path.set(HREF,'#'+markers[path.attrib.pop('d')])
    ET.ElementTree(root).write(output, encoding='utf-8')
    return round((w+8)*3),round((h+8)*3),boxes
