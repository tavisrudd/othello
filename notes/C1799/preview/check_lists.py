"""Compare the rendered paper lists with one another and with the records.

Each field and series has a section on the Papers page and a page of its own.
Both must show the same papers. Only the list itself is read, so a page can
carry other prose and links. The keywords are read from the manuscripts again
here, without keywords.py. Run by check.py on every release.
"""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import tomllib
from typing import NamedTuple
import unicodedata
from urllib.parse import parse_qs, urlsplit

VOID = {'area', 'base', 'br', 'col', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


class Row(NamedTuple):
    path: str
    title: str
    part: str
    home: tuple  # (title, path) of a guest's home field, otherwise empty
    reader: bool


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children = []

    def walk(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def all(self, tag, cls=''):
        return [n for n in self.walk() if n.tag == tag and (not cls or cls in (n.attrs.get('class') or '').split())]

    @property
    def text(self):
        return ''.join(c if isinstance(c, str) else c.text for c in self.children)


class Tree(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.root = self.here = Node('', ())
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.here)
        self.here.children.append(node)
        if tag not in VOID:
            self.here = node

    def handle_startendtag(self, tag, attrs):
        self.here.children.append(Node(tag, attrs, self.here))

    def handle_endtag(self, tag):
        node = self.here
        while node.parent and node.tag != tag:
            node = node.parent
        if node.parent:
            self.here = node.parent

    def handle_data(self, data):
        self.here.children.append(data)


def field_links(node):
    return tuple((a.text, a.attrs['href']) for a in node.all('a'))


def read_list(listing):
    """The rows of one list, in order."""
    rows = []
    sigils = [a.attrs['href'] for a in listing.all('a', 'reader-sigil')]
    for a in listing.all('a', 'row'):
        guest = a.parent
        while guest is not listing and 'guest' not in (guest.attrs.get('class') or '').split():
            guest = guest.parent
        home = () if guest is listing else tuple(link for p in guest.all('p') for link in field_links(p)) or ('?',)
        path = a.attrs['href']
        rows.append(Row(path, a.text, a.attrs.get('data-part', ''), home, path + 'read/' in sigils))
    if len(sigils) != sum(row.reader for row in rows):
        rows.append(Row('', 'stray Reader sigil', '', (), True))
    return rows


def expected(records, group):
    rows = []
    for entry in records.entries(group):
        paper = entry.paper
        home = ((paper.home, next(f.path for f in records.fields if f.title == paper.home) + '/'),) if entry.guest else ()
        rows.append(Row(paper.path + '/', paper.title, entry.numeral, home, paper.reader))
    return rows


def list_errors(site, records):
    """Yield every disagreement between the Papers page, the own pages and the records."""
    site = Path(site)
    sections = {}
    for row in Tree(site/'papers/index.html').root.all('div', 'group-row'):
        link, summary = row.all('a', 'group-page')[0], row.all('summary')[0]
        path = link.attrs['href'].rstrip('/')
        if path in sections:
            yield f'{path}: two sections on the Papers page'
        rows = read_list(row.all('div', 'listing')[0])
        sections[path] = rows
        title, count = summary.all('span')[0].text, summary.all('small')[0].text
        if count != str(len(rows)):
            yield f'{path}: the count says {count} but {len(rows)} papers are listed'
        if not link.attrs.get('aria-label', '').endswith(': ' + title):
            yield f'{path}: the page link is not named after {title}'
        if not (site/path/'index.html').is_file():
            yield f'{path}: no page'
            continue
        page = Tree(site/path/'index.html').root
        lists = page.all('div', 'listing')
        if len(lists) != 1 or page.all('h1')[0].text != title:
            yield f'{path}: expected one paper list under the heading {title}'
            continue
        own = read_list(lists[0])
        for seen, other in zip(rows, own):
            if seen != other:
                yield f'{path}: Papers page has {seen}, its own page has {other}'
                break
        else:
            if len(rows) != len(own):
                yield f'{path}: {len(rows)} papers on the Papers page, {len(own)} on its own page'

    groups = records.fields + records.series
    if list(sections) != [group.path for group in groups]:
        yield 'the Papers page sections differ from the records'
    for group in groups:
        if sections.get(group.path) != expected(records, group):
            yield f'{group.path}: the list differs from the records'

    # Every paper has one home, and its page names the same fields as the lists.
    fields = {path: rows for path, rows in sections.items() if path.startswith('subject/')}
    homes = Counter(row.path for rows in fields.values() for row in rows if not row.home)
    for page in {f'{p.parent.relative_to(site).as_posix()}/' for p in (site/'paper').glob('*/index.html')
                 if 'name="paper-moved"' not in p.read_text()} | set(homes):
        if homes[page] != 1:
            yield f'{page}: {homes[page]} home fields in the lists'
        if not (site/page/'index.html').is_file():
            yield f'{page}: no page'
            continue
        tree = Tree(site/page/'index.html').root
        named = [{href.rstrip('/') for node in tree.all('p', cls) for _, href in field_links(node)}
                 for cls in ('home-field', 'also-in')]
        listed = [{path for path, rows in fields.items() for row in rows if row.path == page and bool(row.home) == guest}
                  for guest in (False, True)]
        if named != listed:
            yield f'{page}: names the fields {named} but is listed under {listed}'
        reader = (site/page/'read/index.html').is_file()
        if any(row.reader != reader for rows in sections.values() for row in rows if row.path == page):
            yield f'{page}: Reader sigil without a Reader, or a Reader without a sigil'


def signature(text):
    """The letters and digits of a term, whatever its TeX, accents or dashes."""
    return ''.join(c for c in unicodedata.normalize('NFKD', text) if c.isalnum()).lower()


def stated(folder, pdf):
    """The keywords, as signatures, and the codes that a manuscript states."""
    named = folder/(pdf + '.tex')
    sources = [named] if named.is_file() else [p for p in folder.glob('*.tex') if '\\begin{document}' in p.read_text()]
    if len(sources) != 1:
        return None, None
    lines = [line for line in sources[0].read_text().splitlines() if not line.lstrip().startswith('%')]

    def paragraph(label):
        at = next((i for i, line in enumerate(lines) if '\\textbf{' + label in line), len(lines))
        found = []
        for line in lines[at:]:
            if not line.strip():
                break
            found.append(line)
        return ' '.join(found).partition('}')[2]

    printed, joined = paragraph('Keywords'), ' '.join(lines)
    if printed:
        words = printed.split(';')
    elif 'pdfkeywords' in joined:
        words = joined.split('pdfkeywords', 1)[1].split('{', 1)[1].split('}', 1)[0].split(',')
    else:
        deposit = folder/'.zenodo.json'
        words = json.loads(deposit.read_text()).get('keywords', []) if deposit.is_file() else []
    codes = re.findall(r'\d\d[A-Z-][\dx]{2}', paragraph('2020 Mathematics Subject Classification'))
    return {signature(word) for word in words} - {''}, codes


def finds(query, heading, listed):
    """Whether the search box shows a paper, by the rules in catalogue.py."""
    def folded(text):
        text = ''.join(c for c in unicodedata.normalize('NFKD', text) if not unicodedata.combining(c))
        return re.sub('[\u2010-\u2015]', '-', text).lower()

    def spaced(text):
        return ' ' + ' '.join(re.findall('[a-z0-9]+', folded(text)))

    def in_keyword(term):
        start = spaced(term)
        start = start.removesuffix('s') if len(start) > 4 else start
        return start != ' ' and any(start in spaced(word) for word in listed)

    return all(term in folded(heading) or in_keyword(term) for term in folded(query).split())


def keyword_errors(site, papers, root, aliases):
    """Yield every disagreement over keywords between the pages, the search data and the manuscripts.

    papers maps each alias to its title, home field and PDF link.
    """
    site, root = Path(site), Path(root)
    same = {signature(variant): signature(shown) for shown, variants in aliases.items() for variant in variants}
    repositories = {row['name']: root.parent/row['source']
                    for row in tomllib.loads((root/'repositories.toml').read_text())['repository']}
    scripts = [n for n in Tree(site/'papers/index.html').root.all('script') if n.attrs.get('id') == 'paper-keywords']
    data = json.loads(scripts[0].text) if len(scripts) == 1 else {}
    if list(data) != [f'paper/{alias}/' for alias in papers]:
        yield 'the search data does not cover every paper once'
    for alias, (title, home, link) in papers.items():
        page = f'paper/{alias}/'
        found = data.get(page, [])
        words = [word for word in found if not word.startswith('MSC ')]
        repo, pdf = re.search(r'github\.io/([^/]+)/(.+)\.pdf', link).groups()
        wanted, codes = stated(repositories[repo], pdf)
        if wanted is None:
            yield f'{page}: no single manuscript for {pdf}.pdf'
            continue
        if {signature(word) for word in words} != {same.get(word, word) for word in wanted}:
            yield f'{page}: the search keywords differ from the manuscript'
        if found[len(words):] != ['MSC ' + code for code in codes]:
            yield f'{page}: the search codes differ from the manuscript'
        links = [a for p in Tree(site/page/'index.html').root.all('p', 'keywords') for a in p.all('a')]
        if [a.text for a in links] != words:
            yield f'{page}: the page and the search data list different keywords'
        for a in links:
            url = urlsplit(a.attrs['href'])
            query = parse_qs(url.query).get('q', [''])[0]
            if url.path != 'papers/' or query != a.text:
                yield f'{page}: the keyword {a.text} links to {a.attrs["href"]}'
            elif not finds(query, f'{home} {title}', found):
                yield f'{page}: searching for {query} does not find this paper'


def guide_errors(site, records):
    """Yield every field label on the Visual Guides page that differs from the Papers page fields."""
    page = Tree(Path(site)/'visual-guides/index.html').root
    homes = {paper.path + '/': paper.home for group in records.fields
             for paper in (entry.paper for entry in records.entries(group))}
    paths = {group.title: group.path + '/' for group in records.fields}
    order = list(paths)
    nodes = list(page.walk())
    grids = [n for n in nodes if n.tag == 'div' and 'guide-grid' in (n.attrs.get('class') or '').split()]
    topics = page.all('div', 'guide-topic')
    shown = {}
    for topic in topics:
        title = topic.all('h3')[0].text
        if title not in paths:
            yield f'Visual Guides: unknown field {title}'
            continue
        if paths[title] not in [href for _, href in field_links(topic)]:
            yield f'Visual Guides: {title} does not link to its field page'
        grid = next(g for g in grids if nodes.index(g) > nodes.index(topic))
        cards = grid.all('article')
        shown[title] = len(cards)
        for card in cards:
            for link in card.all('a', 'related-paper'):
                if homes.get(link.attrs['href']) != title:
                    yield f'Visual Guides: {link.attrs["href"]} is under {title}, its home is {homes.get(link.attrs["href"])}'
    if [title for title in order if title in shown] != list(shown) or len(shown) != len(topics):
        yield 'Visual Guides: fields repeat or are not in the order of the Papers page'
    jumps = [(a.text, a.all('small')[0].text) for nav in page.all('nav', 'guide-jumps') for a in nav.all('a')]
    if jumps != [(f'{title} {count}', str(count)) for title, count in shown.items()]:
        yield 'Visual Guides: the field menu differs from the sections below it'
    for label in page.all('div', 'guide-field'):
        if label.text not in paths and label.text not in ('Series', 'Across the portfolio'):
            yield f'Visual Guides: unknown field label {label.text}'
