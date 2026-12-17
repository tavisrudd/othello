"""Reader navigation and citation context for kuramoto-split-square-barrier."""
from html import unescape
from pathlib import Path
import re

from barrier_manuscript import ROOT, labels


def scenes():
    pages = labels()
    source = Path(__file__).with_name('barrier.html').read_text()
    source = source.replace('../math-papers-summary/', '')
    source = re.sub(r'main.pdf#page=@page\(([^)]+)\)',
                    lambda m: '../kuramoto-split-square-barrier/main.pdf#page='+str(pages[m[1]]['page']), source)
    pattern = r'<section id="([^"]+)">.*?<h2>(.*?)</h2>(.*?)</div>\s*<figure[^>]*>(.*?)</figure>'
    result = {key: dict(title=title, text=text, figure=figure)
              for key, title, text, figure in re.findall(pattern, source, re.S)}
    assert set(result) == {'split', 'pass', 'sync', 'cayley'}
    return result


def profile():
    main = (ROOT/'main.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$', main, re.M))
    return dict(directory='../kuramoto-split-square-barrier/', pdf='main.pdf',
                scenes=scenes(), macros=macros, start='thm:barrier',
                sections={'paper-start': 'thm:barrier', 'sec:barrier': 'thm:barrier',
                          'sec:branch': 'sec:branch', 'sec:pass': 'sec:pass',
                          'sec:cayley': 'sec:cayley'},
                visuals={'thm:barrier': 'pass', 'sec:branch': 'split',
                         'sec:pass': 'pass', 'part:continuation': 'sync',
                         'sec:cayley': 'cayley'})


def claims(nodes):
    return {}


SOURCES = {
    'TSS': ('Townsend, Stillman and Strogatz · the unsplit square', 'Section 1',
            'The four equal groups give the degenerate starting configuration.'),
    'OK': ('O’Keeffe · splitting the square', 'Table II and Appendix A',
           'The theorem takes the corrected branch from this construction. Section 2 uses the balance equations and the Hessian on that branch.'),
    'sharp': ('O’Keeffe · critical connectivity', 'Section 1',
              'The limiting connectivity of the split family reaches the sharp threshold.'),
    'PSW': ('Plaumann, Sinn and Wesner · the Cayley cubic', 'Example 2.8',
            'The determinant of the three-by-three matrix places the boundary of the positive definite region on the Cayley cubic.'),
    'Huy': ('Huybrechts · the Segre cubic', 'PDF pages 80 and 257',
            'The closing section places the four saddle points in a section of the Segre cubic.'),
    'skew': ('Rudd · sample skewness', 'Section 4',
             'The critical surface is a section of the cubic for six observations with zero skewness.'),
    'noise': ('Rudd · binary states of ten oscillators', 'Equation (7)',
              'The four saddle partitions pick out the rows where columns five and six agree. The correspondence concerns the limiting energy surface.'),
}

# Distinguish steps in the argument from the geometric interpretation in §4.
USES = {
    'thm:barrier': ['sec:branch', 'sec:pass'],
    'sec:pass': ['part:lower', 'part:path', 'part:continuation'],
    'part:continuation': ['part:path'],
}
CONTEXT = {
    'sec:barrier': ['thm:barrier'],
    'sec:branch': ['part:constants', 'part:rotations', 'part:stiffness'],
    'sec:cayley': ['sec:branch', 'sec:pass'],
}


def extract(article):
    nodes = {}
    section = ''
    for key, info in labels().items():
        kind = info['kind']
        if kind == 'section':
            section = 'Section '+info['number']
            number = section
            title = info['title'].split(' ', 1)[1]
        elif kind == 'paragraph':
            number = section+' · '+('Proof step' if section == 'Section 3' else 'Setup')
            title = info['title'].rstrip('.')
        elif key == 'thm:barrier':
            number = 'Theorem '+info['number']
            title = 'The energy barrier to synchrony'
        else:
            continue
        nodes[key] = dict(title=title, number=number, page=info['page'],
                          coverage='absent', statusText='Manuscript', detail='',
                          uses=USES.get(key, []), context=CONTEXT.get(key, []), sources=[])

    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>', article, re.S))
    assert set(entries) == {'bib-'+key for key in SOURCES}
    for target, entry in entries.items():
        title, where, use = SOURCES[target[4:]]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip()
        # The explorer labels external links as DOI or arXiv. The reference pane
        # retains the full bibliography, including local papers and lecture notes.
        urls = re.findall(r'href="(https://(?:doi\.org|arxiv\.org)/[^"]+)"', entry)
        nodes[target] = dict(title=title, number='Source', bib=target,
                             detail=where+'\n\n'+use, citation=text, urls=urls,
                             uses=[], context=[], sources=[])

    # Assign each citation to its enclosing section or theorem. The proof has
    # its own section and no independent bibliography.
    for block in re.split(r'(?=<h2 id=")', article):
        heading = re.match(r'<h2 id="(sec:[^"]+)"', block)
        if not heading:
            continue
        theorem = re.search(r'<div class="statement" id="thm:barrier".*?</div>', block, re.S)
        for cite in re.finditer(r'href="#(bib-[^"]+)"', block):
            key = 'thm:barrier' if theorem and theorem.start() < cite.start() < theorem.end() else heading[1]
            if cite[1] not in nodes[key]['sources']:
                nodes[key]['sources'].append(cite[1])
    assert nodes['thm:barrier']['sources'] == ['bib-OK']
    assert {k for n in nodes.values() for k in n['sources']} == set(entries)
    assert all(k in nodes for n in nodes.values() for k in n['uses']+n['context'])
    return nodes
