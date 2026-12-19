"""One record per paper, and the ordered paper lists every page is built from.

The headings of ABSTRACTS.md give the home field, cross-listings.json the fields
where a paper is a guest, series.json the series and C1804 the Readers. The
manuscripts give the keywords and subject codes, as keywords.py describes. Pages
render these lists. check_lists.py compares the rendered lists with them.
"""
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys

NOTES = Path(__file__).resolve().parents[2]
sys.path.extend([str(NOTES.parent / 'papers/scripts'), str(NOTES / 'C1804')])
import keywords
import paper_routes
from sync_readers import READERS


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


@dataclass(frozen=True)
class Paper:
    alias: str
    title: str
    home: str
    guest_in: tuple
    series: dict = field(hash=False)  # series slug to numeral
    reader: bool
    keywords: tuple
    codes: tuple  # MSC 2020

    @property
    def path(self):
        return 'paper/' + self.alias


@dataclass(frozen=True)
class Group:
    """A field or a series."""
    title: str
    kind: str  # 'subject' or 'series'
    slug: str
    guide: str = ''

    @property
    def path(self):
        return f'{self.kind}/{self.slug}'


@dataclass(frozen=True)
class Entry:
    paper: Paper
    guest: bool = False
    numeral: str = ''


class Catalogue:
    def __init__(self, source):
        found = paper_routes.catalogue(source)
        also = paper_routes.cross_listings(found)
        listed = paper_routes.series(found)
        readers = {alias.replace('_', '-') for alias in READERS}
        words = keywords.metadata(found)
        self.papers = [
            Paper(alias, title, home, tuple(also.get(alias, ())),
                  {s['slug']: paper_routes.numeral(s['papers'].index(alias) + 1)
                   for s in listed if alias in s['papers']}, alias in readers, *words[alias][:2])
            for alias, (title, home, _) in found.items()]
        self.by_path = {paper.path: paper for paper in self.papers}
        self.by_title = {paper.title: paper for paper in self.papers}
        self.fields = [Group(title, 'subject', slug(title))
                       for title in dict.fromkeys(paper.home for paper in self.papers)]
        self.series = [Group(s['title'], 'series', s['slug'], s.get('guide', '')) for s in listed]
        self._order = {s['slug']: s['papers'] for s in listed}

    @classmethod
    def load(cls, root):
        return cls((root / 'ABSTRACTS.md').read_text(encoding='utf-8'))

    def entries(self, group):
        """The papers of a field or a series in display order, guests last."""
        if group.kind == 'series':
            return [Entry(self.by_path['paper/' + alias], numeral=self.by_path['paper/' + alias].series[group.slug])
                    for alias in self._order[group.slug]]
        return ([Entry(paper) for paper in self.papers if paper.home == group.title]
                + [Entry(paper, guest=True) for paper in self.papers if group.title in paper.guest_in])
