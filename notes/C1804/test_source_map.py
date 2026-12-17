import json
from pathlib import Path
import tempfile
import unittest

from source_map import catalogue, inspect


class ImportIndex(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.folder = self.repo / "verification"
        self.folder.mkdir()
        self.record = dict(citation="X", pinpoint="Theorem 2", used="existence",
                           conventions=[dict(aspect="base", requirement="field", matched="Q")])

    def save(self, name, data):
        (self.folder / name).write_text(json.dumps(data))

    def scan(self):
        return inspect(self.repo, ["main.pdf"])

    def test_states(self):
        self.assertEqual(self.scan()["status"], "unregistered")
        self.save("imported-sources.json", dict(schema="v1", entries={}, reason="elementary"))
        self.assertEqual(self.scan()["status"], "empty")
        self.assertEqual(self.scan()["errors"], [])
        self.save("imported-sources.json", {})
        self.assertTrue(self.scan()["errors"])

    def test_graph_directions_and_evidence(self):
        self.save("imported-sources.json", dict(schema="v1", sources={"x": self.record}))
        (self.folder / "dependency-graph.dot").write_text(
            '"x" -> "a" [style=dotted];\n"b" -> "x" [label="imports"];\n'
            '"c" -> "x" [style=dotted];\n"x" -> "d" [style=dotted, label="evidence"];\n'
            '"x" -> "e" [style=dashed];')
        self.assertEqual(set(self.scan()["sources"][0]["claims"]), {"a", "b", "c"})

    def test_claim_map(self):
        self.save("imported-sources.json", {"x": self.record})
        self.save("claim-map.json", dict(claims={"a": dict(imports=["x", "bogus"])}))
        (self.folder / "dependency-graph.dot").write_text('"a" -> "x" [style=dotted];')
        report = self.scan()
        self.assertEqual(report["sources"][0]["claims"],
                         {"a": ["claim-map.json", "dependency-graph.dot"]})
        self.assertIn("bogus", report["errors"][0])

    def test_tex_adjacency(self):
        self.save("imported-sources.json", {"x": self.record})
        self.save("claim-map.json", {"a": {}, "b": {}})
        (self.repo / "main.tex").write_text(
            r'\label{a}\coverage{absent}% comment' + '\n' +
            r'\uses{b}\imports{x}' + '\n' + r'\label{b} prose \imports{x}')
        self.assertEqual(self.scan()["sources"][0]["claims"], {"a": ["main.tex:1"]})

    def test_partial_record_and_duplicates(self):
        self.record["conventions"][0].pop("matched")
        self.save("imported-sources.json", {"x": self.record})
        self.assertTrue(self.scan()["errors"])
        (self.folder / "imported-sources.json").write_text('{"x":{}, "x":{}}')
        with self.assertRaises(ValueError):
            self.scan()

    def test_catalogue(self):
        page = self.folder / "index.html"
        page.write_text('href="../alias/companions/sub/main.pdf">PDF</a>')
        self.assertEqual(catalogue(self.repo), {"alias": ["companions/sub/main.pdf"]})
        page.write_text('href="../alias/../main.pdf">PDF</a>')
        with self.assertRaises(ValueError):
            catalogue(self.repo)


if __name__ == "__main__":
    unittest.main()
