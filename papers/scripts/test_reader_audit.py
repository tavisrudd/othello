# /// script
# dependencies = ["beautifulsoup4", "html5lib", "quickjs", "pylatexenc==2.10"]
# ///
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from bs4 import BeautifulSoup

from reader_audit import blocks, matcher
from reader_notation import glossary


class Notation(unittest.TestCase):
    def parse(self, text):
        with TemporaryDirectory() as folder:
            file = Path(folder) / "symbols.tex"
            file.write_text(text)
            return glossary({key: dict(kind="section", number="1") for key in "abcd"}, [file])

    def test_reuse(self):
        entries = self.parse(r"""
        \ReaderSymbol{a}{x}{Title}{Kind}{Meaning}{Limits}{a}
        \ReaderAlias{a}{x}{x_{i,j},x'}
        \ReaderUse{b}{a}{x}
        \ReaderAlias{b}{x}{X}
        \ReaderAlias{a}{x}{z}
        """)
        self.assertEqual(entries[1]["forms"], ["x", "x_{i,j}", "x'", "X"])
        self.assertEqual(entries[1]["source"], "a")
        self.assertNotIn("X", entries[0]["forms"])

    def test_invalid(self):
        x = r'\ReaderSymbol{a}{x}{Title}{Kind}{Meaning}{Limits}{a}'
        for bad in (x+x, x+r'\ReaderAlias{a}{x}{x}', x.replace("{a}", "{unknown}"),
                    x[:-3]+"{unknown}", r'\ReaderUse{b}{a}{x}', r'\input{foo}'):
            with self.assertRaises((ValueError, KeyError)):
                self.parse(bad)

    def test_shadowing_and_restoration(self):
        fragment = r"""<article><h1 id="a">A</h1>
        <p>\(x + x_i + \operatorname{x}\)</p>
        <h3 id="b">B</h3>
        <p>\(x\) <span id="c">\(x\)</span> \(x\)</p>
        <h4>reset</h4><p>\(x\)</p>
        <h2 id="d">D</h2><p>\(x\)</p></article>"""
        items = list(blocks(BeautifulSoup(fragment, "html5lib").article))
        payload = dict(symbols=[dict(scope=s, forms=["x"]) for s in "abc"],
                       profile={"notationScopes":["b"]}, items=items)
        data = json.loads(matcher()(json.dumps(payload)))
        self.assertNotIn("contexts", data)
        traced = json.loads(matcher(contexts=True)(json.dumps(payload)))
        contexts = traced.pop('contexts')
        self.assertEqual(data, traced)
        self.assertEqual([c['id'] for c in contexts if c['id'] is not None], [0,1,2,1,0])
        self.assertEqual(contexts[1]['source'], r'x + x_i + \operatorname{x}')
        self.assertEqual(contexts[1]['offset'], 4)
        self.assertIsNone(contexts[1]['id'])
        self.assertEqual(data["hits"], [[0,0,1],[1,0,3],[2,0,3],[1,0,3],[0,0,5]])


if __name__ == "__main__":
    unittest.main()
