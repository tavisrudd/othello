"""Run with uv run --no-project --with markdown python -m unittest discover -s notes/C1799/preview."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys
import unittest
import unittest.mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogue
from check_lists import guide_errors, keyword_errors, list_errors
from records import Catalogue, keywords, paper_routes


def entry(title, repo):
    return (f'### {title}\n\n[PDF](https://tavisrudd.github.io/{repo}/main.pdf)\n\n> **Abstract.** Text\n\n---\n\n')


class ListTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)
        (self.site/'ABSTRACTS.md').write_text(
            '# Abstracts\n\n## Codes & Arcs\n\n' + entry('One', 'ame-lu') + entry('Two', 'two') + entry('Three', 'three')
            + '## Graphs\n\n' + entry('Four', 'four') + entry('Five', 'five'))
        # One source of each kind, and a paper without keywords.
        self.sources = {
            'ame-lu': (r'\textbf{Keywords.} Cubic' + '\n' + r'threefold; \(A_5\)-action; Abel--Jacobi map.' + '\n\n'
                       + r'\textbf{2020 Mathematics Subject Classification.} 14G25,' + '\n14J30.\n\n', ['unused']),
            'two': ('\\hypersetup{pdfkeywords={elliptic curve,\n  Néron--Severi torus}}', ['unused']),
            'three': ('', ['K3 surfaces', 'SL(2,q)']), 'four': ('', []), 'five': ('', ['R&D <codes>'])}
        rows = ''
        for repo, (tex, deposit) in self.sources.items():
            folder = self.site/'papers'/repo
            folder.mkdir(parents=True)
            (folder/('main.tex' if repo != 'ame-lu' else 'source.tex')).write_text(
                '\\documentclass{article}\n% \\textbf{Keywords.} hidden\n\\begin{document}\n' + tex + '\n\\end{document}\n')
            (folder/'.zenodo.json').write_text(json.dumps({'keywords': deposit}))
            rows += f'[[repository]]\nname = "{repo}"\nsource = "papers/{repo}"\n'
        (self.site/'papers/repositories.toml').write_text(rows)
        self.aliases = {'cubic threefolds': ['Cubic threefold'], 'elliptic curves': ['elliptic curve']}
        (self.site/'aliases.json').write_text(json.dumps(self.aliases))
        for name, value in [('PAPERS', self.site/'papers'), ('ALIASES', self.site/'aliases.json')]:
            patch = unittest.mock.patch.object(keywords, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        with unittest.mock.patch.multiple(
                'records.paper_routes', cross_listings=lambda _: {'three': ['Graphs'], 'two': ['Graphs']},
                series=lambda _: [{'title': 'A Series', 'slug': 'a', 'papers': ['five', 'ame-lu']}]):
            self.records = Catalogue.load(self.site)
        catalogue.generate(self.site, self.records, self.write)
        self.write('paper/ame-lu/read', 'Reader', '')

    def write(self, path, _, body):
        folder = self.site/path
        folder.mkdir(parents=True, exist_ok=True)
        (folder/'index.html').write_text(f'<html><body><main>{body}</main></body></html>')

    def guides(self, *edits):
        def topic(field, path, paper):
            return (f'<div class="guide-topic"><h3>{field}</h3><a href="{path}/">Field page</a></div><div class="guide-grid">'
                    f'<article><a class="related-paper" href="paper/{paper}/">P</a></article></div>')
        text = ('<nav class="guide-jumps"><a>Codes &amp; Arcs <small>1</small></a><a>Graphs <small>1</small></a></nav>'
                '<div class="guide-field">Series</div>'
                + topic('Codes &amp; Arcs', self.records.fields[0].path, 'ame-lu') + topic('Graphs', 'subject/graphs', 'four'))
        for old, new in edits:
            assert old in text, old
            text = text.replace(old, new)
        self.write('visual-guides', '', text)
        return '\n'.join(guide_errors(self.site, self.records))

    def test_formula_underscores(self):
        body = catalogue.reading('linear [2m,m+1]_q codes over F_q and _Title Here_, [a](x_y_z.pdf)')
        self.assertIn('[2m,m+1]_q codes over F_q and <em>Title Here</em>', body)
        self.assertIn('href="x_y_z.pdf"', body)

    def test_guide_fields(self):
        self.assertEqual(self.guides(), '')
        for edit, message in [(('<h3>Graphs', '<h3>Networks'), 'unknown field Networks'),
                              (('paper/four/', 'paper/three/'), 'its home is Codes & Arcs'),
                              (('Graphs <small>1', 'Graphs <small>2'), 'field menu differs'),
                              (('subject/graphs/', 'subject/old/'), 'does not link'),
                              (('>Series<', '>Geometry<'), 'unknown field label')]:
            self.assertIn(message, self.guides(edit))

    def keyword_errors(self):
        routes = paper_routes.catalogue((self.site/'ABSTRACTS.md').read_text())
        return '\n'.join(keyword_errors(self.site, routes, self.site/'papers', self.aliases))

    def test_keyword_sources(self):
        self.assertEqual(self.keyword_errors(), '')
        found = {paper.alias: (paper.keywords, paper.codes) for paper in self.records.papers}
        self.assertEqual(found['ame-lu'], (('cubic threefolds', 'A₅-action', 'Abel–Jacobi map'), ('14G25', '14J30')))
        self.assertEqual(found['two'][0], ('elliptic curves', 'Néron–Severi torus'))
        self.assertEqual(found['three'][0], ('K3 surfaces', 'SL(2,q)'))
        self.assertEqual(found['four'], ((), ()))
        self.assertNotIn('class="keywords"', (self.site/'paper/four/index.html').read_text())

    def test_keyword_mismatches(self):
        for page, edit, message in [
            ('papers', ('"A₅-action",', ''), 'paper/ame-lu/: the search keywords differ'),
            ('papers', ('"K3 surfaces"', '"K3 surfaces","invented"'), 'paper/three/: the search keywords differ'),
            ('papers', ('MSC 14J30', 'MSC 14J31'), 'paper/ame-lu/: the search codes differ'),
            ('papers', ('"paper/four/":[],', ''), 'does not cover every paper'),
            ('papers', ('"SL(2,q)"', '"SL(3,q)"'), 'paper/three/: searching for SL(2,q) does not find'),
            ('paper/two', ('>elliptic curves<', '>elliptic curve<'), 'paper/two/: the page and the search data'),
            ('paper/two', ('q=elliptic+curves', 'q=elliptic'), 'paper/two/: the keyword elliptic curves links'),
            ('paper/three', ('papers/?q=K3', 'paper/?q=K3'), 'paper/three/: the keyword K3 surfaces links'),
        ]:
            with self.subTest(message):
                path = self.site/page/'index.html'
                before = path.read_text()
                self.change(page, edit)
                self.assertIn(message, self.keyword_errors())
                path.write_text(before)
        source = self.site/'papers/three/.zenodo.json'
        source.write_text(json.dumps({'keywords': ['K3 surfaces']}))
        self.assertIn('paper/three/: the search keywords differ', self.keyword_errors())

    def test_keyword_aliases(self):
        for table in ({'a': ['b'], 'c': ['b']}, {'a': ['b'], 'b': ['c']}, {'a': ['a']}):
            (self.site/'aliases.json').write_text(json.dumps(table))
            with self.subTest(table), self.assertRaises(ValueError):
                keywords.aliases()

    def errors(self):
        return '\n'.join(list_errors(self.site, self.records))

    def change(self, page, *edits):
        path = self.site/page/'index.html'
        text = path.read_text()
        for old, new in edits:
            self.assertIn(old, text)
            text = text.replace(old, new, 1)
        path.write_text(text)

    def test_generated_lists_agree(self):
        self.assertEqual(self.errors(), '')
        rows = [(e.paper.title, e.guest) for e in self.records.entries(self.records.fields[1])]
        self.assertEqual(rows, [('Four', False), ('Five', False), ('Two', True), ('Three', True)])

    def test_prose_on_a_field_page_is_ignored(self):
        self.change('subject/graphs', ('</h1>', '</h1><p>See <a href="paper/ame-lu/">One</a> and <b>others</b>.</p>'))
        self.assertEqual(self.errors(), '')

    def test_mismatch_on_one_page(self):
        two, four, five = (f'<a class="row" href="paper/{a}/">{t}</a>'
                           for a, t in [('two', 'Two'), ('four', 'Four'), ('five', 'Five')])
        home = '<p>Home field: <a href="subject/codes-arcs/">Codes &amp; Arcs</a></p>'
        for name, edits in {
            'dropped': [(four, '')],
            'reordered': [(four + five, five + four)],
            'retitled': [(four, four.replace('Four', 'For'))],
            'guest mark missing': [(f'<div class="guest">{two}{home}</div>', two)],
            'home name changed': [(home, home.replace('Codes &amp; Arcs', 'Graphs'))],
            'home name missing': [(home, '')],
        }.items():
            for page in ('subject/graphs', 'papers'):
                with self.subTest(name, page=page):
                    before = (self.site/page/'index.html').read_text()
                    self.change(page, *edits)
                    self.assertIn('subject/graphs: Papers page has', self.errors())
                    (self.site/page/'index.html').write_text(before)

    def test_last_paper_dropped(self):
        self.change('subject/codes-arcs', ('<a class="row" href="paper/three/">Three</a>', ''))
        self.assertIn('3 papers on the Papers page, 2 on its own page', self.errors())

    def test_wrong_count(self):
        self.change('papers', ('<small>4</small>', '<small>2</small>'))
        self.assertIn('the count says 2 but 4 papers are listed', self.errors())

    def test_series_numeral_and_sigil(self):
        self.change('series/a', ('data-part="II"', 'data-part="III"'))
        self.assertIn('series/a: Papers page has', self.errors())
        self.change('series/a', ('data-part="III"', 'data-part="II"'), ('class="reader-sigil"', 'class="other"'))
        self.assertIn('series/a: Papers page has', self.errors())

    def test_reader_without_sigil(self):
        self.write('paper/four/read', 'Reader', '')
        self.assertIn('paper/four/: Reader sigil', self.errors())

    def test_paper_page_fields(self):
        self.change('paper/two', ('<p class="also-in">Also in <a href="subject/graphs/">Graphs</a></p>', ''))
        self.assertIn('paper/two/: names the fields', self.errors())

    def test_shared_rendering_fault(self):
        row = '<a class="row" href="paper/four/">Four</a>'
        for page in ('subject/graphs', 'papers'):
            self.change(page, (row, ''))
        self.change('papers', ('<small>4</small>', '<small>3</small>'))
        self.assertIn('subject/graphs: the list differs from the records', self.errors())
        self.assertIn('paper/four/: 0 home fields', self.errors())


if __name__ == '__main__':
    unittest.main()
