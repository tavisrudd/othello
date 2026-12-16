"""Guards against stale bindings, assignments, omitted terms and unapproved axioms."""

import contextlib
import copy
import io
import json
import unittest
from unittest.mock import patch
import check_formal_artifact as c


class Drift(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(c.CLAIMS.read_text())
        self.row = self.manifest["claims"][0]
        self.signatures = c.terminal_signatures(c.reviewer_sources(self.manifest))
        c.check_rows(self.manifest, self.signatures)

    def reject(self, fn, *args):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            fn(*args)

    def test_passages(self):
        for i in (0, 1, 4):
            p = list(c.passage())
            p[i] += " changed"
            with patch.object(c, "passage", return_value=p):
                self.reject(c.check_rows, self.manifest, self.signatures)

    def test_assignment(self):
        for k, v in (("coverage", "unknown"), ("declarations", []), ("proof_route", ""),
                     ("uses", ["spurious"]), ("manuscript_label", "unknown")):
            m = copy.deepcopy(self.manifest)
            m["claims"][0][k] = v
            self.reject(c.check_rows, m, self.signatures)

    def test_type(self):
        self.reject(c.checked_types, {"test": "⋯"})
        self.signatures[next(iter(self.signatures))] += " changed"
        self.reject(c.check_rows, self.manifest, self.signatures)

    def test_axioms(self):
        self.reject(c.axiom_list, "propext, Unapproved", "test")
        self.reject(c.axiom_list, "propext, propext", "test")


if __name__ == "__main__":
    unittest.main()
