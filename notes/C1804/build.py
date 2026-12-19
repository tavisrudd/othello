# /// script
# dependencies = ["pylatexenc==2.10", "pymupdf", "pypdf", "pygments==2.21.0"]
# ///
"""Add a paper reader and proof explorer to the generated portfolio."""
from pathlib import Path
from html import unescape
import hashlib
import json
import re
import sys
import highlight
import interactive

here = Path(__file__).resolve().parent
site = Path(sys.argv[1]).resolve()
flags = sys.argv[2:]
guide = None
batch_preview = len(flags)==2 and flags[0]=='--batch'
if batch_preview:
    from batch_one.reader import Reader
    alias = flags[1]
    manuscript = network = guide = Reader(alias)
    title, route = guide.title, guide.route
elif flags == ['--cycle']:
    from cycle_pilot import cycle_manuscript as manuscript
    import cycle_network as network
    guide = network
    alias = 'cycle-power-cusps'
    title = 'Rational Cusps of Lovász Theta'
    route = 'paper/cycle-power-cusps/proof/'
elif flags == ['--skewness']:
    import skewness_manuscript as manuscript
    import skewness_network as network
    import skewness as guide
    alias = 'skewness-k3'
    title = 'Sample Skewness at Zero'
    route = 'paper/skewness-k3/proof/'
elif flags == ['--barrier']:
    import barrier_manuscript as manuscript
    import barrier_network as network
    guide = network
    alias = 'kuramoto-split-square-barrier'
    title = 'The Energy Barrier to Synchrony'
    route = 'paper/kuramoto-split-square-barrier/proof/'
elif flags == ['--rigidity']:
    import rigidity_manuscript as manuscript
    import rigidity_network as network
    import rigidity as guide
    alias = 'clebsch-rigidity'
    title = 'The Clebsch Code'
    route = 'paper/clebsch-rigidity/proof/'
elif flags == ['--q13']:
    import q13_manuscript as manuscript
    import q13_network as network
    import q13_guide as guide
    alias = 'q13-passant-code'
    title = 'The Passant Code of PG(2,13)'
    route = 'paper/q13-passant-code/proof/'
elif flags == ['--pencil']:
    import pencil_manuscript as manuscript
    import pencil_network as network
    import pencil_guide as guide
    alias = 'icosahedral-cubic-pencil'
    title = 'The Icosahedral Cubic Pencil'
    route = 'paper/icosahedral-cubic-pencil/proof/'
elif flags == ['--passages']:
    import passages_manuscript as manuscript
    import passages_network as network
    import passages_guide as guide
    alias = 'clebsch-passages'
    title = 'The Clebsch Cubic'
    route = 'paper/clebsch-passages/proof/'
elif flags == ['--factorization']:
    import factorization_manuscript as manuscript
    import factorization_network as network
    import factorization_guide as guide
    alias = 'clebsch-factorization'
    title = 'Quadratic Trade Rigidity'
    route = 'paper/clebsch-factorization/proof/'
elif flags == ['--chordal']:
    import chordal_manuscript as manuscript
    import chordal_network as network
    import chordal as guide
    alias = 'chordal-conference-reconstruction'
    title = 'Chordal and Conference Cubics'
    route = 'paper/chordal-conference-reconstruction/proof/'
elif flags == ['--ame']:
    import ame_manuscript as manuscript
    import ame_network as network
    import ame as guide
    alias = 'ame_lu'
    title = 'Stabilizer AME States'
    route = 'paper/ame-lu/proof/'
elif flags == ['--recovery']:
    import recovery_manuscript as manuscript
    import recovery_network as network
    import recovery as guide
    alias = 'compositional-recovery'
    title = 'Compositional Recovery'
    route = 'paper/compositional-recovery/proof/'
elif flags == ['--m1']:
    import m1_manuscript as manuscript
    import m1_network as network
    import m1 as guide
    alias = 'cubic-stabilization-m1'
    title = 'One-Stabilization Irrationality'
    route = 'paper/cubic-stabilization-m1/proof/'
else:
    if len(sys.argv) != 2:
        raise SystemExit('build.py SITE [--m1 | --recovery | --ame | --chordal | --q13 | --pencil | --passages | --factorization | --rigidity | --barrier | --skewness | --cycle]')
    alias = 'conference-noise-metastability'
    import manuscript
    import formal
    import network
    route = 'paper/conference-noise-metastability/proof/'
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
expected = disclosure(alias)
rendered = article.split('id="ai-assistance-disclosure"')[1].split('<p>', 1)[1].split('</p>', 1)[0]
if expected not in {standard, formal_text} or ' '.join(unescape(rendered).split()) != expected:
    raise ValueError('AI assistance disclosure differs from the approved text')
nodes = network.extract(article) if guide else network.extract()
claims = network.claims(nodes) if guide else formal.extract()
names = {d['name'] for claim in claims.values() for d in claim['declarations']}
for key, claim in claims.items():
    assert nodes[key]['coverage'] == claim['coverage']
    if not guide:
        assert nodes[key]['page'] == {'thm:graph':7,'thm:bridge':8}[key]
    claim['record'] = {key: list(highlight.inline(text, names))
                       for key, text in claim['record'].items()}
    for decl in claim['declarations']:
        for field in ('signature', 'proof'):
            decl[field] = highlight.tokens(decl[field], decl['name'], names)
profile = guide.profile() if guide else None
if profile:
    assert set(profile.get('visuals', {})) <= nodes.keys()
    assert profile['start'] in nodes
# The cover is physical page one. Keep the printed plate numbers in the reader.
paper_root = here.parents[1]/'papers'/alias
captions = re.findall(r'!\[([^\]]+)\]\(visual_proof/pages/page-(\d+)\.png\)',
                      (paper_root/'README.md').read_text())
if len(captions)<2 or [int(n) for _,n in captions] != list(range(1,len(captions)+1)):
    raise ValueError(f'Check visual guide order for {alias}')
for _,n in captions:
    if not (paper_root/f'visual_proof/pages/page-{n}.png').is_file():
        raise ValueError(f'Missing guide page {n} for {alias}')
data = json.dumps(dict(claims=claims, nodes=nodes, profile=profile,
                       plateCaptions=[text for text,_ in captions[1:]]), ensure_ascii=False).replace('</', r'<\/')
template = (here/'reader.html').read_text()
if guide:
    assets = getattr(guide, 'ASSETS', None) or guide.__name__
    template = (here/f'{assets}.html').read_text() + '<section id="formal">' + template.split('<section id="formal">')[1]
    if '@chapters' in template:
        from html import escape
        chapters = ''.join(f'<a href="@route#{key}"><small>{n:02}</small>{escape(step["tab"])}</a>'
                           for n,(key,step) in enumerate(profile["visuals"].items(),1))
        template = template.replace('@chapters', chapters).replace('@title', escape(title))
    template = template.replace('@route#graph', '@route#'+profile['start'])
    head = head.replace('</head>', f'<link rel="stylesheet" href="{route}guide.css"></head>')
    extra = getattr(guide, 'EXTRA', None)
    (dest/'guide.css').write_bytes((here/f'{assets}.css').read_bytes() + (here/f'{extra}.css').read_bytes() if extra else (here/f'{assets}.css').read_bytes())
body = template.replace('@paper',route[:-6]).replace('@route',route)
initial = profile['start'] if guide else 'thm:graph'
body = body.replace('Proof explorer</span>',f'<a href="{reading}#{initial}">Read alongside the paper →</a></span>')
(dest/'index.html').write_text(head + body + f'<script id="sources" type="application/json">{data}</script><script src="{route}reader.js"></script>' + tail)
for asset in ('reader.js','reader.css'):
    prefix = (here/f'{assets}.js').read_bytes() if guide and asset=='reader.js' else b''
    if prefix and flags == ['--barrier']:
        prefix = (here/'barrier_saddles.js').read_bytes() + (here/'barrier.js').read_bytes() + prefix
    viewer = here/asset.replace('reader.', 'plate_viewer.')
    content = (here/asset.replace('reader.', 'figure_type.')).read_bytes() + prefix + (here/asset).read_bytes() + b'\n' + viewer.read_bytes()
    (dest/asset).write_bytes(content)
# The document base is the portfolio root. Keep native open-in-new-tab
# navigation pointed at the manuscript even before the reader JS runs.
article = article.replace('<a href="#',f'<a data-ref href="{reading}#')
shell = (here/'desk.html').read_text().replace('@paper',route[:-6]).replace('@proof',route)
if guide:
    shell = shell.replace('Noise Chooses Six States',title).replace(
        '../conference-noise-metastability/main.pdf',profile['directory']+profile['pdf'])
shell = shell.replace('@article',article).replace('@companion',body)
html = head.split('<body>')[0].replace('Proof · ', 'Read · ')
def desk_asset(name):
    digest = hashlib.sha256((here/name).read_bytes()).hexdigest()[:12]
    return f'{reading}{name}?v={digest}'

html = html.replace('</head>',f'<link rel="stylesheet" href="{desk_asset("desk.css")}"></head>')
(book/'index.html').write_text(html+shell+f'<script id="sources" type="application/json">{data}</script>'
                               f'<script src="{route}reader.js"></script><script src="{desk_asset("desk.js")}"></script></body></html>')
for asset in ('desk.js','desk.css'):
    (book/asset).write_bytes((here/asset).read_bytes())
interactive.publish(alias, dest.parent)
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
