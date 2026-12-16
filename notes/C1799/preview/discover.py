"""Render the introductory questions, featured guides and solver essay."""
import re
from html import escape

from markdown import markdown

CSS = """
.starts,.feature,.solver {display:grid; gap:0 clamp(2rem,6vw,6rem);grid-template-columns:1fr 1fr}
.starts article,.feature,.solver {border-top:1px solid var(--rule);padding:1.65rem 0 2rem;min-width:0}
.starts article {display:flex;flex-direction:column}
.starts h3,.feature h3,.solver h2 {font:inherit;font-size:clamp(1.8rem,3vw,2.55rem);line-height:1.12;margin:.65rem 0 0;text-wrap:balance}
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


def generate(root, out, page, papers, paper_titles):
    readme = (root / 'README.md').read_text()
    section = readme.split('\n## Discover\n')[1].split('\n## Explore\n')[0]
    _, *guides = section.strip().split('### ')
    starts = guides.pop(0)
    _, _, body = starts.partition('\n')
    items = re.findall(r'^\*\*(.+?)\*\* · (.+)\n\n\*(.+?)\* (.+)$', body, re.M)
    if len(items) != 6:
        raise ValueError('Check Discover structure in README')
    # Entries come from the README in its original order. Keep the three
    # experiments separate from the three further reading suggestions.
    experiments = [
        (1, 'clocks', 'Metastability without barriers', 'Metastability without energy barriers',
         'Thirty arcs have exactly the same minimum energy. Yet under weak noise, ten coupled clocks spend nearly all their time near just six states, switching slowly between them.',
         'Nine clocks sit on a grid. Clocks in the same row or column attract one another. The others repel. A tenth clock attracts all nine.',
         'Move the slider between two of the six states. Every position along this path has the same energy. What changes is how strongly the clocks resist a small push away from the path.',
         'Why noise favours the junctions',
         'At a junction three directions lose their quadratic restoring force. Small fluctuations can spread further there. That extra room gives the junctions more statistical weight. Reducing the noise diffusivity by a factor of four makes the characteristic switching time about eight times longer in the weak-noise limit.',
         'The slider follows one exact path. The bars show the eight transverse curvatures, rounded to two decimals.'),
        (2, 'absence', 'Identifying a code from deep holes', 'The hardest errors identify the Clebsch code',
         'In the projective plane modulo 11, the fifteen lines joining the vertices of a Clebsch hexagon miss exactly twelve points. Those points form a conic that identifies the code up to reordering and rescaling its coordinates.',
         'The code uses six positions, A to F, with arithmetic modulo 11. Three checks on the word give its syndrome. Each point in the chart represents one nonzero syndrome direction.',
         'One change reaches a labelled point. Two changes can reach any other point on a line joining a pair. Draw all fifteen lines with the slider. The twelve points still circled in rust need three changes. Words that far from the code are called deep holes.',
         'Why the last twelve matter',
         'The twelve points satisfy XZ = Y² modulo 11. Start with any six points in this plane, no three on a line. If all the points their lines miss lie on a conic, the original six must be a projective copy of the Clebsch hexagon.',
         'The hexagon labels pairs only. The grid shows coordinates modulo 11, with the points at infinity in the strip.'),
        (3, 'repair', 'Two-block repair tests', 'Two-block tests predict repair costs in larger codes',
         'For one locally recoverable symbol, testing just two blocks tells us how cheaply a repair can use outside help and how cheaply it can depend on that help. The prediction holds for any finite number of blocks.',
         'A drive has failed. The missing block is 1011. Two other drives each hold a copy. Drive 3 holds a different block, and drive 4 holds parity, a bit-by-bit comparison of the two blocks.',
         'Take drives 1 and 2 offline. Can the cluster still serve a read? Now take drive 3 offline too. Bring the drives back one at a time and watch how many readers the cluster can serve at once.',
         'How XOR rebuilds the block',
         'A parity bit is 1 where the two blocks differ and 0 where they agree. Start with 0110 from drive 3. Flip each bit where drive 4 shows a 1. This gives 1011. The operation is called exclusive OR (XOR).',
         'Each drive can serve one read per round. Each reader needs an independent recovery, with no caching or sharing. The paper’s one-bit example runs in parallel across four bits.'),
    ]
    numerals = ('I', 'II', 'III')
    jumps = ''.join(f'<a href="discover/#{key}"><span>{numerals[n-1]}</span>{short}</a>'
                    for n, (_,key,short,*_) in enumerate(experiments, 1))
    html = [f'''<div class="discovery"><h1>Discover</h1><div class="jump-list">{jumps}</div>''']

    def destinations(links):
        pdf = re.search(r'\[Paper\]\(([^)]+)\)', links)[1]
        overview = papers[relative_urls(pdf)]
        title = escape(paper_titles[overview])
        source = f'<a class="paper-source" href="{overview}">{title}</a>'
        return source + markdown(links.replace('[Paper]', '[PDF]'))

    for n, (index,key,short,title,finding,lead,task,why,answer,note) in enumerate(experiments, 1):
        field, links, _, _ = items[index]
        inset = definition = ''
        if key == 'absence':
            inset = """<p>Pick a point to see a received word above a nearest codeword.
            The arrows show a shortest way to correct it. Each example uses the all-zero codeword.</p>
            <div id="chord-pairs"></div>
            <details><summary>Why does a pair give a line?</summary>
            <p>Each position contributes its symbol times a fixed column of three numbers.
            Add the six contributions modulo 11 to get the syndrome. Changing just A and B
            can only give combinations of columns A and B. Those combinations trace the line AB.</p>
            <p>Multiplying a nonzero syndrome by any nonzero scalar leaves the minimum
            number of changes intact. Each dot represents ten such syndromes.
            Any three columns span the whole space, so three changes always suffice.</p></details>"""
            def define_terms(text):
                return re.sub(r'\bsyndromes?\b', r'<button class="term" type="button">\g<0></button>', text)
            lead, inset = define_terms(lead), define_terms(inset)
            definition = ('<p>A <a href="discover/#clebsch-hexagon" data-field="Clebsch hexagon" data-diagram="hexagon-preview" data-headline="Six points, no three on a line. Pair them up in all 15 ways. In exactly 10, the three lines meet at one point.">Clebsch hexagon</a> consists of six points, '
                          'no three on a line. Away from the vertices, there are exactly ten points where '
                          'three joining lines meet.</p>')
        html.append(f'''<section class="exhibit" id="{key}">
<div class="chapter-opening">
<div class="chapter-label"><span>{numerals[n-1]}</span><div class="eyebrow">{escape(field)}</div></div>
<h2>{title}</h2></div>
<div class="story"><p class="finding"><strong>{escape(finding)}</strong></p>{definition}
<p class="setup">{lead}</p><p class="task">{task}</p>{inset}
<details><summary>{why}</summary><p>{answer}</p></details>
<div class="dest">{destinations(links)}</div></div>
<figure><div id="{key}-demo"><noscript>{answer}</noscript></div><figcaption>{note}</figcaption></figure>
</section>''')
        if key == 'absence':
            html.append("""<section class="switching" id="clebsch-hexagon">
<div class="eyebrow">Geometry · visual definition</div>
<h3>What makes a hexagon a Clebsch hexagon?</h3>
<p>Pair the six vertices A–F and draw a line through each pair. There are fifteen ways to do this.
For a Clebsch hexagon, <strong>exactly ten pairings give a single meeting point</strong>.
Each is called a Brianchon point.</p>
<div class="meetings">
<figure><svg viewBox="0 0 350 240" role="img"></svg>
<figcaption>Schematic drawing. The labels move to show where the selected lines meet. The coordinates come from the plane modulo 11.</figcaption></figure>
<div><div class="pair-list"></div><p role="status"></p><button class="show-point">Show this point in the decoder ↑</button></div></div>
<p>Each of the ten Brianchon points lies on three of the fifteen lines. The twelve deep-hole directions lie on none of them.
<a href="discover/#absence">Return to the decoding diagram ↑</a></p>
<h3 id="clebsch-journey">From decoding errors to the icosahedron</h3>
<p>We followed these six points across the map of mathematics. One trail
starts with the ties you just saw. When several codewords are equally close,
the pattern of ties gives us a <a href="docs/#r2">matrix of plus and minus signs</a>.
Those same signs can tell six oscillators which pairs attract and which repel.
The <a href="discover/#clocks">ten clocks above</a> use a larger relative of that matrix.</p>
<p>Project the six coordinate axes onto either of the matrix’s two eigenspaces
and the <a href="docs/#r3">six axes of an icosahedron</a> appear.
Another trail leads from the original hexagon to
<a href="docs/#r1">which gates a quantum code allows</a>.</p>
<p>We tell the story of the six papers in
<a href="guides/clebsch-series/guide.pdf"><em>Clebsch: Rigidity from Sparse Shadows</em> ↗</a>.
<a href="subject/the-clebsch-and-conference-matrix-series/">Browse the series →</a></p>
</section>""")
        if key == 'repair':
            html.append("""<section id="compose" class="switching">
<div class="eyebrow">Composition · two stations</div>
<h3>Combining measurements can halve the work</h3>
<div id="composition"></div>
<details><summary>What must each station tell the other?</summary>
<p>A cost alone leaves out what a reading measures. Each station can say which
combination it can supply, at what cost, and which sources it needs. Then we
can match compatible readings before doing the work.</p>
<p>This two-station illustration uses exact arithmetic and counts each distinct
reading once per method, with the stations recovering independently in the first method. The paper develops the general rule for linear codes over finite
fields. The scales and counters illustrate the same cancellation with ordinary
numbers.</p></details></section>""")
        if key == 'clocks':
            html.append("""<section class="switching" id="switching">
<div class="eyebrow">Metastability · recorded simulation</div>
<h3>Long waits, sudden switches</h3>
<p>Watch the clocks linger near one pattern, then settle near another.
Each horizontal band is one of the six valleys. The hands show its ideal pattern. Blue marks show a close match.
Grey marks show the nearest valley when none is close.</p>
<div id="replay"></div>
<details><summary>How to read the recording</summary>
<p>The little clocks show the ideal pattern for the nearest valley.
Three hands point down in one row or column. The simulation records the nearest
pattern and its overlap with the ten clocks, after allowing for a common rotation.
A perfect match scores 1. Blue marks have overlap above 0.95.</p>
<p>Each step advances 0.02 in rescaled time <i>u</i> = ε<sup>3/2</sup><i>t</i>.
“Next switch” jumps to the first close match with a different valley, ignoring
grey samples. This is one illustrative run at ε = 0.0025, replica 0.
<a href="../conference-noise-metastability/main.pdf">See the switching figure in the paper ↗</a></p>
</details></section>""")
    html.append('<h2>Three more questions</h2><div class="starts">')
    for index in (0,4,5):
        field, links, question, answer = items[index]
        html.append(f'''<article><div class="eyebrow">{escape(field)}</div>
<h3>{escape(question)}</h3>{markdown(answer)}
<div class="dest">{destinations(links)}</div></article>''')
    html.append('</div><h2 id="features">Connections across papers</h2>')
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
    html.append('<p><a href="visual-guides/">All visual guides →</a></p></div>')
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
