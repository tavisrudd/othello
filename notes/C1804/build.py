# /// script
# dependencies = ["pylatexenc==2.10", "pymupdf", "pypdf", "pygments==2.21.0"]
# ///
"""Add a paper reader and proof explorer to the generated portfolio."""
from pathlib import Path
from html import unescape
import json
import re
import sys
import highlight

here = Path(__file__).resolve().parent
site = Path(sys.argv[1]).resolve()
m1 = sys.argv[2:] == ['--m1']
if m1:
    import m1_manuscript as manuscript
    import m1_network as network
    import m1
    route = 'paper/one-stabilization-irrationality-and-hodge-conservation-for-fano-threefolds/proof/'
else:
    if len(sys.argv) != 2:
        raise SystemExit('build.py SITE [--m1]')
    import manuscript
    import formal
    import network
    route = 'paper/noise-chooses-six-states-barrierless-switching-of-ten-kuramoto-oscillators/proof/'
dest = site / route
dest.mkdir(exist_ok=True)
paper = dest.parent / 'index.html'
page = paper.read_text()
head = page.split('<main>')[0].replace('href="../../"', 'href="../../../"')
head = head.replace('<title>', '<title>Proof · ').replace('</head>', f'<link rel="stylesheet" href="{route}reader.css"></head>')
tail = '<footer>' + page.split('<footer>')[1]
book = dest.parent / 'read'
book.mkdir(exist_ok=True)
reading = route[:-6]+'read/'
article = manuscript.article(book).replace('@route/',reading)
# Compare the rendered attestation with the approved wording before export.
def disclosure(alias):
    readme = (here.parents[1]/'papers'/alias/'README.md').read_text()
    return ' '.join(readme.split('## AI assistance\n')[1].split('## ')[0].split())


standard = disclosure('sym5-griffiths-density')
formal_text = standard.replace('exact computation, verification,',
                               'symbolic and finite computation, code and formal-proof development, verification,')
expected = disclosure('cubic-stabilization-m1' if m1 else 'conference-noise-metastability')
rendered = article.split('id="ai-assistance-disclosure"')[1].split('<p>', 1)[1].split('</p>', 1)[0]
if expected not in {standard, formal_text} or ' '.join(unescape(rendered).split()) != expected:
    raise ValueError('AI assistance disclosure differs from the approved text')
nodes = network.extract(article) if m1 else network.extract()
claims = network.claims(nodes) if m1 else formal.extract()
names = {d['name'] for claim in claims.values() for d in claim['declarations']}
for key, claim in claims.items():
    assert nodes[key]['coverage'] == claim['coverage']
    if not m1:
        assert nodes[key]['page'] == {'thm:graph':7,'thm:bridge':8}[key]
    claim['record'] = {key: list(highlight.inline(text, names))
                       for key, text in claim['record'].items()}
    for decl in claim['declarations']:
        for field in ('signature', 'proof'):
            decl[field] = highlight.tokens(decl[field], decl['name'], names)
profile = m1.profile() if m1 else None
data = json.dumps(dict(claims=claims, nodes=nodes, profile=profile), ensure_ascii=False).replace('</', r'<\/')
template = (here/'reader.html').read_text()
if m1:
    template = (here/'m1.html').read_text() + '<section id="formal">' + template.split('<section id="formal">')[1]
    template = template.replace('@route#graph', '@route#'+profile['start'])
    head = head.replace('</head>', f'<link rel="stylesheet" href="{route}guide.css"></head>')
    (dest/'guide.css').write_bytes((here/'m1.css').read_bytes())
body = template.replace('@paper',route[:-6]).replace('@route',route)
initial = profile['start'] if m1 else 'thm:graph'
body = body.replace('Proof explorer</span>',f'<a href="{reading}#{initial}">Read alongside the paper →</a></span>')
(dest/'index.html').write_text(head + body + f'<script id="sources" type="application/json">{data}</script><script src="{route}reader.js"></script>' + tail)
for asset in ('reader.js','reader.css'):
    prefix = (here/'m1.js').read_bytes() if m1 and asset=='reader.js' else b''
    (dest/asset).write_bytes(prefix + (here/asset).read_bytes())
# The document base is the portfolio root. Keep native open-in-new-tab
# navigation pointed at the manuscript even before the reader JS runs.
article = article.replace('<a href="#',f'<a data-ref href="{reading}#')
shell = (here/'desk.html').read_text().replace('@paper',route[:-6]).replace('@proof',route)
if m1:
    shell = shell.replace('Noise Chooses Six States','One-Stabilization Irrationality').replace(
        '../conference-noise-metastability/main.pdf',profile['directory']+profile['pdf'])
shell = shell.replace('@article',article).replace('@companion',body)
html = head.split('<body>')[0].replace('Proof · ', 'Read · ')
html = html.replace('</head>',f'<link rel="stylesheet" href="{reading}desk.css"></head>')
(book/'index.html').write_text(html+shell+f'<script id="sources" type="application/json">{data}</script>'
                               f'<script src="{route}reader.js"></script><script src="{reading}desk.js"></script></body></html>')
for asset in ('desk.js','desk.css'):
    (book/asset).write_bytes((here/asset).read_bytes())
# Keep the publication record separate from the reading actions. A second
# build may start from a page that already contains the companion links.
if 'class="paper-actions"' not in page:
    before, marker, rest = page.partition('</h1><p>')
    links, end, after = rest.partition('</p>')
    resources, doi, record = links.partition(' · <a href="https://doi.org/')
    assert marker and end and doi
    resources = ' · '.join(link for link in resources.split(' · ')
                           if not link.startswith((f'<a href="{reading}"', f'<a href="{route}"')))
    concept, separator, deposit = record.partition(' · First public deposit ')
    assert separator
    actions = (f'<a href="{reading}">Read Interactively&nbsp;→</a>'
               f'<a href="{route}">Explore Proof&nbsp;→</a>')
    paper.write_text(
        before + '</h1><p class="paper-actions" style="display:flex;flex-wrap:wrap;gap:.15em .85em;margin-bottom:.3em">'
        + f'{actions}<span>{resources}</span></p>'
        + '<p style="display:flex;flex-wrap:wrap;gap:0 1em;margin-top:0;color:var(--muted);font-size:.875rem">'
        + f'<a href="https://doi.org/{concept}<span>First public deposit {deposit}</span></p>' + after)
print(route)
