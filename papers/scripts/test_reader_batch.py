# /// script
# dependencies = ["pymupdf>=1.25"]
# ///
"""uv run papers/scripts/test_reader_batch.py"""
from pathlib import Path
import shutil
import tempfile
import unittest

import pymupdf
import reader_batch as batch


SOURCE = r"""\documentclass{article}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\begin{document}
\section{First}
\begin{lemma}\label{lem:a}Test.\end{lemma}
\begin{theorem}[Title]\label{thm:a}See \ref{lem:a}.\end{theorem}
\section{Second}
\begin{theorem}\label{thm:b}See the statement.\end{theorem}
\end{document}"""


class ReaderBatch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir="/tmp")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def test_per_pdf(self):
        for slug in ("one", "two"):
            page = self.root / slug
            page.mkdir()
            (page / "index.html").write_text(f'<a href="../repo/{slug}.pdf">PDF</a>')
        (self.root / "one/read").mkdir()
        (self.root / "one/read/index.html").touch()
        rows = list(batch.entries(self.root))
        self.assertEqual([(r["pdf"], r["reader"]) for r in rows],
                         [("one.pdf", True), ("two.pdf", False)])

    def test_inputs(self):
        main = self.root / "main.tex"
        main.write_text(r"\input{section} %\input{ignored}")
        (self.root / "section.tex").write_text(SOURCE)
        text, inputs, issues = batch.expand(self.root, main)
        self.assertIn("lem:a", text)
        self.assertEqual(len(inputs), 2)
        self.assertFalse(issues)
        (self.root / "escape.tex").symlink_to(self.root.parent / "outside.tex")
        for name in ("escape", "../outside", "/etc/passwd", "main"):
            main.write_text(r"\input{" + name + "}")
            with self.assertRaises(ValueError):
                batch.expand(self.root, main)

    def test_no_overwrite(self):
        path = batch.private_dir(self.root / "preview")
        with self.assertRaises(FileExistsError):
            batch.private_dir(path)
        with self.assertRaises(ValueError):
            batch.private_dir(Path("/"))

    def test_numbering(self):
        body, rows = batch.statements(SOURCE)
        self.assertEqual([r["destination"] for r in rows],
                         ["theorem.1.1", "theorem.1.2", "theorem.2.1"])
        self.assertEqual(rows[1]["label"], "thm:a")
        with pymupdf.open() as doc:
            page = doc.new_page()
            page.insert_text((50, 50), "Lemma 1.1")
            report = batch.compare(body + r"\label{lem:a}\ref{missing}", rows, doc)
        self.assertFalse(report["aligned"])
        self.assertEqual(report["missing_targets"], ["missing"])
        self.assertEqual(report["duplicate_labels"], ["lem:a"])
        self.assertEqual(report["statement_link_delta"][0]["source"], 1)

    @unittest.skipUnless(shutil.which("pandoc"), "requires sandboxed Pandoc")
    def test_equation_preview(self):
        eq = r"\begin{equation}\label{eq:x}x=2\end{equation} See \eqref{eq:x}."
        source = SOURCE.replace(r"\end{document}", eq + r"\end{document}")
        _, rows = batch.statements(source)
        report = dict(aligned=True, labeled=True, statements=rows, equations={"eq:x": 1})
        html = batch.render(source, report)
        self.assertEqual(html.count('id="eq:x"'), 1)
        self.assertIn('data-reference="eq:x">(1)</a>', html)
        self.assertFalse(report["broken_fragments"])

    @unittest.skipUnless(shutil.which("pandoc"), "requires sandboxed Pandoc")
    def test_numbered_preview(self):
        _, rows = batch.statements(SOURCE)
        report = dict(aligned=True, labeled=True, statements=rows)
        html = batch.render(SOURCE, report)
        self.assertTrue(report["inline"])
        self.assertIn("Lemma 1.1", html)
        self.assertIn('data-reference="lem:a">1.1</a>', html)
        self.assertFalse(report["broken_fragments"])


if __name__ == "__main__":
    unittest.main()
