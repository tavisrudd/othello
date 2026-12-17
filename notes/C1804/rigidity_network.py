"""Index the published proofs and their cited literature for Clebsch I."""
from html import unescape
import re

from rigidity_formal import claims
from rigidity_manuscript import extract as labels, source_text, JOINT, COROLLARY, KINDS

SOURCES = {
    'Dye1991': ('Dye · Clebsch hexagons', '§§2.2–2.3, Theorems 1–3',
                'The equality case in the Brianchon bound identifies the hexagon. Dye also describes its stabilizer and associated conic.'),
    'Edge1956': ('Edge · the finite geometry', '§§19–20 and 29–32',
                 'The finite-plane configuration and its five self-polar triangles supply the geometric interpretation of the matchings.'),
    'MendelsohnRosa1985': ('Mendelsohn and Rosa · one-factorizations', 'The complete graph on six vertices',
                           'Uniqueness up to relabelling lets the line-bound proof fix three matchings before solving for the coordinates.'),
    'BBS2010': ('Blokhuis, Brouwer and Szőnyi · line covers', 'Proposition 1.6',
                'The upper bound in the conic-filling window follows from the elliptic line-cover bound.'),
    'Hirschfeld1998': ('Hirschfeld · the nucleus theorem', 'Page 177',
                       'The common nucleus of the tangents to an oval in even order is used to exclude even fields.'),
    'BallLavrauw2019': ('Ball and Lavrauw · extensions of arcs', 'Theorems 39–41',
                        'The paper compares the hypotheses of extension theorems with its six-arc rigidity criterion.'),
    'RuddComputational2026': ('Rudd · computational companion', 'Finite enumerations',
                              'The companion treats the computational strengthenings and examples separately.'),
    'HaemersParsaeiMajd2022': ('Haemers and Parsaei Majd · conference matrices', '§2',
                               'The order-six classification provides context. The proof computes the matrix square directly.'),
    'CTZ2025': ('Cheltsov, Tschinkel and Zhang · cubic threefolds', '§7, equations (7.4)–(7.5), Proposition 7.3',
                'The classification gives an equation for a cubic already assumed to have six nodes. The node calculation here is independent.'),
    'HassettTschinkel2010': ('Hassett and Tschinkel · determinantal hypersurfaces', '§3, Proposition 10',
                              'The paired surface construction gives geometric context. The manuscript checks the singular locus in its own coordinates.'),
}


def extract(article):
    nodes = {}
    for key, info in labels(source_text()[1]).items():
        if info['kind'] not in KINDS.split('|'):
            continue
        title = info['title'].replace('$A_5$','A₅').replace('--','–')
        nodes[key] = dict(title=title,number=info['kind'].title()+' '+info['number'],
                          page=info['page'],coverage='absent',statusText='Manuscript',
                          detail='',uses=[],context=[],sources=[])
    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>',article,re.S))
    # Read through the QED marker so that a displayed table cannot truncate a proof.
    blocks = re.findall(r'<div class="statement" [^>]*data-for="([^"]+)"><h3>.*?</h3>(.*?)</div>',
                        article,re.S)
    proofs = re.findall(r'<div class="written" [^>]*data-for="([^"]+)"><h4>.*?</h4>(.*?)<span class="qed"',
                        article,re.S)
    assert len(blocks)==len(nodes) and len(proofs)==17
    for kind,key,body in [('statement',*b) for b in blocks]+[('written',*b) for b in proofs]:
        owners = [key,COROLLARY] if kind=='written' and key==JOINT else [key]
        for target in re.findall(r'href="#([^"]+)"',body):
            if target in entries:
                group = 'sources'
            elif target in nodes and target not in owners:
                group = 'uses' if kind=='written' else 'context'
            else:
                continue
            for owner in owners:
                if target not in nodes[owner][group]:
                    nodes[owner][group].append(target)
    assert 'href="#bib-CTZ2025"' in article.split('id="sec:conference-two-graphs"')[1].split('id="'+JOINT+'"')[0]
    nodes[COROLLARY]['sources'].append('bib-CTZ2025')
    nodes[COROLLARY]['context'].append(JOINT)
    nodes[COROLLARY]['detail'] = ('Corollary 8.2 is over ℚ. Section 9 also describes a result in positive characteristic. '
                                  'The linked Lean revision covers the singular locus in characteristic zero only.')
    for key,(title,where,detail) in SOURCES.items():
        target = 'bib-'+key
        entry = entries[target]
        text = unescape(re.sub('<[^>]+>','',entry)).strip().replace(r'\PG',r'\mathrm{PG}')
        nodes[target] = dict(title=title,number='Source',bib=target,
            detail=where+'\n\n'+detail,citation=text,urls=re.findall(r'href="(https?://[^"]+)"',entry),
            uses=[],context=[],sources=[])
    assert all(target in nodes for n in nodes.values() for target in n['sources'])
    assert set(nodes['thm:rigidity']['uses'])=={'lem:chord-defect','lem:six-arc-line-bound'}
    assert 'bib-HassettTschinkel2010' in nodes[COROLLARY]['sources']
    return nodes
