"""Private Reader setup for the checked batch_one manuscript layouts."""
from html import unescape
import json
import re

from . import manuscripts as ms
from reader_notation import glossary


# Each step selects a printed illustration. The guide's cover is page one.
PAPERS = {
    ms.RADIAL: ('radial-moment-inversion',
        'Radial Moments of Planar Random Walks', 'radial.pdf', {
            'thm:main': (7,'Identification','Six moments identify three steps'),
            'sec:1': (1,'Power','A walk observed only through its squared radius'),
            'sec:3.1': (2,'Critical fit','Four moments stay fixed'),
            'thm:fold': (3,'Fold','Two three-step walks agree through five moments'),
            'sec:4.1': (4,'Signs','How often can the difference of two counts change sign?'),
            'sec:4.2': (5,'Noise','Testing two possible anisotropies'),
            'lem:rolle': (6,'Roots','Directional derivatives preserve real roots'),
            'sec:4.3': (8,'Stability','What a gap between sorted powers costs'),
            'thm:list': (9,'Candidates','One possible fit per trial anisotropy'),
            'thm:settings': (10,'Readings','Why adapting the settings saves no readings'),
            'thm:risk': (11,'Sampling','What the inverse exponent means for estimation'),
        }, {'sec:2':'sec:1','sec:fold':'thm:fold','sec:upper':'sec:4.1',
            'sec:long':'thm:list','sec:inverse':'thm:list',
            'sec:settings':'thm:settings','sec:adaptive':'thm:settings','sec:9':'thm:risk'}),
    ms.REPAIR: ('repair-prices',
        'Repair Prices and Subspace Containment', 'repair_guide.pdf', {
            'thm:order': (3,'Implications','Which observations determine the others?'),
            'ex:axes': (1,'Supports','Four axes with the same minimal repairs'),
            'prop:coefficient-port': (2,'Coefficients','How two repair maps expose a dependence'),
            'thm:ambiguity': (4,'Prices','Nine placements with identical prices'),
            'thm:depth': (5,'Tests','How a known coordinate reduces the search'),
            'prop:joint': (6,'Placement','Eight placements survive both tables'),
        }, {'sec:question':'thm:order','sec:reconstruction':'prop:coefficient-port','sec:contexts':'ex:axes',
            'sec:ambiguity':'thm:ambiguity','sec:experiments':'thm:ambiguity','sec:improvement':'thm:ambiguity',
            'sec:omission':'thm:ambiguity','sec:depth':'thm:depth','sec:lifts':'prop:joint',
            'sec:separations':'thm:order','sec:joint':'prop:joint'}),
    ms.RECON: ('ordered-reconstruction',
        'Ordered Families in Total Variation', 'ordered.pdf', {
            'thm:path': (1,'Paths','A path of settings bounds the error'),
            'sec:1.1': (2,'Area','What adding the fair row costs'),
            'sec:1.2': (3,'Center','Buy the longest surviving strips'),
            'thm:binomial': (4,'Counts','Three blocks certify the radius'),
            'eq:entry': (5,'Entry','Reflection equalizes the middle masses'),
            'thm:precision': (6,'Precision','Rounding can delay a switch'),
            'cor:full-overlap': (7,'Signs','Fair signs can benefit from dependence'),
        }, {'sec:path':'thm:path','sec:binomial':'thm:binomial',
            'sec:search':'thm:binomial','sec:precision':'thm:precision',
            'sec:windows':'cor:full-overlap'}),
    ms.PROFILES: ('channel-information-profiles',
        'Information Profiles of Finite Channels', 'guide.pdf', {
            'sec:1': (1,'Parity','Shared parity hidden from each digit'),
            'thm:profiles': (2,'Order','A threshold decomposes the triangle'),
            'sec:share': (3,'Sharing','Encoding an upper set'),
            'cor:cut': (4,'Cuts','The effect of splitting a block'),
            'thm:local': (5,'Equality','Simulating a tied pair'),
            'thm:ties': (6,'Ties','One interior tie yields every interior tie'),
            'thm:binary': (7,'Privacy','How long must a private word be?'),
        }, {'sec:order':'sec:share','sec:ends':'sec:share','sec:ties':'thm:local',
            'sec:finite':'thm:binary','sec:rank-two':'thm:binary','app:signed':'thm:binary'}),
    ms.LOSS: ('surviving-block-loss',
        'Surviving One Subspace Loss', 'width.pdf', {
            'thm:algorithm': (1,'Cost','How the surviving rank changes the price'),
            'lem:path': (2,'Path','A spanning family after every deletion'),
            'eq:path': (3,'Cuts','The constraint at a single step'),
            'lem:completion': (4,'Prefixes','Which completions remain possible?'),
            'lem:support': (5,'Extension','When a coordinate map cannot extend'),
            'thm:width': (6,'Support','A threshold for deletion'),
            'eq:paired': (7,'Incidences','Charging a shared point once'),
            'sec:4.1': (8,'Selection','Generating the next cut'),
            'prop:transport': (10,'Transport','Matching local maps for singleton blocks'),
            'thm:sharp': (13,'Sharpness','Doubling each projective direction'),
        }, {'sec:question':'thm:algorithm','sec:paths':'lem:path','sec:width':'lem:support',
            'sec:selection':'sec:4.1','sec:extremal':'thm:sharp'}),
    ms.COST: ('attention-subset-cost',
        'Softmax Attention', 'support.pdf', {
            'thm:seven-tokens': (1,'Endings','Which pair can the cache lose?'),
            'thm:finished': (2,'Offline','Matching derivatives of a ratio'),
            'sec:3.1': (3,'Denominator','What a final token can reveal'),
            'sec:3.2': (4,'Grids','Separating two grids at low degree'),
            'sec:3.4': (5,'Randomness','One random tape across the endings'),
            'thm:stream': (6,'Stream','The extra family of moments'),
        }, {'sec:game':'thm:seven-tokens','sec:finished':'thm:finished',
            'sec:stream':'thm:stream','sec:cost':'thm:stream'}),
    ms.ACCESS: ('projective-block-recovery',
        'Projective Line Records', 'access.pdf', {
            'eq:record': (1,'Records','Reading a quotient on a line'),
            'sec:3.2': (2,'Prediction','A false prediction from a punctured plane'),
            'prop:star': (3,'Distance','How many differences survive projection?'),
            'prop:integration': (5,'Frame','Putting diagonal differences in a common frame'),
            'lem:votes': (7,'Votes','How much can two candidates share?'),
            'prop:lift': (8,'Digits','Charging a fault across successive corrections'),
            'lem:sample': (9,'Sample','A random change of basis'),
            'lem:threshold': (10,'Scores','One sample across the precision digits'),
            'lem:overlap': (11,'Stars','A heavy pencil at the intersection'),
            'thm:access': (12,'Batches','Choosing the stars for the second batch'),
            'prop:verification': (13,'Promise','The cost of checking the promise'),
        }, {'sec:question':'thm:access','sec:records':'eq:record','sec:planes':'prop:star',
            'sec:integration':'prop:integration','sec:lift':'prop:lift','sec:batches':'thm:access',
            'sec:limits':'prop:verification'}),
    ms.TRACE: ('balanced-trace-decoding',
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
    ms.LISTS: ('ordered-allocation-tests',
        'Two-Resource Allocation', 'walk.pdf', {
            'thm:precision': (3,'Precision','When adaptive and fixed costs separate'),
            'sec:walk': (1,'Walk','Locating the boundary on a diagonal'),
            'thm:lists': (2,'Turn','Changing the high option at a turn'),
        }, {'sec:1':'thm:precision','sec:fixed':'thm:precision','sec:3':'thm:precision',
            'sec:4':'thm:precision','sec:6':'thm:lists'}),
    ms.BALANCE: ('structural-balance-almost-every-start',
        'Structural Balance', 'guide.pdf', {
            'thm:main': (4,'Theorem','Starts that miss balance have volume zero'),
            'sec:model': (1,'Three people','The two strongest appraisals fix the ending'),
            'thm:landscape': (2,'Rest points','What gives way at an unbalanced rest point?'),
            'thm:convex': (3,'Convexity','Compare a chord with its two tangents'),
            'sec:convex': (5,'Entropy','Two camps have the greatest entropy'),
            'prop:four': (4,'Four people','Two independent triads in a race'),
        }, {'sec:landscape':'thm:landscape','sec:almost':'thm:main','sec:consequences':'prop:four',
            'sec:6':'thm:main'}),
    ms.GRID: ('edit-robust-summaries',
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


# Steps whose figure can be worked in the page. See interactive.py.
INTERACTIVE = {ms.BALANCE: {'thm:main':'spread','sec:model':'three','thm:landscape':'rest',
                            'thm:convex':'convex','sec:convex':'entropy','prop:four':'race'}}
# The argument beside an interactive figure, then what to try in it.
LESSONS = {ms.BALANCE: {
    'thm:main': ('Each direction settles at a single rest point. Every unbalanced rest point has an unstable direction, so the starts that end there have volume zero. They form the boundaries between the endings.',
        'Sixty copies of one start are each changed by the same small amount. Choose “On a boundary” and watch them part. Reduce ε to magnify the map.'),
    'sec:model': ('Each tie changes at the product of the other two. The squares keep constant differences, so the two strongest ties keep their signs. The weakest crosses zero if it has to and takes the sign of their product.',
        'Read the three coordinates of the solid as ties. Drag the red point to choose a start. Its two strongest coordinates name the corner it will reach.'),
    'thm:landscape': ('A connected rest point has two eigenvalues, α > 0 > β. A small change splits into A inside the α-space, B inside the β-space and a mixed part. The mixed part cancels, and what is left is (α − β)(|A|² − |B|²).',
        'Move one slider at a time. Then choose “Two camps”. The α-space is now a line, there is no room for A, and the first slider switches off.'),
    'thm:convex': ('Replace the square by another function φ. The slope of the chord from β to α is the growth rate λ. A change inside an eigenspace grows when the slope of φ there is larger than λ. For a strictly convex φ this always happens at α and never at β.',
        'Choose the cube and the largest number of positive eigenvalues. The state with every triad unbalanced becomes stable, and some random starts run to it.'),
    'sec:convex': ('Take Gaussian variables of variance one and fix the sum of their squared correlations. The entropy is a strictly convex case of Theorem 4. Raising it leads from almost every start to correlations of equal size with balanced signs.',
        'Raise the entropy, then lower it. Start at the unstable rest point and nudge it to watch the six variables sort themselves.'),
    'prop:four': ('Pair each tie with the opposite one. The three sums p and the three differences q each follow the rule for three people. If p diverges first the group ends as one camp or two against two. If q does, one person stands against three.',
        'Move the head start from p to q and watch the outcome change. At a dead heat, one person is left isolated.')}}
# Short names where the first words of a citation are only initials.
CREDITS = {ms.BALANCE: {
    'Alt': 'Altafini · consensus with antagonistic ties', 'AKR': 'Antal, Krapivsky and Redner · jammed states',
    'CFPB': 'Cisneros-Velarde, Friedkin, Proskurnikov and Bullo · the conjecture', 'DS': 'Dykema and Strawn · tight frames',
    'DV': 'Dynnikov and Veselov · cubic flows without the diagonal constraint', 'FU': 'Fairlie and Ueno · the split for four',
    'GKT': 'Gao, Kirillova and Tong · determinants of correlation matrices', 'Gro': 'Groisman · basins with tentacles',
    'Har': 'Harary · balance and two factions', 'Hei': 'Heider · balanced triads',
    'KGG': 'Kułakowski, Gawroński and Gronek · the symmetric model', 'K25': 'Kułakowski · capped dynamics',
    'Lee': 'Lee and coauthors · avoiding saddles', 'MTG': 'Markdahl, Thunberg and Gonçalves · almost global convergence',
    'MKKS': 'Marvel and coauthors · the model with self-appraisals', 'MSK': 'Marvel, Strogatz and Kleinberg · energy landscape',
    'MB': 'McRae and Boumal · synchronization landscapes', 'Mei': 'Mei and coauthors · discrete-time models',
    'TVD': 'Traag, Van Dooren and De Leenheer · another influence rule', 'V26': 'Vaccario and coauthors · review',
    'ZS': 'Zhang and Strogatz · octopus-like basins'}}
# Direct dependencies checked against the written arguments.
USES = {
    ms.RADIAL: {'thm:main':['thm:fold','lem:rolle'],
                'thm:settings':['thm:main','thm:fold','lem:smooth-transfer','lem:adaptive-interpolation'],
                'thm:risk':['thm:settings','thm:fold']},
    ms.REPAIR: {'thm:order':['prop:small-fields','prop:specified','prop:visible-circuits','prop:joint'],
                'prop:visible-circuits':['lem:expose'], 'prop:coefficient-port':['lem:expose'],
                'thm:context':['prop:visible-circuits'],'thm:ambiguity':['lem:common-direction','lem:short-repair'],
                'cor:gcd':['thm:ambiguity'],'prop:reference':['lem:common-direction'],
                'prop:joint':['thm:summaries']},
    ms.RECON: {'thm:binomial': ['thm:path'],
               'thm:precision': ['thm:binomial','lem:monge','lem:peak-integral'],
               'thm:critical': ['thm:path'], 'thm:wide': ['thm:path'],
               'cor:full-overlap': ['thm:wide']},
    ms.PROFILES: {'thm:profiles': ['lem:pair'], 'cor:cut': ['thm:profiles'],
                  'thm:ends': ['lem:pair'], 'thm:local': ['lem:prior'],
                  'cor:two': ['thm:ends','thm:ties'],
                  'cor:binary-input': ['thm:ties','lem:prior'],
                  'thm:binary': ['lem:layers'], 'prop:two-uses': ['thm:binary'],
                  'lem:mix': ['lem:layers'], 'thm:deletion': ['lem:mix','lem:grid'],
                  'thm:rank-two': ['lem:mix']},
    ms.LOSS: {'thm:width': ['lem:support','lem:partial'], 'eq:paired': ['lem:support'],
              'thm:algorithm': ['thm:width','lem:completion'], 'prop:transport': ['lem:partial'],
              'thm:sharp': ['thm:width','prop:transport'], 'prop:paired-threshold': ['prop:transport']},
    ms.COST: {'thm:stream': ['thm:finished']},
    ms.ACCESS: {'lem:plane-distance': ['lem:plane'], 'lem:extract': ['lem:votes'],
                'prop:star': ['lem:votes','lem:extract'], 'prop:integration': ['lem:plane'],
                'prop:lift': ['prop:integration','prop:star'], 'lem:threshold': ['lem:votes']},
    ms.TRACE: {'thm:robust': ['lem:seven'], 'thm:checks': ['thm:clean']},
    ms.LISTS: {'thm:precision': ['lem:axes', 'lem:row'], 'lem:axes': ['lem:run'],
               'thm:lists': ['lem:row'], 'prop:queries': ['prop:columns']},
    ms.BALANCE: {'thm:landscape': ['lem:onto'], 'thm:main': ['thm:landscape'],
                 'thm:convex': ['thm:landscape', 'lem:onto'], 'cor:even': ['thm:convex'],
                 'cor:equal': ['thm:main'], 'prop:basins': ['cor:equal'],
                 'prop:four': ['thm:main']},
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
        # The desk follows headings and explicit contexts as the reader scrolls.
        # Mark the illustrated subsections and equation as contexts of their own.
        if self.alias in (ms.RECON, ms.PROFILES, ms.RADIAL):
            for key in self.steps:
                if self.index[key]['kind'] in ('subsection', 'equation'):
                    body = body.replace(f'id="{key}"', f'id="{key}" data-for="{key}"')
        for key, numbers in ms.ROUTES[self.alias].items():
            row = self.index[key]
            prefix = f'<h3><a href="#{key}">{row["title"]}</a>'
            matches = re.findall(re.escape(prefix) + r'(?: \([^<>]*\))?</h3>', body)
            if len(matches) != 1:
                raise ValueError(f'Missing or duplicated proof destination {key}')
            heading = matches[0]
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
            if key in LESSONS.get(self.alias, {}):
                visuals[key]['intro'],visuals[key]['lesson'] = LESSONS[self.alias][key]
            if plate := INTERACTIVE.get(self.alias, {}).get(key):
                visuals[key]['interactive'] = f'paper/{self.slug}/interactive/{plate}/'
        start = next(iter(self.steps))
        return dict(directory=f'../{self.alias}/', pdf=ms.STEMS.get(self.alias,'main')+'.pdf',start=start,macros={},
                    sections={'paper-start':start,**self.sections,**{k:k for k in visuals if k.startswith('sec:')}},
                    notationScopes={
                        ms.REPAIR: ['sec:common-direction','sec:reference','sec:specified','subsec:depth-chart',
                                    'subsec:depth-bounded','subsec:depth-rank','subsec:separate-columns',
                                    'sec:field-separation'],
                        ms.LOSS: ['sec:4.1','sec:5.2'],
                        ms.BALANCE: ['sec:5.1','sec:5.2','sec:four','sec:jammed'],
                        ms.COST: ['sec:1.1','sec:3.2','sec:3.3','sec:3.4','sec:3.5','sec:4.1'],
                        ms.PROFILES: ['sec:4.2','subsec:coloring'],
                    }.get(self.alias, []),
                    products={ms.TRACE: ['hk'], ms.LISTS: ['kq','nq','Lr']}.get(self.alias, []),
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
        if self.alias == ms.REPAIR:
            # The two explicit proof blocks give only the concluding steps.
            nodes['thm:order']['context'] = ['sec:reconstruction','sec:omission','sec:separations','sec:joint']
            nodes['thm:ambiguity']['context'] = ['sec:experiments','sec:improvement']
        for key,entry in re.findall(r'<li id="(bib-[^"]+)">(.*?)</li>',article,re.S):
            text = ' '.join(unescape(re.sub('<[^>]+>','',entry)).split())
            credits = CREDITS.get(self.alias)
            nodes[key].update(bib=key,number="Source",title=credits[key[4:]] if credits else text.split('.')[0],citation=text,
                              urls=re.findall(r'href="(https?://[^"]+)"',entry))
        for block in re.split(r'(?=<h2 id=")',article):
            h = re.match(r'<h2 id="((?:sec|app):[^"]+)"',block)
            if h:
                nodes[h[1]]['sources'] = list(dict.fromkeys(re.findall(r'href="#(bib-[^"]+)"',block)))
        return nodes
