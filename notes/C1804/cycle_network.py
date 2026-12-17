"""Reader itinerary and direct manuscript dependencies for cycle-power-cusps."""
from html import unescape
import re

from cycle_pilot.cycle_manuscript import labels, ROOT

ASSETS = "plates"

# Each entry links an existing plate to the passage it illuminates.
STEPS = {
    'thm:cusp': ('Tangents', 4, 'Why the two slopes disagree',
                 'At the pentagon ratio 5/2, a step of size x to the left costs order x³⁄⁵. The same step to the right gains order x⁷⁄⁵.',
                 'Divide each change by x. The first quotient grows without bound and the second tends to zero. What selects these two powers?'),
    'thm:farey': ('Zeros', 2, 'One progression shifts by a signed fifth',
                  'Approach 5/2 along fractions p/b with 2p − 5b equal to +1 or −1. Reflect the zeros at the far end of the product back towards the origin.',
                  'The progressions at 2/5 and 3/5 pair off. The two that remain start at 1 and 1 ± 1/5. The sign records which side of the rational we approached.'),
    'sec:fourier': ('Window', 3, 'The shifted zeros determine the exponent',
                    'The Fourier transform turns the two remaining progressions into a window with a power of sine at its edge.',
                    'Moving the window a distance x loses a strip. Near the edge the integrand behaves like a power with exponent ±2/5. Integration adds one to the exponent.'),
    'lem:sample': ('Grid', 1, 'Why an equally spaced grid suffices',
                   'On the closed circle at radius 2/5, a nonedge must span strictly more than 2/5 of a turn. On five equally spaced points every pair is adjacent. On seven points the first nonedge lies three steps away.',
                   'For an arbitrary sample, the gap constraints form a directed graph. A limiting cycle gives a rational gap b/p, with p at most the sample budget. This lets us move to a grid while preserving nonedges.'),
    'thm:sample': ('Budget', 5, 'The best grid can stay fixed for five budgets',
                   'At 5/2, the twelve-point grid gives the fraction 12/5. The best ratio next increases at seventeen points. Try changing the budget below the diagram.',
                   'Each grid with p points gives the ratio p divided by the first integer strictly above 2p/5. Compare these fractions for every p up to the budget. The general theorem gives the eventual spacing for every reduced rational.'),
}

TITLES = {
    'thm:cusp':'The two one-sided powers', 'thm:sample':'The eventual sampling law',
    'thm:farey':'The expansion along Farey neighbours', 'lem:sample':'A greatest finite sample',
    'thm:profile':'The periodic correction at small support',
    'eq:grid':'Theta as a grid average', 'eq:reciprocal':'The reciprocal Turán parameter',
}
USES = {'thm:cusp':['thm:farey'], 'thm:farey':['eq:grid'],
        'thm:sample':['lem:sample','thm:farey'], 'thm:profile':['eq:grid','eq:reciprocal']}
CONTEXT = {'thm:farey':['sec:endpoints','sec:fourier','sec:constants'],
           'thm:sample':['thm:cusp'], 'thm:profile':['sec:support'],
           'sec:periodic':['thm:cusp','eq:reciprocal']}
REFERENCES = {
    'BPT':('Bachoc, Pêcher and Thiéry','Theorem 1.2 gives the grid formula. Equation (2) supplies the vertex-transitive identity.'),
    'DBBZ':('de Boer, Buys and Zuiddam','Section 4 sets the circle conventions. Remark 3.11 gives context for continuity.'),
    'GM':('Gorbachev and Manoshina','Theorem 2 supplies the discrete extremal problem. Theorem 1 gives the earlier small-support estimate.'),
    'I':('V. I. Ivanov','Theorem 1 supplies continuity for the reciprocal parameter.'),
    'II':('V. I. Ivanov and A. V. Ivanov','Theorem 2 gives continuity. Theorem 3 provides context for the shifted product in the small-support proof.'),
}
CITES = {'eq:grid':['BPT'], 'eq:reciprocal':['GM','BPT'], 'lem:sample':['DBBZ'],
         'thm:cusp':['I','II'], 'thm:profile':['II'], 'sec:support':['GM','II']}


def profile():
    plates = dict(re.findall(r'\[!\[Plate (\d+)\. ([^\]]+)\]', (ROOT/'README.md').read_text()))
    steps = {}
    for key,(tab,plate,title,intro,lesson) in STEPS.items():
        assert (ROOT/f'visual_proof/pages/page-{plate+1}.png').is_file()
        steps[key] = dict(tab=tab, plate=plate, title=title, intro=intro, lesson=lesson,
                          alt=plates[str(plate)], budget=key=='thm:sample')
    return dict(directory='../cycle-power-cusps/', pdf='main.pdf', start='thm:cusp',
                sections={'paper-start':'thm:cusp','sec:slopes':'thm:cusp',
                          'sec:known':'eq:grid','sec:progressions':'thm:farey',
                          'sec:sampling':'lem:sample','sec:periodic':'thm:profile'},
                visuals=steps, macros={}, products=["aB","cp","pc","ab","bp","ac"])


def claims(nodes):
    return {}


def extract(article):
    nodes = {}
    for key, row in labels().items():
        if row['kind'] in ('proof','citation'):
            continue
        title = TITLES.get(key, re.sub(r'^[\d.]+ ', '', row['title']))
        number = (row['kind'].title()+' '+str(row['number'])).strip()
        nodes[key] = dict(title=title, number=number, page=row['page'], coverage='absent',
                          statusText='Manuscript', detail='', uses=USES.get(key, []),
                          context=CONTEXT.get(key, []), sources=['bib-'+k for k in CITES.get(key, [])])
    entries = dict(re.findall(r'<li id="bib-([^"]+)">(.*?)</li>', article, re.S))
    assert entries.keys() == REFERENCES.keys()
    for key, entry in entries.items():
        title, detail = REFERENCES[key]
        nodes['bib-'+key] = dict(title=title, number='Source', bib='bib-'+key, detail=detail,
            citation=unescape(re.sub('<[^>]+>', '', entry)).strip(),
            urls=re.findall(r'href="(https://arxiv.org/[^"]+)"', entry), uses=[], context=[], sources=[])
    for block in re.split(r'(?=<h2 id=")', article):
        heading = re.match(r'<h2 id="(sec:[^"]+)"', block)
        if heading:
            nodes[heading[1]]['sources'] = list(dict.fromkeys(re.findall(r'href="#(bib-[^"]+)"', block)))
    return nodes
