"""Inspect generated readers in place. Optionally run the existing Chromium QA fixtures."""
import argparse
from collections import Counter
from functools import partial
from html import unescape
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading
from urllib.parse import unquote, urljoin, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'papers/scripts'))
import paper_routes

HERE = Path(__file__).resolve().parent
BASE = '/math-papers-summary/'

# Keep these expectations independent of the manuscript converter. The same
# theorem label can denote different arguments in different papers.
SECTION_PROOFS = {
    'icosahedral-cubic-pencil': {'thm:A': ['sec:pfaffian-proof'], 'thm:pfaffian': ['sec:pfaffian-proof']},
    'clebsch-factorization': {
        'thm:factorization-recovery': ['sec:matching-products', 'sec:rank-three', 'app:modular-detectors', 'sec:balanced']},
    'clebsch-passages': {
        'thm:arithmetic-main': ['sec:arithmetic-main-proof'],
        'thm:marked-sheet-comparison': ['sec:marked-normalization', 'sec:exchanger-negation', 'sec:transport-degree-six'],
        'thm:harmonic-main': ['sec:harmonic-proof']},
    'q13-passant-code': {
        'thm:main': ['sec:distance', 'sec:minimum-geometry', 'sec:minimum-families',
                     'sec:pair-reconstruction', 'sec:hidden-field', 'sec:ambient-plane'],
        'prop:hidden-field': ['sec:hidden-field']},
    'edit-robust-summaries': {'thm:scores': ['sec:order']},
    'ordered-reconstruction': {
        'thm:path': ['sec:path'], 'thm:binomial': ['sec:binomial'],
        'thm:precision': ['sec:precision']},
    'balanced-trace-decoding': {
        'thm:robust': ['sec:protection'], 'thm:checks': ['sec:checks']},
    'attention-subset-cost': {
        'thm:finished': ['sec:finished'], 'thm:stream': ['sec:stream']},
    'projective-block-recovery': {
        'thm:access': ['sec:batches', 'sec:limits']},
    'ordered-allocation-tests': {
        'thm:precision': ['sec:fixed', 'sec:3', 'sec:4', 'sec:walk'], 'thm:lists': ['sec:6']},
    'radial-moment-inversion': {
        'thm:main': ['sec:upper'], 'thm:fold': ['sec:fold'], 'thm:uniform': ['sec:long'],
        'thm:list': ['sec:inverse'], 'thm:settings': ['sec:settings', 'sec:adaptive']},
    'repair-prices': {'thm:depth': ['sec:depth']},
}
HEX = re.compile(r'(?<![&\w])#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![\w-])')
REAL_TIME = {'balanceQA.html', 'typeQA.html'}
WIDTH_PAPER = 'surviving-block-loss'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.files = []
        self.refs = []
        self.statements = {}
        self.proofs = {}
        self.parts = {}
        self.div_owners = []
        self.passages = {}
        self.sections = set()
        self.equations = set()
        self.data = {}
        self.script = None
        self.base = None
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        key = a.get('id')
        if key:
            self.ids[key] += 1
        if tag == 'script':
            self.script = key
        if tag == 'base':
            self.base = a['href']
        if tag == 'script' and 'src' in a:
            self.files.append(a['src'])
        if tag == 'link' and a.get('rel') == 'stylesheet':
            self.files.append(a['href'])
        if 'data-ref' in a:
            self.refs.append(a['href'])
        classes = a.get('class','').split()
        if tag in ('h2', 'h4') and key:
            self.sections.add(key)
        if 'equation' in classes:
            self.equations.add(key)
        if tag == 'div':
            parent = self.div_owners[-1] if self.div_owners else None
            self.div_owners.append(key if 'statement' in classes else parent)
        if tag == 'a' and 'data-passage' in a and self.div_owners:
            self.passages.setdefault(self.div_owners[-1], []).append(a.get('href', ''))
        if 'statement' in classes:
            self.statements[key] = a
        if 'written' in classes:
            self.proofs[key] = a.get('data-for')
            self.parts[key] = a.get('data-part')

    def handle_endtag(self, tag):
        if tag == 'div' and self.div_owners:
            self.div_owners.pop()
        if tag == 'script':
            self.script = None

    def handle_data(self, text):
        if self.script in ('sources', 'notation'):
            self.data[self.script] = json.loads(text)


def check(site, path):
    route = BASE + path.parent.relative_to(site).as_posix() + '/'
    book = Page(path)
    explorer = Page(path.parents[1]/'proof/index.html')
    errors = []

    def require(ok, message):
        if not ok:
            errors.append(message)

    for kind, page in [('read',book), ('proof',explorer)]:
        require(page.base == '../../../', f'{kind} base {page.base}')
        for key, count in page.ids.items():
            require(count == 1, f'{kind} duplicate id {key}')
        files = set()
        for link in page.files:
            url = urlsplit(urljoin(BASE,link))
            file = site / unquote(url.path.removeprefix(BASE))
            require(not url.netloc and url.path.startswith(BASE) and file.resolve().is_relative_to(site)
                    and file.is_file() and file.stat().st_size, f'{kind} missing asset {link}')
            files.add(file.name)
        required = {'reader.js','reader.css'}
        if kind == 'read':
            required.update(('desk.js','desk.css'))
        require(required <= files, f'{kind} missing imports {required-files}')

    data = book.data['sources']
    require(data == explorer.data['sources'], 'different reader and explorer data')
    nodes, claims = data['nodes'], data['claims']
    profile = data['profile'] or {}
    require(bool(book.statements and (book.proofs or path.parents[1].name in SECTION_PROOFS) and book.refs), 'empty manuscript')
    for ref in book.refs:
        url = urlsplit(urljoin(BASE,ref))
        require(not url.netloc and url.path == route and unquote(url.fragment) in book.ids, f'broken ref {ref}')
    slug = path.parents[1].name
    routes = SECTION_PROOFS.get(slug, {})
    for key, anchors in routes.items():
        require(key in book.statements, f'missing section-proved statement {key}')
        actual = [urljoin(BASE, href) for href in book.passages.get(key, [])]
        require(actual == [route+'#'+anchor for anchor in anchors], f'{key} proof destinations {actual}')
        require(all(anchor in book.sections and anchor in nodes for anchor in anchors),
                f'{key} missing proof section')
        require(key not in book.proofs.values() and 'data-proof' not in book.statements.get(key, {}),
                f'{key} conflicting inline proof')
    if slug == WIDTH_PAPER:
        parts = [(anchor, book.parts[anchor]) for anchor, owner in book.proofs.items()
                 if owner == 'thm:width']
        require(parts == [('proof-thm:width', '1'), ('proof-eq:paired', '2')],
                f'thm:width proof parts {parts}')
        require('eq:paired' in book.equations and 'eq:paired' in nodes, 'missing second bound')
        require('data-proof' not in book.statements.get('thm:width', {}), 'redirected width proof')
    for key, attrs in book.statements.items():
        require(key in nodes and attrs.get('data-for') == key, f'unindexed statement {key}')
        if key in routes:
            continue
        if slug == 'repair-prices' and key == 'ex:axes':
            require(nodes.get(key, {}).get('number') == 'Example 1.2'
                    and 'data-proof' not in attrs and key not in book.proofs.values(),
                    'ex:axes must be the four-axis example')
            continue
        target = attrs.get('data-proof',key)
        # The two opening summaries are proved through later results.
        summary = (path.parents[1].name,key) in {
            ('ame-lu','thm:quantitative-rounding'),
            ('compositional-recovery','thm:main'),
            # Stated without a proof of their own: a summary, a quoted result, or an immediate consequence.
            *[('icosahedral-cubic-pencil',k) for k in ('thm:C','prop:singular','cor:unirational',
                                                       'prop:hauptmodul','cor:cm-dense')]}
        if 'data-proof' in attrs or not (summary or key.startswith(('def:','rem:'))):
            require(book.proofs.get('proof-'+target)==target, f'{key} missing proof {target}')
    for anchor,key in book.proofs.items():
        second = slug == WIDTH_PAPER and key == 'thm:width' and anchor == 'proof-eq:paired'
        require(key in book.statements and (second or anchor.startswith('proof-'+key)), f'orphan proof {anchor}')
    for key,node in nodes.items():
        if node.get('page'):
            require(key in book.ids, f'missing passage {key}')
        if node.get('bib'):
            require(node['bib'] in book.ids, f'missing bibliography for {key}')
        for field in ('uses','context','sources'):
            for target in node[field]:
                require(target in nodes, f'{key} {field} {target}')
    for key,claim in claims.items():
        require(key in book.statements and nodes.get(key,{}).get('coverage') == claim['coverage'],
                f'claim mismatch {key}')
        require(bool(claim['declarations']), f'empty claim {key}')
        for decl in claim['declarations']:
            require(all(decl.get(field) for field in ('name','signature','proof','url')), f'empty declaration {key}')
    for section,target in profile.get('sections',{}).items():
        require(section in book.ids and target in nodes, f'section {section} → {target}')
    for key in [profile.get('start','thm:graph'),*profile.get('visuals',{})]:
        require(key in nodes and key in book.ids, f'guide anchor {key}')
    notation = book.data['notation']
    require(bool(notation),'empty notation')
    for record in notation:
        for field in ('scope','source'):
            require(record[field] in book.ids, f'notation {field} {record[field]}')
    if errors:
        raise ValueError(f'{len(errors)} errors: {errors[:5]}')
    print(f"{path.parents[1].name}: {len(nodes)} nodes, {len(claims)} claims, {len(notation)} symbols")


class LocalHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        self.server.report = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.server.reported.set()
        self.send_response(204)
        self.end_headers()

    def end_headers(self):
        self.send_header('Content-Security-Policy',
            "default-src 'self' 'unsafe-inline' data:; connect-src 'self'; object-src 'none'")
        super().end_headers()


SIZED = re.compile(r'font(?:-size)?\s*[:=]\s*["\']?[^;}"\']*?(?<![\w.-])\.?\d[\d.]*(?:px|rem|em|pt|cqi|vw)'
                   r'|["\']?font-size["\']?\s*[:=]\s*["\']?\d+(?![\d.]*%)')


def figure_style():
    """Figure files name a size from figure_type.css and a colour from palette.css."""
    demo = HERE.parent/'C1852/demo'
    guides = [HERE/f'{name}.{kind}' for name in ('ame','barrier_network','chordal','m1','pencil','plates','q13','recovery','rigidity','skewness')
              for kind in ('css','js')] + [HERE/'barrier.js', HERE/'barrier_saddles.js', *sorted(demo.glob('*.html')), demo/'atlas.css', demo/'flow.js']
    found = []
    for path in guides:
        for n, line in enumerate(path.read_text().splitlines() if path.is_file() else [], 1):
            # The prose beside a figure and fluid sizes between two named sizes are exempt.
            for rule in re.split(r'(?<=})', line):
                if HEX.search(rule):
                    found.append(f'{path.name}:{n} colour')
                # atlas.css also sets the headings of the stand-alone pages.
                if path.name != 'atlas.css' and '#text' not in rule and '#paperText' not in rule and 'clamp(var(--' not in rule and SIZED.search(rule):
                    found.append(f'{path.name}:{n}')
    if found:
        raise ValueError(f'Use a size from figure_type.css and a colour from palette.css: {found[:8]}')
    print('figure styles name their sizes and colours')


def real_time(url, server):
    """Animated figures need real frames. An accelerated clock starves them."""
    server.reported = threading.Event()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        process = subprocess.Popen(['chromium','--headless=new','--disable-gpu','--disable-background-networking',
            '--no-first-run','--no-proxy-server','--remote-debugging-port=0',
            '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1','--window-size=1400,1100',
            '--user-data-dir='+profile,url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            if not server.reported.wait(240):
                return ['no report within four minutes']
            return server.report['errors']
        finally:
            process.terminate()
            process.wait(timeout=20)


def browser(site, tests=None):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / BASE.strip('/')).symlink_to(site, target_is_directory=True)
        for entry in paper_routes.pages(site/'paper', '*/read/index.html'):
            profile = Page(entry).data['sources']['profile'] or {}
            alias = profile.get('directory','conference-noise-metastability').strip('./')
            if not re.fullmatch(r'[\w-]+',alias):
                raise ValueError(f'Invalid guide directory {alias}')
            guide = Path(alias) / 'visual_proof/pages'
            for parent in (site.parent, Path.home()/'src/math-papers'):
                if (parent/guide).is_dir():
                    (root/guide).parent.mkdir(parents=True)
                    (root/guide).symlink_to(parent/guide, target_is_directory=True)
                    break
            else:
                raise ValueError(f'Missing local {guide} beside SITE or under ~/src/math-papers')
        if tests is None:
            tests = sorted(HERE.glob('*QA.html')) + [HERE/'batch_one/browserQA.html']
        for test in tests:
            (root/test.name).symlink_to(test)
        handler = partial(LocalHandler, directory=directory)
        with ThreadingHTTPServer(('127.0.0.1',0),handler) as server:
            thread = threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            try:
                for test in tests:
                    url = f'http://127.0.0.1:{server.server_port}/{test.name}'
                    if test.name in REAL_TIME:
                        errors = real_time(url, server)
                        if errors != []:
                            raise ValueError(f'{test.name}: {str(errors)[:350]}')
                        print(f'{test.name} passed',flush=True)
                        continue
                    with tempfile.TemporaryDirectory() as profile:
                        result = subprocess.run(['chromium','--headless','--disable-gpu',
                            '--disable-background-networking','--no-first-run','--no-proxy-server',
                            '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1',
                            '--user-data-dir='+profile,'--virtual-time-budget=30000','--dump-dom',url],
                            capture_output=True,text=True,timeout=90)
                    body = re.search(r'<body>(.*?)</body>',result.stdout,re.S)
                    if result.returncode or not body:
                        raise ValueError(f'{test.name} failed: {result.stderr[-350:]}')
                    output = unescape(body[1]).strip()
                    try:
                        report = json.loads(output)
                    except ValueError:
                        raise ValueError(f'{test.name} incomplete: {output[:200]}') from None
                    if test.name in ('readerQA.html','deskQA.html'):
                        errors = report[1]
                    elif isinstance(report,dict):
                        errors = report['errors']
                    else:
                        errors = report
                    if errors != []:
                        raise ValueError(f'{test.name}: {str(errors)[:350]}')
                    print(f'{test.name} passed',flush=True)
            finally:
                server.shutdown()
                thread.join()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site',type=Path)
    parser.add_argument('--browser',action='store_true')
    args = parser.parse_args()
    figure_style()
    site = args.site.resolve()
    readers = paper_routes.pages(site/'paper', '*/read/index.html')
    if not readers:
        parser.error('No generated readers found')
    missing = [p for p in paper_routes.pages(site/'paper', '*/proof/index.html') if not (p.parents[1]/'read/index.html').is_file()]
    if missing:
        parser.error(f'Missing reader for {missing[0]}')
    for reader in readers:
        try:
            check(site,reader)
        except (ValueError,KeyError,OSError) as exc:
            parser.error(f'{reader}: {exc}')
    if args.browser:
        try:
            browser(site)
        except (ValueError,KeyError,OSError,subprocess.TimeoutExpired) as exc:
            parser.error(str(exc))
    print(f'{len(readers)} readers passed')


if __name__ == '__main__':
    main()
