"""Offline tests of the shared paper selection."""
import subprocess
import unittest
from contextlib import redirect_stderr
from io import StringIO
from unittest.mock import patch

import paper_repos as r


def guard(name):
    if name == "missing":
        raise SystemExit("Refusing " + name)
    if name == "no-origin":
        raise subprocess.CalledProcessError(2, "git")


class SelectTests(unittest.TestCase):
    def select(self, active, requested=()):
        err = StringIO()
        with patch.object(r, "active", set(active)), patch.object(r, "guard", guard), redirect_stderr(err):
            return r.select(list(requested)), err.getvalue()

    def test_default_skips_unusable_checkouts_with_a_warning(self):
        names, err = self.select(["b", "missing", "a", "no-origin"])
        self.assertEqual(names, ["a", "b"])
        self.assertIn("skipping missing: no local checkout yet", err)
        self.assertIn("skipping no-origin: no usable Git origin", err)
        self.assertNotIn("\033", err)

    def test_named_repository_still_refuses(self):
        with self.assertRaises(SystemExit):
            self.select(["a", "missing"], ["a", "missing"])

    def test_nothing_usable_stops(self):
        with self.assertRaises(SystemExit):
            self.select(["missing"])


if __name__ == "__main__":
    unittest.main()
