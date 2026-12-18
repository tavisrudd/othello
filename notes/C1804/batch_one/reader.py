"""Private Reader setup for the three checked batch_one manuscript layouts."""
from html import unescape
import json
import re

from . import manuscripts as ms
from reader_notation import glossary


# Each step selects a printed illustration. The guide's cover is page one.
PAPERS = {
    ms.TRACE: ('robust-recovery-of-sign-matrices-from-balanced-fourth-traces',
        'Balanced Fourth Traces', 'matchings.pdf', {
            'thm:robust': (10,'Errors','Recovery from corrupted readings'),
            'eq:trace': (1,'Trace','Why the rounding threshold is strict'),
            'eq:bit': (2,'Parity','The bit retained by a half'),
            'thm:clean': (11,'Basis','Reconstruction without errors'),
            'eq:cube': (3,'Square','Four readings isolate a mixed coefficient'),
            'lem:seven': (4,'Matchings','Seven matchings separate the possibilities'),
            'sec:protection': (8,'Protection','How evaluation blocks protect recovery'),
            'thm:checks': (12,'Distance','A fixed number of errors'),
            'prop:vote': (13,'Votes','A vote from disjoint readings'),
        }, {'sec:1':'thm:robust','sec:2':'eq:trace','sec:clean':'thm:clean',
            'sec:matchings':'lem:seven','sec:checks':'thm:checks'}),
    ms.LISTS: ('when-adaptation-saves-lists-in-two-resource-allocation',
        'Two-Resource Allocation', 'walk.pdf', {
            'thm:precision': (3,'Precision','When adaptive and fixed costs separate'),
            'sec:walk': (1,'Walk','Locating the boundary on a diagonal'),
            'thm:lists': (2,'Turn','Changing the high option at a turn'),
        }, {'sec:1':'thm:precision','sec:fixed':'thm:precision','sec:3':'thm:precision',
            'sec:4':'thm:precision','sec:6':'thm:lists'}),
    ms.GRID: ('counting-grid-sets-with-few-predecessors',
        'Grid Sets with Few Predecessors', 'grid-guide.pdf', {
            'thm:sharp': (6,'Sharp rate','The lower bound at the sharp rate'),
            'prop:states': (1,'States','What a deletion can reveal'),
            'thm:scores': (3,'Band','Independent choices along a diagonal'),
            'prop:upper': (4,'Path','Counting predecessors along a staircase'),
            'sec:sharp': (5,'Overlap','The sum of squares in the upper estimate'),
            'lem:lower': (6,'Density','A density that attains the rate'),
            'thm:one': (2,'Stars','What changes with one predecessor'),
            'thm:fixed': (2,'Fixed bound','From one predecessor to a fixed bound'),
            'sec:few': (7,'Scores','A threshold that distinguishes two scores'),
            'thm:sharpscores': (8,'Levels','The sparse-level regime'),
        }, {'sec:intro':'thm:sharp','sec:states':'prop:states','sec:order':'thm:scores',
            'sec:one':'thm:one','sec:fixed':'thm:fixed'}),
}


# Direct dependencies checked against the written arguments.
USES = {
    ms.TRACE: {'thm:robust': ['lem:seven'], 'thm:checks': ['thm:clean']},
    ms.LISTS: {'thm:precision': ['lem:axes', 'lem:row'], 'lem:axes': ['lem:run'],
               'thm:lists': ['lem:row'], 'prop:queries': ['prop:columns']},
    ms.GRID: {'thm:sharp': ['prop:upper', 'lem:lower'], 'lem:ck': ['prop:upper', 'lem:lower'],
              'thm:sharpscores': ['lem:ck'], 'thm:scores': ['lem:boxes']},
}


class Reader:
    ASSETS = 'plates'

    def __init__(self, alias):
        self.alias = alias
        self.slug,self.title,self.guide,self.steps,self.sections = PAPERS[alias]
        self.route = f'paper/{self.slug}/proof/'
        self.root = ms.PAPERS/alias
        self.index = ms.labels(alias)

    def article(self, book):
        body = ms.article(self.alias)
        for key, numbers in ms.ROUTES[self.alias].items():
            row = self.index[key]
            heading = f'<h3><a href="#{key}">{row["title"]}</a></h3>'
            if body.count(heading) != 1:
                raise ValueError(f'Missing or duplicated proof destination {key}')
            links = ' · '.join(f'<a data-passage href="@route/#{section}">§{n}</a>'
                               for section, n in zip(row['route'], numbers, strict=True))
            body = body.replace(heading, heading + f'<div class="jumpbar">Proof in {links}</div>')
        symbols = glossary(self.index,[self.root/'notation/symbols.tex'])
        if not symbols:
            raise ValueError('Missing notation')
        payload = json.dumps(symbols,ensure_ascii=False).replace('</',r'<\/')
        return body.replace('type="application/json">[]</script>',f'type="application/json">{payload}</script>')

    def profile(self):
        labels = re.findall(r'!\[([^\]]+)\]\(visual_proof/pages/page-(\d+)\.png\)',
                            (self.root/'README.md').read_text())
        visuals = {}
        for key,(n,tab,title) in self.steps.items():
            alt = labels[n][0]
            if not alt.startswith(f'Plate {n}. '):
                raise ValueError(f'Plate number mismatch {key}')
            visuals[key] = dict(tab=tab,title=title,plate=n,alt=alt,
                intro=alt.split('. ',1)[1],lesson='')
        start = next(iter(self.steps))
        return dict(directory=f'../{self.alias}/', pdf='main.pdf',start=start,macros={},
                    sections={'paper-start':start,**self.sections,**{k:k for k in visuals if k.startswith('sec:')}},
                    visuals=visuals,guidePDF=self.guide,guidePages=[name for _,name in labels])

    def claims(self,nodes):
        return {}

    def extract(self, article):
        nodes = {}
        for key,row in self.index.items():
            if row['kind']=='proof':
                continue
            title = self.steps[key][2] if key in self.steps else re.sub(r'^[\d.]+ ', '', row['title'])
            num = (row['kind'].title()+' '+row['number']).strip()
            nodes[key] = dict(number=num,title=title,page=row['page'],coverage='absent',
                statusText='Manuscript',detail='',uses=USES[self.alias].get(key, []),context=row.get('prior',[])+row.get('route',[]),sources=[])
        for key,entry in re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>',article,re.S):
            text = ' '.join(unescape(re.sub('<[^>]+>','',entry)).split())
            nodes[key].update(bib=key,number="Source",title=text.split('.')[0],citation=text,
                              urls=re.findall(r'href="(https?://[^"]+)"',entry))
        for block in re.split(r'(?=<h2 id=")',article):
            h = re.match(r'<h2 id="(sec:[^"]+)"',block)
            if h:
                nodes[h[1]]['sources'] = list(dict.fromkeys(re.findall(r'href="#(bib-[^"]+)"',block)))
        return nodes
