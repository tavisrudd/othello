# /// script
# dependencies = ["pylatexenc==2.10", "pymupdf", "pypdf", "pygments==2.21.0"]
# ///
"""Build just the local reader after the C1799 preview has been built."""
from pathlib import Path
import json
import sys
import manuscript
import highlight
import formal
import network

here = Path(__file__).resolve().parent
site = Path(sys.argv[1]).resolve()
route = 'paper/noise-chooses-six-states-barrierless-switching-of-ten-kuramoto-oscillators/proof/'
dest = site / route
dest.mkdir(exist_ok=True)
paper = dest.parent / 'index.html'
page = paper.read_text()
head = page.split('<main>')[0].replace('href="../../"', 'href="../../../"')
head = head.replace('<title>', '<title>Proof · ').replace('</head>', f'<link rel="stylesheet" href="{route}reader.css"></head>')
tail = '<footer>' + page.split('<footer>')[1]
claims = formal.extract()
nodes = network.extract()
names = {d['name'] for claim in claims.values() for d in claim['declarations']}
for key, claim in claims.items():
    assert nodes[key]['coverage'] == claim['coverage']
    assert nodes[key]['page'] == {'thm:graph':7,'thm:bridge':8}[key]
    claim['record'] = {key: list(highlight.inline(text, names))
                       for key, text in claim['record'].items()}
    for decl in claim['declarations']:
        for field in ('signature', 'proof'):
            decl[field] = highlight.tokens(decl[field], decl['name'], names)
data = json.dumps(dict(claims=claims, nodes=nodes), ensure_ascii=False).replace('</', r'<\/')
body = (here/'reader.html').read_text().replace('@paper',route[:-6]).replace('@route',route)
reading = route[:-6]+'read/'
body = body.replace('Proof explorer</span>',f'<a href="{reading}#thm:graph">Read alongside the paper →</a></span>')
(dest/'index.html').write_text(head + body + f'<script id="sources" type="application/json">{data}</script><script src="{route}reader.js"></script>' + tail)
for asset in ('reader.js','reader.css'):
    (dest/asset).write_bytes((here/asset).read_bytes())
book = dest.parent / 'read'
book.mkdir(exist_ok=True)
article = manuscript.article(book).replace('@route/',reading)
# The document base is the portfolio root. Keep native open-in-new-tab
# navigation pointed at the manuscript even before the reader JS runs.
article = article.replace('<a href="#',f'<a data-ref href="{reading}#')
shell = (here/'desk.html').read_text().replace('@paper',route[:-6]).replace('@proof',route)
shell = shell.replace('@article',article).replace('@companion',body)
html = head.split('<body>')[0].replace('Proof · ', 'Read · ')
html = html.replace('</head>',f'<link rel="stylesheet" href="{reading}desk.css"></head>')
(book/'index.html').write_text(html+shell+f'<script id="sources" type="application/json">{data}</script>'
                               f'<script src="{route}reader.js"></script><script src="{reading}desk.js"></script></body></html>')
for asset in ('desk.js','desk.css'):
    (book/asset).write_bytes((here/asset).read_bytes())
if f'href="{reading}"' not in page:
    page = page.replace('</h1><p>',f'</h1><p><a href="{reading}">Read with companion →</a> · ')
    paper.write_text(page)
if f'href="{route}"' not in page:
    assert page.count('</h1><p>') == 1
    paper.write_text(page.replace('</h1><p>',f'</h1><p><a href="{route}">Explore the proof →</a> · '))
print(route)
