"""Render the introductory questions, featured guides and solver essay."""
import re
from html import escape

from markdown import markdown

CSS = """
.starts,.feature,.solver {display:grid; gap:0 clamp(2rem,6vw,6rem);grid-template-columns:1fr 1fr}
.starts article,.feature,.solver {border-top:1px solid var(--rule);padding:1.65rem 0 2rem;min-width:0}
.starts article {display:flex;flex-direction:column}
.starts h2,.feature h3,.solver h2 {font:inherit;font-size:clamp(1.8rem,3vw,2.55rem);line-height:1.12;margin:.65rem 0 0;text-wrap:balance}
.starts p,.feature p,.solver p {margin:1rem 0}
.starts .dest {margin-top:auto;font-size:1.15rem}
.starts .eyebrow span {margin-right:1rem;color:var(--rust)}
.feature {align-items:center}
.feature img {width:100%;display:block;border:1px solid var(--rule)}
.feature img:hover {outline:2px solid var(--blue)}
.solver {grid-template-columns:1fr 2fr;align-items:start}
.solver aside {padding-top:1rem}
.solver dl {margin-top:2rem}
.solver dt {font:inherit;font-size:clamp(2.2rem,4.5vw,4rem);line-height:1.1;color:var(--blue)}
.solver dd {margin:0 0 1.6rem}
.solver li {margin:.5em 0}
@media(max-width:800px){
.starts,.feature,.solver {grid-template-columns:1fr}
.solver dl {display:grid;grid-template-columns:1fr 1fr;column-gap:1rem}
.solver dt:nth-of-type(2) {grid-area:1/2}
}
"""


def relative_urls(text):
    return (text.replace('https://tavisrudd.github.io/math-papers-summary/', '')
            .replace('https://tavisrudd.github.io/', '../')
            .replace('../ergodis/', 'https://tavisrudd.github.io/ergodis/'))


def generate(root, out, page, papers):
    readme = (root / 'README.md').read_text()
    section = readme.split('\n## Discover\n')[1].split('\n## Explore\n')[0]
    intro, *guides = section.strip().split('### ')
    starts = guides.pop(0)
    heading, _, body = starts.partition('\n')
    items = re.findall(r'^\*\*(.+?)\*\* · (.+)\n\n\*(.+?)\* (.+)$', body, re.M)
    if len(items) != 6:
        raise ValueError('Check Discover structure in README')
    html = ['<div class="eyebrow">Discover</div>',
            f'<h1>{escape(heading)}</h1><div class="starts">']
    for i, (field, links, question, answer) in enumerate(items, 1):
        pdf = re.search(r'\[Paper\]\(([^)]+)\)', links)[1]
        overview = papers.get(pdf) or papers[relative_urls(pdf)]
        links = f'[Overview]({overview}) · ' + links.replace('[Paper]', '[PDF]')
        html.append(f'''<article><div class="eyebrow"><span>{i:02}</span>{escape(field)}</div>
<h2>{escape(question)}</h2>{markdown(answer)}
<div class="dest">{markdown(links)}</div></article>''')
    html.append('</div><h2 id="features">Visual guides</h2>')
    for guide in guides:
        title, _, body = guide.partition('\n')
        cover = re.search(r'\[!\[(.*?)\]\((guides/[^)]+)\)\]\(([^)]+)\)', body)
        alt, src, pdf = cover.groups()
        if not (root / src).is_file():
            raise FileNotFoundError(src)
        description = body[:cover.start()].strip()
        description = description.replace('[Three parts](guides/information-at-the-cut/#three-parts)',
                                          '[Start at plate 1](guides/information-at-the-cut/guide.pdf#page=2)')
        html.append(f'''<article class="feature">
<a href="{escape(pdf)}"><img loading="lazy" src="{escape(src)}" alt="{escape(alt)}"></a>
<div><h3>{escape(title)}</h3>{markdown(description)}</div></article>''')
    page('discover', 'Discover', relative_urls(''.join(html)))
    essay = readme.split('\n## Research Software: `ergodis`\n')[1].split('\n---')[0].strip()
    lead, rest = essay.split('\n\n', 1)
    schedule = re.search(r'schedule with ([\d,]+) requests', rest).group(1)
    elapsed = re.search(r'in \*\*([.\d]+) milliseconds\*\*', rest).group(1)
    page('ergodis', 'Ergodis', relative_urls(f'''<div class="eyebrow">Research software</div>
<h1>Ergodis</h1><div class="solver">
<aside>{markdown(lead)}
<dl><dt>{schedule}</dt><dd>Scheduling requests</dd>
<dt>{elapsed} ms</dt><dd>Time to solve the reduced problem</dd></dl>
<a href="https://tavisrudd.github.io/ergodis/">Try Ergodis in the browser ↗</a></aside>
<article>{markdown(rest)}</article></div>'''))
