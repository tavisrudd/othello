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

    def index(self, papers, paper_titles):
        """Use catalogue titles for links, keeping the illustrated titles on the PDFs."""
        thematic, *subjects = self.sections
        groups = {}
        for i, subject in enumerate(subjects, 1):
            for item in self.sections[subject]:
                _, _, manuscript = item
                field, anchor = subject.capitalize(), f'field-{i}'
                if subject == 'Probability and dynamics':
                    repo = manuscript.split('/')[1]
                    if repo.startswith(('skewness-', 'weighted-sphere-')):
                        field, anchor = 'Statistics and sample skewness', 'statistics'
                    elif repo.startswith(('conference-', 'kuramoto-')):
                        field, anchor = 'Coupled oscillators', 'oscillators'
                    else:
                        field = 'Random walks and exact moments'
                groups.setdefault((anchor, field), []).append(item)

        # Paper repositories linked by the thematic PDFs, in reading order.
        themes = {
            'two-hard-problems-one-fool': ('Finite geometry and arithmetic geometry', '''sym5-fano-selmer sym5-fano-heights sym5-fano-second-fibre
                sym5-fano-family sym5-fano-rigidity odd-symmetric-nonvanishing
                sym5-griffiths-tower sym5-griffiths-all-depth sym5-griffiths-density
                sym5-griffiths-exceptional sym5-griffiths-level3 sym5-griffiths-certificates'''),
            'information-at-the-cut': ('Information theory', '''channel-information-profiles
                repair-prices skewness-distribution ame-verification compositional-recovery
                skewness-k3 skewness-k3-five weighted-sphere-moments ame-lu css-local-equivalence
                mds-css-transversal-groups'''),
            'one-arithmetic-many-languages': ('Arithmetic geometry', '''sym5-fano-selmer
                sym5-fano-heights conference-noise-metastability skewness-k3
                chordal-conference-reconstruction clebsch-cubic-phase conference-cut-spectra
                mds-css-transversal-groups sunset-monodromy/sunset-congruence.pdf skewness-distribution skewness-k3-five
                frobenius-avoidance'''),
            'research-programme': ('Across the portfolio', '''clebsch-rigidity/clebsch_rigidity.pdf
                conference-noise-metastability skewness-k3 cubic-stabilization-m1/irrationality_after_one_stabilization.pdf
                cubic-stabilization-irrationality sym5-griffiths-density compositional-recovery'''),
            'clebsch-series': ('The Clebsch series', '''clebsch-passages clebsch-rigidity/clebsch_rigidity.pdf
                clebsch-factorization q13-passant-code chordal-conference-reconstruction
                icosahedral-cubic-pencil'''),
        }

        def paper_link(route):
            return f'<a class="related-paper" href="{route}">{escape(paper_titles[route])}&nbsp;→</a>'

        def grid(items, *, grouped=False):
            cards = []
            for title, pdf, manuscript in items:
                _, src, desc = next(self.plates(title, pdf))
                if grouped:
                    field_label = ""
                    related = paper_link(papers[manuscript])
                else:
                    label, repos = themes[pdf.split('/')[1]]
                    field_label = f'<div class="guide-field">{escape(label)}</div>'
                    links = []
                    for repo in repos.split():
                        routes = {r for path, r in papers.items() if path == f'../{repo}' or path.startswith(f'../{repo}/')}
                        assert len(routes) == 1, (repo, routes)
                        links.append(paper_link(routes.pop()))
                    related = (links[0] + f'<details><summary>{len(links)-1} more papers</summary>'
                               + ''.join(links[1:]) + '</details>')
                    if pdf == self.series['clebsch-series'][1]:
                        related += '<a class="series-link" href="subject/the-clebsch-and-conference-matrix-series/">Series overview →</a>'
                cards.append(f'''<article><a class="guide-cover" href="{pdf}"><img loading="lazy" src="{src}" alt="{desc}">
<span>{escape(title)}&nbsp;↗</span></a>{field_label}{related}</article>''')
            return '<div class="guide-grid">' + ''.join(cards) + '</div>'

        jumps = ''.join(f'<a href="visual-guides/#{anchor}">{escape(field)} <small>{len(items)}</small></a>'
                        for (anchor, field), items in groups.items())
        featured = self.sections[thematic]
        total = sum(map(len, groups.values()))
        parts = [f'''<h1>Visual Guides</h1>
<div class="actions"><a href="visual-guides/#thematic">Thematic ({len(featured)}) ↓</a>
<a href="visual-guides/#per-paper">Per Paper ({total}) ↓</a></div>
<nav class="guide-jumps" id="fields" aria-label="Browse guides by field">{jumps}</nav>
<h2 id="thematic">Thematic</h2>{grid(featured)}
<h2 id="per-paper">Per Paper</h2>''']
        for (anchor, field), items in groups.items():
            parts.append(f'<div class="guide-topic"><h3 id="{anchor}">{escape(field)}</h3>'
                         f'<a href="visual-guides/#fields">All fields ↑</a></div>{grid(items, grouped=True)}')
        return ''.join(parts)
