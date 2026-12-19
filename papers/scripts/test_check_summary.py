"""Run with python3 -m unittest discover -s papers/scripts -p test_check_summary.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_summary import ATLAS_AREAS, PAPERS, atlas_differences, audit, cross_listed, grouping_errors, guide_errors, refresh, series_block, series_errors
import paper_routes


class PortfolioTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.sources = {"two-papers": root}
        repo = "https://github.com/tavisrudd/two-papers"
        site = "https://tavisrudd.github.io/two-papers"
        doi = "[DOI](https://doi.org/10.5281/zenodo.11) [first release 2026-01-01](https://doi.org/10.5281/zenodo.12)"
        (root / "README.md").write_text(doi)
        for name in ("one", "two"):
            (root / (name + ".pdf")).touch()
        nav = "[Area](#area)\n\n## Area\n"
        self.readme = f"""2 preprints including companions · 1 exact Rust solver
{nav}
| **One** | [PDF]({site}/one.pdf) [companion]({site}/two.pdf) [repo]({repo}) {doi} [abstract](ABSTRACTS.md#one) |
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
            f"{prefix} {name}\n[PDF]({site}/{name.lower()}.pdf) [repo]({repo}) {doi}\n> **Abstract.** Text\n"
            for prefix, name in [("###", "One"), ("####", "Two")]
        )

    def test_nested_companion_counts_but_software_does_not(self):
        self.assertEqual(audit(self.readme, self.abstracts, self.sources), ([], {"Area": 2}, 1))

    def test_refresh_does_not_redate_historical_citations(self):
        history = "[independent proof](https://doi.org/10.5281/zenodo.98)"
        readme = self.readme.replace("2 preprints", "42 preprints") + history
        abstracts = self.abstracts.replace("first release", "Originally published")
        updated = refresh(readme.replace("zenodo.12", "zenodo.99"),
                          abstracts.replace("2026-01-01", "2025-12-31"), self.sources)
        self.assertEqual(updated[0], self.readme + history)
        self.assertEqual(updated[1], abstracts.replace("Originally published", "First public deposit"))
        self.assertEqual(refresh(*updated, self.sources), updated)

    def test_guide_coverage_and_paper_pairing(self):
        root = self.sources["two-papers"]
        folder = root / "visual_proof"
        folder.mkdir()
        (folder / "guide.pdf").touch()
        summary = root / "summary"
        repo = "https://tavisrudd.github.io/two-papers/"
        row = f"[Guide]({repo}visual_proof/guide.pdf) · [Paper]({repo}one.pdf)\n"
        self.assertEqual(list(guide_errors(row, summary, self.sources)), [])
        for bad in ("", row * 2, row.replace("one.pdf", "missing.pdf")):
            self.assertTrue(list(guide_errors(bad, summary, self.sources)))

    def test_drift(self):
        for old, new, diagnostic in [
            ("2 preprints", "1 preprints", "header"),
            ("2 preprints", "2 manuscripts", "header"),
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

    def test_groupings_outside_the_tables(self):
        site = "https://tavisrudd.github.io"
        abstracts = "".join(f"## {area}\n### {name}\n[PDF]({site}/{name}/{name}.pdf)\n"
                            for area, name in [("Geometry", "a"), ("Geometry", "b"), ("Codes", "c")])
        lead = f"**Codes** · [Paper]({site}/c/c.pdf)\n"
        row = "- [Guide](g.pdf) · [Paper](" + site + "/{0}/{0}.pdf)\n"
        index = ("# Guides\n\n## Across\n\n## Geometry\n" + row.format("a") + row.format("b")
                 + "\n## Codes\n" + row.format("c"))
        self.assertEqual(list(grouping_errors(lead, index, abstracts)), [])
        for readme, guides, diagnostic in [
            (lead.replace("Codes", "Coding"), index, "Discover lead"),
            (lead, index.replace("## Codes", "## Coding"), "not Coding"),
            (lead, index.replace("a/a.pdf", "c/c.pdf"), "not Geometry"),
            (lead, index.replace("a/a", "x/x").replace("b/b", "a/a").replace("x/x", "b/b"), "catalogue order"),
        ]:
            with self.subTest(diagnostic=diagnostic):
                self.assertIn(diagnostic, " ".join(grouping_errors(readme, guides, abstracts)))

    def test_series_list_and_numerals(self):
        self.assertEqual([paper_routes.numeral(n) for n in (1, 4, 6, 9, 14)], ["I", "IV", "VI", "IX", "XIV"])
        abstracts = (paper_routes.SUMMARY / "ABSTRACTS.md").read_text()
        block = series_block(abstracts)
        readme = f"<!-- series:start -->\n{block}<!-- series:end -->"
        self.assertEqual(list(series_errors(readme, block)), [])
        for bad in (readme.replace("| IV ", "| V "), readme.replace("<!-- series:end -->", "")):
            self.assertTrue(list(series_errors(bad, block)))
        with self.assertRaises(ValueError):
            paper_routes.series({})

    def test_atlas_regions(self):
        summary = paper_routes.SUMMARY
        abstracts = (summary / "ABSTRACTS.md").read_text()
        areas = PAPERS.parent / ATLAS_AREAS
        listings = paper_routes.cross_listings(paper_routes.catalogue(abstracts))
        self.assertEqual(atlas_differences(abstracts, summary, areas, listings), [])
        alias = "conference-noise-metastability"
        wrong = {**listings, alias: ["Random Walks and Exact Moments"]}
        self.assertEqual(atlas_differences(abstracts, summary, areas, wrong), [alias])
        moved = abstracts.replace("\n## Dynamical Systems on Networks\n", "\n")
        self.assertIn("conference-noise-metastability", atlas_differences(moved, summary, areas, listings))

    def test_cross_listings(self):
        site = "https://tavisrudd.github.io"
        abstracts = "".join(f"## {area}\n### {name.title()}\n[PDF]({site}/{name}/{name}.pdf)\n"
                            for area, name in [("Codes: Linear", "a"), ("Graphs", "b")])
        papers = paper_routes.catalogue(abstracts)
        for found, diagnostic in [
            ({"x": ["Graphs"]}, "unknown paper x"),
            ({"a": ["Groups"]}, "unknown field Groups"),
            ({"a": ["Codes: Linear"]}, "repeats its home field"),
            ({"a": []}, "one or two"),
            ({"a": ["Graphs", "Graphs"]}, "one or two"),
        ]:
            with self.subTest(diagnostic=diagnostic):
                self.assertIn(diagnostic, " ".join(paper_routes.cross_listing_errors(found, papers)))
        self.assertEqual(list(paper_routes.cross_listing_errors({"a": ["Graphs"]}, papers)), [])
        self.assertEqual(paper_routes.guests(papers, {"a": ["Graphs"]}), {"Graphs": ["a"]})

        labels = {"Codes: Linear": "Codes", "Graphs": "Graph theory"}
        plain = ("Intro\n## Codes: Linear\n\n| **A** | x |\n\n---\n\n## Graphs\n\n| **B** | x |\n\n---\n"
                 '```mermaid\n    a["One<br/>two"]\n    b["B"]\n```\n')
        listed = cross_listed(plain, abstracts, {"a": ["Graphs"]}, labels)
        self.assertIn("| **B** | x |\n\n<!-- guests:start -->", listed)
        self.assertIn("- [A](ABSTRACTS.md#a) · Home field: [Codes: Linear](#codes-linear)\n", listed)
        self.assertIn('a["One<br/>two<br/>also in graph theory"]', listed)
        self.assertEqual(cross_listed(listed, abstracts, {"a": ["Graphs"]}, labels), listed)
        self.assertEqual(cross_listed(listed, abstracts, {}, labels), plain)
