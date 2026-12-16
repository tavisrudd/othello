"""Resolve visual guides by manuscript URL, including secondary guides."""
from collections import defaultdict
from html import escape
from pathlib import Path
import re

from discover import relative_urls


# The six papers identified on pp. 10–11 of the series guide.
CLEBSCH = {
    'clebsch-rigidity/clebsch_rigidity.pdf',
    'clebsch-factorization/clebsch_factorization.pdf',
    'clebsch-passages/clebsch_passages.pdf',
    'q13-passant-code/passant_code_q13.pdf',
    'chordal-conference-reconstruction/chordal_conference_reconstruction.pdf',
    'icosahedral-cubic-pencil/icosahedral_cubic_pencil.pdf',
}


class Library:
    def __init__(self, root, out):
        self.root, self.out = root, out
        self.by_paper = defaultdict(list)
        self.series = {}
        self.sections = {}
        for line in (root/'GUIDES.md').read_text().splitlines():
            if line.startswith('## '):
                section = line[3:]
                self.sections[section] = []
            if not line.startswith('- ['):
                continue
            links = re.findall(r'\[([^\]]+)\]\(([^)]+\.pdf)\)', relative_urls(line))
            title, pdf = links[0]
            self.sections[section].append((title, pdf, links[1][1] if len(links) > 1 else None))
            if pdf.startswith('guides/'):
                self.series[pdf.split('/')[1]] = (title, pdf)
            if len(links) > 1:
                self.by_paper[links[1][1]].append((title, pdf))

    def asset(self, url):
        # Expose only the referenced assets, never an entire sibling checkout.
        if not url.startswith('../'):
            return self.root / url
        rel = Path(url[3:])
        assert not rel.is_absolute() and '..' not in rel.parts
        source = self.root.parent / rel
        if not source.is_file():
            source = Path.home()/'src/math-papers'/rel
        if not source.is_file():
            raise FileNotFoundError(rel)
        target = self.out.parent / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            target.symlink_to(source)
        return source

    def plates(self, title, url):
        pdf = self.asset(url)
        folder = {'fano-proof':'fano-pages','level-guide':'level-pages',
                  'integral-guide':'integral-pages'}.get(pdf.stem,'pages')
        pages = sorted((pdf.parent/folder).glob('page-*.png'),key=lambda p:int(p.stem[5:]))
        assert pages, pdf
        readme = self.root/'README.md' if url.startswith('guides/') else pdf.parents[1]/'README.md'
        text = readme.read_text() if readme.exists() else ''
        for i, page in enumerate(pages,1):
            src = f'{url.rsplit("/",1)[0]}/{folder}/{page.name}'
            self.asset(src)
            key = re.escape(src.split('/',2)[2] if src.startswith('../') else src)
            alt = re.search(r'!\[([^\]]+)\]\('+key+r'\)|<img src="'+key+r'"[^>]*alt="([^"]+)"', text)
            desc = next(filter(None,alt.groups())) if alt else f'{title}, page {i}'
            yield i, src, escape(desc)

    def gallery(self, title, url, label='Visual guide'):
        links = [f'<a href="{url}#page={i}"><img loading="lazy" src="{src}" alt="{desc}"></a>'
                 for i, src, desc in self.plates(title, url)]
        return f"""<section class="guide"><p class="eyebrow">{label}</p>
<h2><a href="{url}">{escape(title)} ↗</a></h2>
<div class="plates">{''.join(links)}</div></section>"""

    def enrich(self, path, body):
        body = relative_urls(body)
        if path.startswith('paper/'):
            pdfs = re.findall(r'href="([^"]+\.pdf)"',body)
            for url in pdfs:
                self.asset(url)
            manuscript = pdfs[0]
            extra = ''.join(self.gallery(*item) for item in self.by_paper.get(manuscript, []))
            if manuscript[3:] in CLEBSCH:
                extra += self.gallery(*self.series['clebsch-series'],'Series guide')
            if extra:
                assert '</blockquote>' in body
                body = body.replace('</blockquote>', '</blockquote>'+extra, 1)
        if path == 'subject/the-clebsch-and-conference-matrix-series':
            body = body.replace('</h1>', '</h1>'+self.gallery(*self.series['clebsch-series'],'Series guide')+'<h2>Papers</h2>')
        return body

    def index(self, papers):
        """Keep the public guide register's order and its manuscript associations."""
        thematic, *subjects = self.sections
        assert thematic == 'Across the papers'
        n = len(self.sections[thematic])
        total = sum(len(self.sections[s]) for s in subjects)

        def grid(section):
            cards = []
            for title, pdf, manuscript in self.sections[section]:
                _, src, desc = next(self.plates(title, pdf))
                related = ''
                if manuscript:
                    related = f'<a class="related-paper" href="{papers[manuscript]}">Paper overview →</a>'
                elif pdf == self.series['clebsch-series'][1]:
                    related = '<a class="related-paper" href="subject/the-clebsch-and-conference-matrix-series/">Series overview →</a>'
                else:
                    assert section == thematic
                cards.append(f'''<article><a href="{pdf}"><img loading="lazy" src="{src}" alt="{desc}">
<span>{escape(title)} ↗</span></a>{related}</article>''')
            return '<div class="guide-grid">' + ''.join(cards) + '</div>'

        jumps = ' · '.join(f'<a href="visual-guides/#field-{i}">{escape(subject)}</a>'
                           for i, subject in enumerate(subjects, 1))
        parts = [f'''<h1>Visual Guides</h1>
<div class="actions"><a href="visual-guides/#thematic">Thematic ({n}) ↓</a>
<a href="visual-guides/#per-paper">Per Paper ({total}) ↓</a></div>
<h2 id="thematic">Thematic</h2>{grid(thematic)}
<h2 id="per-paper">Per Paper</h2><p class="guide-jumps">{jumps}</p>''']
        for i, subject in enumerate(subjects, 1):
            parts.append(f'<h3 class="guide-topic" id="field-{i}">{escape(subject)}</h3>{grid(subject)}')
        return ''.join(parts)
