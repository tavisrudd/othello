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
    assert set(result) == {'split', 'pass', 'sync', 'cayley', 'orbit'}
    return result


def profile():
    main = (ROOT/'main.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$', main, re.M))
    return dict(directory='../kuramoto-split-square-barrier/', pdf='main.pdf',
                scenes=scenes(), macros=macros, start='thm:barrier',
                notationScopes=['part:general'], products=['uv', 'uvw', 'Jxyz', 'yz', 'sp'],
                sections={'paper-start': 'thm:barrier', 'sec:barrier': 'thm:barrier',
                          'sec:branch': 'sec:branch', 'sec:pass': 'sec:pass',
                          'sec:cayley': 'sec:cayley', 'sec:skewness': 'sec:skewness',
                          'sec:appendix': 'sec:appendix'},
                visuals={'thm:barrier': 'pass', 'sec:branch': 'split',
                         'sec:pass': 'pass', 'part:continuation': 'sync',
                         'sec:cayley': 'cayley', 'sec:skewness': 'orbit',
                         'sec:appendix': 'cayley'})


def claims(nodes):
    return {}


SOURCES = {
    'TSS': ('Townsend, Stillman and Strogatz · the unsplit square', 'Section III.A, Equation (2) and Figure 3',
            'Section 5 obtains an inverse-displacement escape time for one orbit of this unsplit example. The random-start statistic is a separate question.'),
    'OK': ('O’Keeffe · splitting the square', 'Table II and Appendix A',
           'The theorem takes the corrected branch from this construction. Section 2 uses the balance equations and the Hessian on that branch.'),
    'sharp': ('O’Keeffe · critical connectivity', 'Equation (B1) and Appendix G',
              'The split family approaches the sharp connectivity threshold. The continuation to synchrony follows O’Keeffe’s descent ray after reversing the parameter and cyclically relabelling the groups.'),
    'WSG': ('Wiley, Strogatz and Girvan · basins of twisted states', 'Section 1',
            'Their study asks which starting conditions approach a twisted state on a ring. Here the barrier measures the least energy needed to leave a state.'),
    'BMS': ('Berglund, Medvedev and Simpson · barriers between twists', 'Proposition 4.12 and Section 5.1',
            'Their nearest-neighbour ring calculation identifies saddles between twists. The strict bound on twist excludes a quarter turn on four sites.'),
    'LZ': ('Lepsveridze and Zhang · decreasing the energy', 'Lemma 11',
           'On the unsplit square, opposite rotations of two adjacent groups lower the energy.'),
    'product': ('O’Keeffe · the three-sine product', 'Equations (6)–(8), Figures 4–5 and Section IV',
                'O’Keeffe gives the exact product and its four cubic minimizing directions on the sphere. Section 4 relates these directions to the four passes in the limiting split model. Figure 5 measures displacement across an incoming orbit, whereas Section 5 here varies the initial position along one orbit.'),
    'PSW': ('Plaumann, Sinn and Wesner · the Cayley cubic', 'Example 2.8',
            'The determinant of the three-by-three matrix places the boundary of the positive definite region on the Cayley cubic.'),
    'Huy': ('Huybrechts · the Segre cubic', 'PDF pages 80 and 257',
            'Appendix A identifies the four passes with the nodes of the Segre cubic whose last two signs agree.'),
    'skew': ('Rudd · sample skewness', 'Appendix A',
             'The chart with equal, nonzero fifth and sixth coordinates identifies the critical surface inside the cubic of six observations with zero skewness.'),
    'noise': ('Rudd · binary states of ten oscillators', 'Equation (7) and Theorem 3.1',
              'After switching each row to make its fifth sign positive, four rows agree in columns five and six. Their Gram matrix determines the agreement block and recovers the factor 8/9 in the restoring rates.'),
}

# Distinguish steps in the argument from the geometric interpretation in §4.
USES = {
    'thm:barrier': ['sec:branch', 'sec:pass'],
    'sec:pass': ['part:lower', 'part:path', 'part:continuation'],
    'part:continuation': ['part:path'],
    'part:contact': ['part:lower'],
}
CONTEXT = {
    'sec:barrier': ['thm:barrier', 'part:earlier'],
    'sec:branch': ['part:rotations', 'part:constants', 'part:stiffness'],
    'sec:pass': ['part:contact'],
    'sec:cayley': ['part:sign', 'part:passes', 'part:surface', 'sec:appendix'],
    'sec:appendix': ['part:surface', 'part:segre', 'part:conference'],
    'part:sign': ['part:rotations'],
    'part:passes': ['part:sign', 'part:contact', 'part:path'],
    'part:surface': ['part:passes'],
    'part:segre': ['part:surface'],
    'part:conference': ['part:segre'],
    'sec:skewness': ['part:orbit', 'part:general'],
    'part:orbit': ['part:rotations', 'part:path', 'part:passes'],
    'part:general': ['part:sign'],
}


def extract(article):
    nodes = {}
    section = ''
    for key, info in labels().items():
        kind = info['kind']
        if kind == 'section':
            section = 'Appendix A' if key == 'sec:appendix' else 'Section '+info['number']
            number = section
            title = info['title'].split(' ', 1)[1]
        elif kind == 'paragraph':
            number = section+' · '+{'Section 1': 'Background', 'Section 2': 'Setup',
                                    'Section 3': 'Proof step',
                                    'Section 4': 'Geometry',
                                    'Section 5': 'Interpretation',
                                    'Appendix A': 'Application'}[section]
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

    # Keep the statement and its proof connected to their respective sections.
    for block in re.split(r'(?=<h2 id=")', article):
        heading = re.match(r'<h2 id="(sec:[^"]+)"', block)
        if not heading:
            continue
        theorem = re.search(r'<div class="statement" id="thm:barrier".*?</div>', block, re.S)
        for cite in re.finditer(r'href="#(bib-[^"]+)"', block):
            key = 'thm:barrier' if theorem and theorem.start() < cite.start() < theorem.end() else heading[1]
            if cite[1] not in nodes[key]['sources']:
                nodes[key]['sources'].append(cite[1])
        # Include only the citations within each passage, even when the next
        # section begins without a paragraph heading.
        passages = re.split(r'<(?:h4|p) [^>]*id="(part:[^"]+)">', block)
        for key, body in zip(passages[1::2], passages[2::2]):
            nodes[key]['sources'] = list(dict.fromkeys(re.findall(r'href="#(bib-[^"]+)"', body)))
    assert nodes['thm:barrier']['sources'] == ['bib-OK']
    assert nodes['part:continuation']['sources'] == ['bib-sharp']
    assert nodes['part:orbit']['sources'] == ['bib-TSS', 'bib-product']
    assert nodes['part:sign']['sources'] == nodes['part:passes']['sources'] == ['bib-product']
    assert {k for n in nodes.values() for k in n['sources']} == set(entries)
    assert all(k in nodes for n in nodes.values() for k in n['uses']+n['context'])
    return nodes
