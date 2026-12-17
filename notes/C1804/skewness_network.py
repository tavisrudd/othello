"""Proof dependencies and cited sources for the skewness-k3 reader."""
from html import unescape
import json
import re

from skewness_manuscript import ROOT, labels


def claims(nodes):
    return {}


# The last proof combines three separate inputs. In particular, excluding
# odd factors needs both the rational power and the normalized valuations.
USES = {
    'thm:central-density': ['prop:spherical-density', 'eq:odd-power-of-two', 'lem:intervals'],
    'cor:corner': ['prop:spherical-density'],
    'prop:absolute-residue': ['prop:spherical-density'],
    'sec:residue': ['prop:spherical-density', 'prop:absolute-residue'],
    'prop:real-cycle': ['sec:residue'],
    'sub:products': ['prop:absolute-residue'],
    'prop:cm-scale': ['prop:real-cycle', 'sub:products'],
    'prop:cm-descent': ['sub:products', 'prop:cm-scale'],
    'sub:coordinates': ['prop:spherical-density', 'prop:absolute-residue'],
    'sub:comparison': ['sub:products', 'sub:coordinates', 'sub:fibres'],
    'prop:odd-valuations': ['sub:comparison'],
    'eq:odd-power-of-two': ['prop:cm-descent', 'prop:odd-valuations'],
    'lem:intervals': ['prop:spherical-density', 'sec:cm'],
}

# The section and subsection edges give reading context, including the proof
# in Section 7 of the theorem stated at the beginning of Section 1.
CONTEXT = {
    'sec:intro': ['thm:central-density', 'cor:corner'],
    'sec:sphere': ['prop:spherical-density', 'cor:corner'],
    'sec:cycle': ['prop:real-cycle'],
    'sec:cm': ['sub:products', 'prop:cm-scale', 'sub:descent'],
    'sub:descent': ['prop:cm-descent'],
    'sec:odd': ['sub:coordinates', 'sub:fibres', 'sub:comparison',
                'prop:odd-valuations', 'eq:odd-power-of-two'],
    'sec:bounds': ['lem:intervals', 'thm:central-density'],
}

SOURCES = {
    'Geary': ('Geary · recurrence for sample skewness', 'Section 1',
              'The recurrence relates the sampling density to a smaller sample. Evaluating it at six still requires the density for five observations at a range of arguments.'),
    'Mulholland': ('Mulholland · small-sample tables', 'Summary',
                    'The tabulation for sample sizes four through twelve uses singular terms and moment corrections. The present calculation gives the exact central height for six.'),
    'NHO': ('Nakagawa, Hashiguchi and Ono · density approximation', '§§1 and 4, Equation (6)',
            'Their Fourier cosine series approximates the density. Its accuracy at zero and the one-sided slopes there are separate questions.'),
    'Hashimoto': ('Hashimoto · the five-nodal quartic', 'Equation (3.1), Proposition 3.1 and Theorem 4.15, entry t₄',
                  'The five nodes exhaust the complex singular locus. The resolved surface has transcendental lattice with Gram matrix diag(6, 20), whose discriminant determines the character in the Gamma product.'),
    'real-dolgachev-segre': ('Dolgachev · the Segre cubic', '§2',
                             'The zero-skewness condition on centered samples gives the Segre cubic after projectivizing. The density calculation uses a quadratic parametrization.'),
    'cyc-SM': ('Shioda and Mitani · the elliptic factors', '§3',
               'The binary form [3, 0, 10] gives the two period parameters for the first product of elliptic curves.'),
    'cyc-SI': ('Shioda and Inose · the Kummer comparison', 'Theorems 2 and 4',
               'The oriented lattice identifies the surface and gives a degree-two rational map to the Kummer surface of the first product.'),
    'cyc-fields': ('Schütt · transcendental lattices', '§3, Equation (4) and Theorems 5–7',
                   'The Kummer construction multiplies the pairing on the transcendental lattice of the abelian surface by two.'),
    'cyc-sandwich': ('Schütt · degree-two maps', '§2',
                     'The comparison uses the conventions for the rational maps relating a K3 surface, a Kummer surface and a product of elliptic curves.'),
    'cyc-CS': ('Selberg and Chowla · the Gamma product', 'Page 110, formula (2)',
               'The period calculation converts the product over the four elliptic curves into Gamma values. The interval proof independently encloses the resulting prediction using an eta product.'),
    'cyc-Roy': ('Roy · Chowla–Selberg normalization', 'Slides 6–10, formula (1)',
                'The paper uses this normalization when collecting the constants in the formula for the differential scale.'),
    'odd-Dolgachev': ('Dolgachev · the six-coordinate model', '§3, Example 4',
                       'The quadric section of the Segre cubic gives a second model of the K3 surface. The residue comparison introduces a factor of the square root of five.'),
}

# References in the setup of a proof can occur before its numbered statement.
REFERENCES = {
    'prop:spherical-density': ['real-dolgachev-segre'],
    'prop:absolute-residue': ['Hashimoto'],
    'prop:real-cycle': ['Hashimoto'],
    'sub:products': ['cyc-SM', 'cyc-SI', 'cyc-fields', 'cyc-sandwich'],
    'prop:cm-scale': ['cyc-CS', 'cyc-Roy'],
    'sub:coordinates': ['odd-Dolgachev', 'Hashimoto'],
}


def extract(article):
    nodes = {}
    section = ''
    for key, info in labels().items():
        kind = info['kind']
        if kind == 'section':
            section = 'Section '+str(info['number'])
            number = section
            title = re.sub(r'^\d+\.?\s+', '', info['title'])
        elif kind == 'subsection' and key.startswith('sub:'):
            number, title = section+' · Argument', info['title']
        elif key == 'eq:odd-power-of-two':
            number = 'Equation ('+str(info['number'])+')'
            title = 'The ratio is a power of two'
        elif kind in ('theorem', 'proposition', 'lemma', 'corollary'):
            number, title = kind.title()+' '+str(info['number']), info['title']
        else:
            continue
        assert info['page'] and title and f'id="{key}"' in article, key
        nodes[key] = dict(title=title, number=number, page=info['page'],
                          coverage='absent', statusText='Manuscript', detail='',
                          uses=USES.get(key, []), context=CONTEXT.get(key, []),
                          sources=['bib-'+c for c in REFERENCES.get(key, [])])

    entries = dict(re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>', article, re.S))
    assert set(entries) == {'bib-'+key for key in SOURCES}
    for target, entry in entries.items():
        title, where, use = SOURCES[target[4:]]
        text = unescape(re.sub('<[^>]+>', '', entry)).strip()
        urls = re.findall(r'href="(https://(?:doi\.org|arxiv\.org)/[^"]+)"', entry)
        nodes[target] = dict(title=title, number='Source', bib=target,
                             detail=where+'\n\n'+use, citation=text, urls=urls,
                             uses=[], context=[], sources=[])

    for block in re.split(r'(?=<h2 id=")', article):
        heading = re.match(r'<h2 id="(sec:[^"]+)"', block)
        if heading:
            cited = re.findall(r'href="#(bib-[^"]+)"', block)
            nodes[heading[1]]['sources'] = list(dict.fromkeys(cited))
    assert {c for k in nodes if k.startswith('sec:') for c in nodes[k]['sources']} == set(entries)

    # Only the interval lemma carries a computation tag in the published TeX.
    tagged = re.findall(r'\\label\{([^}]+)\}\\evidence\{([^}]+)\}', (ROOT/'bounds.tex').read_text())
    manifest = json.loads((ROOT/'verification/evidence.json').read_text())
    assert manifest['schema'] == 'skewness-k3-evidence-v1'
    name, = manifest['evidence']
    assert tagged == [('lem:intervals', name)] and name == 'central-intervals'
    record = manifest['evidence'][name]
    commands = '\n'.join(record['commands'])
    nodes[name] = dict(title='Rational enclosures for the central density and Gamma value',
                       number='Evidence', detail=record['role']+'\n\nRun from the paper repository root.\n'+commands,
                       uses=[], context=[], sources=[])
    nodes['lem:intervals']['sources'].append(name)
    nodes['lem:intervals']['statusText'] = 'Rational interval proof'
    assert USES.keys() | CONTEXT.keys() | REFERENCES.keys() <= nodes.keys()
    assert all(k in nodes for n in nodes.values() for k in n['uses']+n['context']+n['sources'])
    return nodes
