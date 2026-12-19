"""Compare the rendered paper lists with one another and with the records.

Each field and series has a section on the Papers page and a page of its own.
Both must show the same papers. Only the list itself is read, so a page can
carry other prose and links. Run by check.py on every release.
"""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple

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
