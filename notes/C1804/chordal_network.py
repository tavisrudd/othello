"""Explicit references in the released paper, without inferred Lean coverage."""
from html import unescape
import re
from chordal_manuscript import extract as labels, source_text, KINDS


def extract(article):
    nodes = {}
    for key, info in labels(source_text()[1]).items():
        if info['kind'] not in KINDS.split('|'):
            continue
        status = 'Manuscript'
        detail = ''
        if key == 'prop:singular-members':
            status = 'Computer-assisted'
            detail = ('Appendix A identifies the trusted Singular calculation over number fields '
                      'and the independent resultant check modulo two primes.')
        nodes[key] = dict(title=info['title'],number=info['kind'].title()+' '+info['number'],
                          page=info['page'],coverage='absent',statusText=status,detail=detail,
                          uses=[],context=[],sources=[])
    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>',article,re.S))
    # The historical notes immediately following statements credit earlier work.
    # Keep them separate from the dependencies of the self-contained proofs.
    context = {
        'thm:pencil': ['PinardinZhang2025'],
        'thm:reconstruction': ['CTZ2025','CheltsovEtAl2025Chordal'],
        'prop:singular-members': ['PinardinZhang2025','CMTZ2025II'],
    }
    descriptions = {
        'Klein1888': ('Klein · icosahedral invariants', 'Part I, II §13 (55) and Part II, IV §2 (14)–(15)',
                      'The degree-twelve binary form vanishes at the vertices of the icosahedron. The degree-six ternary invariant restricts to a multiple of this form on the conic.'),
        'PinardinZhang2025': ('Pinardin and Zhang · the pencil', '§6.2, (6.3)–(6.4) and §7',
                              'The pencil and its chordal pair over the complex numbers, and the special members with five singular points.'),
        'CTZ2025': ('Cheltsov, Tschinkel and Zhang · automorphisms', 'Proposition 7.3(8)',
                    'The characteristic-zero automorphism group in Theorem 1.3(a).'),
        'CheltsovEtAl2025Chordal': ('Cheltsov et al. · chordal automorphisms', '§5',
                                   'The automorphism group of the chordal cubic over the complex numbers.'),
        'CMTZ2025II': ('Cheltsov et al. · singular members', 'Lemma 8.3',
                       'Identification of the two members with five A₂ singularities each.'),
        'Macaulay1902': ('Macaulay · elimination', 'Resultant calculation',
                         'The second computation in Proposition 4.3 checks the resultant modulo two primes.'),
        'Bleher2002': ('Bleher · module structure', '§3.3', 'The length-two module in the proof of Proposition 6.3.'),
    }
    for owner, keys in context.items():
        paragraph = article.split(f'class="statement" id="{owner}"')[1].split('</div>',1)[1].split('</p>',1)[0]
        for key in keys:
            assert f'href="#bib-{key}"' in paragraph
            nodes[owner]['sources'].append('bib-'+key)
    # Only count references in the bodies. Proof headings link back to their statement.
    for kind, key, body in re.findall(
            r'<div class="(statement|written)"(?: data-part="[^"]+")? id="[^"]+" data-for="([^"]+)"><h[34]>.*?</h[34]>(.*?)</div>',
            article,re.S):
        owner = nodes[key]
        for target in re.findall(r'href="#([^"]+)"',body):
            if target in entries:
                group = 'sources'
            elif target in nodes and target != key:
                group = 'uses' if kind=='written' else 'context'
            else:
                continue
            if target not in owner[group]:
                owner[group].append(target)
    for key, (title,where,detail) in descriptions.items():
        target = 'bib-'+key
        entry = entries[target]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip()
        nodes[target] = dict(title=title,number='Source',bib=target,
            detail=where+'\n\n'+detail,citation=text,urls=re.findall(r'href="(https?://[^"]+)"',entry),
            uses=[],context=[],sources=[])
    assert all(target in nodes for n in nodes.values() for target in n['sources'])
    assert 'thm:frame-determinant' in nodes['thm:pencil']['uses']
    assert 'bib-Macaulay1902' in nodes['prop:singular-members']['sources']
    return nodes


def claims(nodes):
    return {}
