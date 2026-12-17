"""Render Clebsch I from the published manuscript, including the joint proof."""
from itertools import combinations
import math
from pathlib import Path
import re

import clebsch_series as series
from clebsch_series import KINDS

ROOT = Path.home() / 'src/math-papers/clebsch-rigidity'
SYMBOLS = Path(__file__).resolve().parents[2] / 'papers/clebsch-rigidity/notation/symbols.tex'
PDF = ROOT / 'clebsch_rigidity.pdf'
JOINT = 'thm:conference-two-graphs'
COROLLARY = 'cor:conference-cubic-geometry'


def source_text():
    main = PDF.with_suffix('.tex').read_text()
    source = main.split(r'\end{abstract}')[1]
    source = source.replace(r'\section{Conclusion}',r'\section{Conclusion}\label{sec:rigidity-10}')
    source = source.replace(r'[label=(\roman*),leftmargin=2em]',
                            r'[label=\textup{(\roman*)},leftmargin=2.4em]')
    remarks = iter(('attribution','classical','extension','sharpness','regimes','conductor'))
    source = re.sub(r'\\begin\{remark\}\[[^]]+\](?!\s*\\label)',
                    lambda m:m[0]+r'\label{rem:'+next(remarks)+'}',source)
    return main, source


def extract(source):
    return series.extract(source,PDF)


def petersen(body):
    """Reproduce the printed matching styles and the disjoint-pair graph."""
    matchings = re.findall(r'T_(\d)=(\d\d\|\d\d\|\d\d)',body)
    vertices = re.findall(r'\\node\[pvertex\] \(p(\d\d)\) at \((-?\d+):([.\d]+)\)',body)
    assert len(matchings)==5 and len(vertices)==10
    assert sorted(edge for _, row in matchings for edge in row.split('|')) == [
        a+b for a,b in combinations('012345',2)]

    def point(angle,r):
        a = math.radians(float(angle))
        return (round(130+r*math.cos(a),2),round(130-r*math.sin(a),2))

    def line(a,b,dash='',ink='currentColor'):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="2" stroke-dasharray="{dash or "none"}"/>')

    def graph(title, positions, lines):
        nodes = ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="var(--paper)" stroke="currentColor"/>'
                        f'<text x="{x}" y="{y+6}" text-anchor="middle" fill="currentColor">{key}</text>'
                        for key,(x,y) in positions.items())
        return (f'<svg viewBox="0 0 260 260" role="img" aria-label="{title}" '
                f'style="width:100%;font-size:18px">{lines}{nodes}</svg>')

    hexagon = {str(i):point(90-i*60,106) for i in range(6)}
    lines = legend = ''
    styles = [('','var(--blue)'),('8 4','var(--rust)'),('2 3','currentColor'),
              ('9 3 2 3','var(--blue)'),('15 6','currentColor')]
    for i, row in matchings:
        style = styles[int(i)]
        lines += ''.join(line(hexagon[a],hexagon[b],*style) for a,b in row.split('|'))
        legend += ('<div style="display:flex;gap:.7em;justify-content:center;align-items:center"><svg width="48" height="12" aria-hidden="true">'+
                   line((0,6),(46,6),*style)+rf'</svg> \(T_{i}={row}\)</div>')
    pairs = {key:point(angle,64*float(radius)) for key,angle,radius in vertices}
    edges = [line(pairs[a],pairs[b]) for a,b in combinations(pairs,2) if set(a).isdisjoint(b)]
    assert len(edges)==15
    return ('<div style="display:flex;flex-wrap:wrap;justify-content:space-evenly;text-align:center">'
            '<div style="flex:0 1 260px">The five matchings'+graph('Five perfect matchings',hexagon,lines)+
            legend+r'</div><div style="flex:0 1 260px">\(KG(5,2)\)'+
            graph('Petersen graph with disjoint pairs adjacent',pairs,''.join(edges))+
            r'<div>\(\{T_i,T_j\}\mapsto ij\)</div>Brianchon point<br>Support pair</div></div>')


def article(dest):
    main, source = source_text()
    html = series.article(dest,main,source,extract(source),feedback='Clebsch-Rigidity',
                          symbol_file=SYMBOLS, counts=(26,17),own_papers=1,
                          diagrams={'fig:synthematic-petersen':petersen})
    assert f'id="proof-{JOINT}"' in html
    html = html.replace(f'id="{COROLLARY}" data-for=', f'id="{COROLLARY}" data-proof="{JOINT}" data-for=')
    routes = {'Computational':'computational-strengthenings-of-clebsch-syndrome-rigidity-companion',
              'Passant':'reconstructing-pg-2-13-its-conic-and-polarity-from-the-minimum-words-of-a-binary-conic-code'}
    for key,slug in routes.items():
        assert (dest.parents[2]/'paper'/slug/'index.html').is_file()
        html,n = re.subn(r'(<li id="bib-Rudd'+key+r'2026">\s*<p>T\. Rudd, )(.*?)(, [Cc]ompanion)',
                         rf'\1<a href="paper/{slug}/">\2</a>\3', html)
        assert n==1
    return html
