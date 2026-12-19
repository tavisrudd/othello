"""Render into a private preview directory outside the repository."""
from pathlib import Path
from html import escape
from itertools import combinations
from math import cos, sin, pi
import hashlib
import json
import re
import sys

from markdown import markdown
import catalogue
import discover
from guides import Library

here = Path(__file__).resolve().parent
root = here.parents[2] / "papers/summary"
out = Path(sys.argv[1]).resolve()
assert (out / 'assets/fonts.css').exists()
maps = out / 'docs'
assert not maps.is_symlink()
maps.mkdir(exist_ok=True)
for folder in ['docs/art', 'guides', 'atlas', 'figures']:
    dest = out / folder
    if not dest.exists():
        dest.symlink_to(root / folder, target_is_directory=True)

banner = 'The Hidden Structure of Hard Problems'
wordmark = '<span>Hard Problems</span><em>Hidden Structure</em>'
routes = ['Discover', 'Papers', 'Visual Guides']
(out / 'site.css').write_text((here/'palette.css').read_text() + (here/'site.css').read_text() + (here/'brand.css').read_text() + discover.CSS)
(out / 'site.js').write_text((here/'site.js').read_text())


# Use the public atlas copy verbatim, including scope and draft qualifiers.
atlas_data = json.loads((root/'docs/data.js').read_text().split('=', 1)[1].strip().rstrip(';'))
headlines = {}
atlas_routes = {}
paths = catalogue.paper_paths(root)
for key, entry in atlas_data['papers'].items():
    if key == 'ERG':
        continue
    name = entry['title']
    if key == 'cubic_theta_notes':
        name = name.removesuffix(' (Working Notes)')
    if key == 'clebsch_rigidity__clebsch_rigidity_computational_companion':
        name += ' (companion)'
    atlas_routes[key] = "../" + paths[name] + "/"
    assert name not in headlines
    headlines[name] = (atlas_data['fields'][entry['area']]['label'], entry['headline'])

# The catalogue can receive a release before its town appears in the atlas.
# Keep these explicit so an accidental title mismatch still fails the build.
pending_atlas = {
    'Almost Every Symmetric Start Reaches Structural Balance': (
        'Signed networks',
        'When friends of friends influence one another, almost every symmetric group ends in at most two camps. Every other resting state has a direction in which small changes grow.',
    ),
    'The Energy Barrier to Synchrony in a Split Square of Kuramoto Oscillators': (
        'Coupled oscillators',
        'In the split square, escaping to lower energy and reaching synchrony cost the same to leading order. Every nearly optimal path passes close to one of four saddles in rescaled coordinates.',
    ),
    'Uniform Line-Field Descent and Rank-Two Selmer Bases for Symmetric Cubes of Elliptic Curves': (
        'Arithmetic geometry',
        'On three curves the two Buhler–Schoen–Top cycles are independent modulo 5. Under the Extended Riemann Hypothesis they give an integral basis of the 5-adic Selmer group.',
    ),
}
pending_routes = {paths[t] + '/' for t in pending_atlas if t not in headlines}
for title, preview in pending_atlas.items():
    headlines.setdefault(title, preview)

previews = {}
paper_titles = {}
papers = {}
library = Library(root, out)


def site_header(path, prefix=''):
    nav = ''
    for label in routes:
        route = label.lower().replace(' ', '-')
        active = 'aria-current="page"' if route == path else ''
        nav += f'<a {active} href="{prefix}{route}/">{label}</a>'
    active_atlas = 'aria-current="page" ' if path == 'docs' else ''
    return f'''<header><div class="bar"><a class="brand" aria-label="Hard Problems over Hidden Structure" href="{prefix or './'}">{wordmark}</a>
<nav>{nav}<a {active_atlas}href="{prefix}docs/">Atlas</a><a href="https://tavisrudd.github.io/ergodis/">Ergodis ↗</a></nav>
<button id="theme" aria-label="Switch colour theme">Carbon</button></div></header>'''


def page(path, title, body):
    if path.startswith('paper/'):
        for pdf in re.findall(r'href="([^"]+\.pdf)"',body):
            papers[discover.relative_urls(pdf)] = path + '/'
    body = library.enrich(path, body)
    if path.startswith('paper/'):
        paper_titles[path + '/'] = title
        field, headline = headlines.pop(title)
        image = re.search(r'<section class="guide">.*?<img [^>]*src="([^"]+)"', body, re.S)
        attrs = f'data-field="{escape(field)}" data-headline="{escape(headline)}"'
        if image:
            attrs += f' data-cover="{escape(image[1])}"'
        previews[path + '/'] = attrs
    body = re.sub(r'href="(paper/[^"]+/)"', lambda m: m[0] + ' ' + previews[m[1]], body)
    dest = out / path
    dest.mkdir(parents=True, exist_ok=True)
    base = '../' * len(Path(path).parts) or './'
    scripts = ''
    if path == 'discover':
        # Replay the same recorded samples as the paper's switching figure (a).
        evidence = root.parent/'conference-noise-metastability/verification/evidence/simulation'
        trace = 'data/trace/eps-0.0025-replica0.tsv'
        data = (evidence/trace).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if f'{digest}  {trace}' not in (evidence/'SHA256SUMS').read_text().splitlines():
            raise ValueError('Switching trace failed its manifest check')
        samples = [list(map(float, line.split())) for line in data.splitlines()]
        body += '<script id="trajectory" type="application/json">' + json.dumps(samples) + '</script>'
        for name in ['clocks', 'absence', 'repair']:
            (out/f'{name}.js').write_text((here/f'{name}.js').read_text())
            scripts += f'<script defer src="{name}.js"></script>'
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><base href="{base}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Tavis Rudd</title>
<link rel="icon" href="data:,"><link rel="stylesheet" href="assets/fonts.css"><link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="assets/package/dist/katex.min.css">
<script defer src="assets/package/dist/katex.min.js"></script>
<script defer src="assets/package/dist/contrib/auto-render.min.js"></script>
<script src="site.js"></script>{scripts}</head>
<body>{site_header(path)}
<main>{body}</main>
<footer><a href="./">Tavis Rudd · Mathematics</a>
<a href="https://github.com/tavisrudd/math-papers-summary">GitHub ↗</a></footer></body></html>'''
    (dest / 'index.html').write_text(html)


def diagram():
    points = [(50+44*sin(i*pi/3),50-44*cos(i*pi/3)) for i in range(6)]
    parts = []
    for i, pair in enumerate(combinations(range(1,6),2)):
        red = (0,*pair)
        blue = tuple(j for j in range(6) if j not in red)
        label = ' / '.join(' '.join(str(j+1) for j in group) for group in (red, blue))
        shapes = '<circle cx="50" cy="50" r="44" fill="none" stroke="var(--rule)"/>'
        for group, color in [(blue,'blue'), (red,'rust')]:
            coords = ' '.join('%.3f,%.3f'%points[j] for j in group)
            shapes += f'<g stroke="var(--{color})" fill="var(--{color})" stroke-width="2"><polygon fill-opacity=".09" points="{coords}"/>'
            for j in group:
                x,y = points[j]
                shapes += f'<circle cx="{x}" cy="{y}" r="3.6"/>'
            shapes += '</g>'
        x,y = 50+39*sin(i*pi/5),50-39*cos(i*pi/5)
        parts.append(f'<button class="split" style="left:{x}%;top:{y}%" data-red="{red[0]+1}{red[1]+1}{red[2]+1}" aria-label="Red and blue groups: {label}" aria-pressed="{str(i==0).lower()}"><svg viewBox="0 0 100 100">{shapes}</svg></button>')
    return f'''<figure><div class="eyebrow">Worked example</div><div class="wheel">{''.join(parts)}
<div class="middle"><svg viewBox="0 0 100 100" aria-hidden="true"></svg>
</div></div>
<figcaption><strong>What changes the skewness?</strong>
<p>Choose a split. Red starts at +1, blue at −1. Raise reading 2 and lower reading 3 by the same amount.</p>
<div class="experiment"><div>
<label for="shift">Shift <output id="amount" for="shift"></output></label>
<input id="shift" type="range" min="0" max="1" step="0.01" value="0.50">
</div>
<svg viewBox="0 0 124 78" aria-label="Skewness as the shift increases from zero to one" role="img">
<path d="M6 3V75M6 39H118" stroke="var(--muted)" fill="none"/>
<path id="curve" fill="none" stroke-width="2.5"/>
<circle id="marker" r="4"/></svg></div>
<div aria-live="polite"><div id="readings"></div><div id="result"></div></div>
<details><summary>Why ten splits?</summary>
<p>At zero shift, every split balances three +1s against three −1s. Reversing every sign gives the same partition. The twenty sign patterns pair up to give the ten singular points of the Segre cubic.</p>
<p>At each starting point, skewness has zero slope in every direction. Together these points explain the corner at zero in the skewness density for six independent normal readings.</p>
<a href="{papers['../skewness-k3/main.pdf']}">{escape(paper_titles[papers['../skewness-k3/main.pdf']])}</a></details>
</figcaption></figure>'''


subjects = catalogue.generate(root, out, page)
assert not headlines, list(headlines)
assert {v[3:] for v in atlas_routes.values()} | pending_routes == set(paper_titles)
atlas_routes['ERG'] = '../ergodis/'
assert atlas_routes == {k: p['url'] for k, p in atlas_data['papers'].items()}
page('visual-guides', 'Visual Guides', library.index(papers, paper_titles))
discover.generate(root, out, page, papers, paper_titles)
# Keep former bookmarks usable on static GitHub Pages.
for legacy in ('explore', 'investigate'):
    folder = out / legacy
    folder.mkdir(exist_ok=True)
    (folder/'index.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0;url=../papers/">
<title>Papers · Tavis Rudd</title></head>
<body><a href="../papers/">Browse papers by field</a></body></html>""")
source = (root/'README.md').read_text()
intro = source.split('## Intro\n')[1].split('<a name="visual-guides"')[0].strip().replace('#research-software-ergodis','ergodis/')
lead, rest = intro.split('\n\n',1)
plates = sorted((root/'guides/research-programme/pages').glob('page-*.png'), key=lambda p:int(p.stem[5:]))
thumbs = ''
for i,plate in enumerate(plates,1):
    src = plate.relative_to(root)
    match = re.search(f'src="{src}"[^>]*alt="([^"]+)"',source)
    alt = match[1] if match else f'Research programme, plate {i}'
    thumbs += f'<a href="guides/research-programme/guide.pdf#page={i}"><img src="{src}" loading="lazy" alt="{alt}"></a>'
page('',banner,f'''<section class="hero"><div>
<h1>The Hidden Structure <em>of Hard Problems</em></h1>
{markdown(lead)}<div class="actions"><a href="discover/">Explore interactive demos →</a>
<a href="papers/">All {sum(s[2] for s in subjects)} papers →</a></div></div>{diagram()}</section>
<section class="essay"><aside class="eyebrow">Research programme</aside><div>{markdown(rest)}</div></section>
<section><h2>The Hidden Structure of Hard Problems</h2>
<p><a href="guides/research-programme/guide.pdf">Read the illustrated guide ↗</a> · <a href="visual-guides/">All visual guides →</a> · <a href="docs/">Explore the portfolio map →</a></p>
<div class="plates">{thumbs}</div></section>''')

# Preserve atlas hash navigation and the original map geometry.
for asset in ['atlas.js', 'data.js', 'atlas.css']:
    (maps/asset).write_bytes((root/'docs'/asset).read_bytes())
atlas = (root/'docs/index.html').read_text()
css_version = hashlib.sha256((maps/'atlas.css').read_bytes()).hexdigest()[:12]
atlas = re.sub(r'href="atlas\.css(?:\?[^"]*)?"', f'href="atlas.css?v={css_version}"', atlas)
for script in ('atlas.js', 'data.js'):
    version = hashlib.sha256((maps/script).read_bytes()).hexdigest()[:12]
    atlas = re.sub(r'src="' + re.escape(script) + r'(?:\?[^"]*)?"',
                   f'src="{script}?v={version}"', atlas)
atlas = atlas.replace('https://github.com/tavisrudd/math-papers-summary/blob/main/ABSTRACTS.md', '../papers/')
atlas = atlas.replace('https://github.com/tavisrudd/math-papers-summary', '../')
atlas = atlas.replace('../investigate/', '../papers/')
# Atlas hash links must remain relative to docs/, so do not use a base tag.
atlas = re.sub(r'<body>.*?<h1>', '<body>\n' + site_header('docs', '../') +
               '\n<div class="atlas-page">\n<div class="map-heading">\n  <h1>',
               atlas, count=1, flags=re.S)
atlas = re.sub(r'(</nav>\s*)</header>', r'\1</div>', atlas, count=1)
atlas = re.sub(r'</dialog>.*?</body>', '</dialog>\n</div>\n</body>', atlas, count=1, flags=re.S)
# Refresh our stylesheet on repeated renders of an already branded atlas.
atlas = re.sub(r'<!-- Portfolio style -->.*?<!-- End portfolio style -->\n?', '', atlas, flags=re.S)
atlas = atlas.replace('</head>', """<!-- Portfolio style -->\n<script src="../site.js"></script>
<link rel="stylesheet" href="../assets/fonts.css">
<link rel="stylesheet" href="../assets/package/dist/katex.min.css">
<script defer src="../assets/package/dist/katex.min.js"></script>
<script defer src="../assets/package/dist/contrib/auto-render.min.js"></script>
<script type="application/json" id="paper-routes">PAPER_ROUTES</script>
<style>
body {font-size:1rem;line-height:1.5;background:var(--paper)}
h1 {font-size:clamp(1.9rem,3vw,2.625rem)}
h2 {font-size:clamp(1.5rem,2.1vw,1.75rem)}
.reading .paper {font-size:1rem}
#paper-dialog,#paper-actions,#paper-extra blockquote {font-size:.9375rem}
#paper-title {font-size:1.375rem}
#tip {font-size:.875rem}
.imprint,.kicker,footer,.number,.label,.related .kicker,.field .number {font-size:.8125rem}
#sheet {background:white}
small {font-size:.875rem}
</style><!-- End portfolio style -->
</head>""")
atlas = atlas.replace('PAPER_ROUTES', json.dumps(atlas_routes, indent=1))
# Use the same theme, header layout and breakpoints as the portfolio.
header_css = ((here/'palette.css').read_text() + (here/'site.css').read_text()).split('.eyebrow {text-transform:', 1)[0]
header_css = header_css.replace('main,.bar,footer', '.bar').replace('nav,button,footer,.eyebrow,small', 'nav,button')
header_css = header_css.replace('nav', 'header nav').replace('button', 'header button')
brand_css = header_css + (here/'brand.css').read_text()
(maps/'index.html').write_text(atlas.replace('</style>', brand_css + '</style>'))
