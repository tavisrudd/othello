"""Run with python3 -m unittest discover -s papers/scripts -p test_check_summary.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_summary import audit


class PortfolioTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.sources = {"two-papers": root}
        repo = "https://github.com/tavisrudd/two-papers"
        doi = "[DOI](https://doi.org/10.5281/zenodo.11) [first release 2026-01-01](https://doi.org/10.5281/zenodo.12)"
        (root / "README.md").write_text(doi)
        for name in ("one", "two"):
            (root / (name + ".pdf")).touch()
        nav = "[Area](#area)\n\n## Area\n"
        self.readme = f"""2 manuscripts including companions · 1 areas
{nav}
| **One** | [PDF]({repo}/blob/main/one.pdf) [companion]({repo}/blob/main/two.pdf) [repo]({repo}) {doi} [abstract](ABSTRACTS.md#one) |
```mermaid
flowchart LR
  subgraph A["Area"]
    two_papers__one["One"]
    two_papers__two["Two"]
    ERG["Software"]
    two_papers__one --> two_papers__two
  end
```
"""
        self.abstracts = nav + "".join(
            f"{prefix} {name}\n[PDF]({repo}/blob/main/{name.lower()}.pdf) [repo]({repo}) {doi}\n> **Abstract.** Text\n"
            for prefix, name in [("###", "One"), ("####", "Two")]
        )

    def test_nested_companion_counts_but_software_does_not(self):
        self.assertEqual(audit(self.readme, self.abstracts, self.sources), ([], {"Area": 2}, 1))

    def test_drift(self):
        for old, new, diagnostic in [
            ("2 manuscripts", "1 manuscripts", "header"),
            ("#area", "#absent", "navigation"),
            ("#one", "#two", "abstract link"),
            ("two.pdf", "one.pdf", "duplicate PDF"),
            ("one.pdf", "lost.pdf", "missing PDF"),
            ("zenodo.11", "zenodo.13", "DOI"),
            ("2026-01-01", "2026-01-02", "date"),
            ('two_papers__two["Two"]', '', "map node"),
            ('A["Area"]', 'A["Other"]', "misplaced"),
            ("--> two_papers__two", "--> ghost", "endpoint"),
        ]:
            with self.subTest(old=old):
                issues, _, _ = audit(self.readme.replace(old, new), self.abstracts, self.sources)
                self.assertIn(diagnostic, " ".join(issues))

    def test_absent_abstract_and_unlisted_repository(self):
        self.sources["new-paper"] = next(iter(self.sources.values()))
        issues, _, _ = audit(self.readme, self.abstracts.replace("**Abstract.**", ""), self.sources)
        self.assertIn("abstract text", " ".join(issues))
        self.assertIn("new-paper", " ".join(issues))
