"""Offline tests of Pages discovery and activation."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

spec = importlib.util.spec_from_file_location(
    "pages", Path(__file__).with_name("paper-pages.py")
)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


def repo(name, enabled):
    return {
        "full_name": f"{p.owner}/{name}",
        "visibility": "public",
        "archived": False,
        "disabled": False,
        "fork": False,
        "default_branch": "main",
        "has_pages": enabled,
    }


class PagesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name in ("old", "new"):
            (root / name / ".git").mkdir(parents=True)
        mocks = patch.multiple(
            p,
            root=root,
            headers={},
            pdfs={"old": {"main.pdf"}, "new": {"main.pdf"}},
            select=Mock(return_value=["old", "new"]),
            guard=Mock(),
            api=Mock(),
            check_pdf=Mock(return_value=True),
            auth=Mock(return_value={"Authorization": "example"}),
        )
        mocks.start()
        self.addCleanup(mocks.stop)
        p.record("old", True)

    def invoke(self, *args):
        with (
            patch.object(sys, "argv", ["pages", *args]),
            patch.object(p.time, "sleep"),
        ):
            p.run()

    def test_warm_cache_does_not_prompt_or_request(self):
        p.record("new", True)
        self.invoke("--apply")
        p.auth.assert_not_called()
        p.api.assert_not_called()
        p.select.assert_called_once()

    def test_apply_rechecks_and_creates_only_new_site(self):
        missing = repo("new", False)
        p.api.side_effect = [missing, missing, {"status": "building"}]
        self.invoke("--apply")
        path = f"repos/{p.owner}/new"
        self.assertEqual(
            p.api.call_args_list,
            [
                call(path),
                call(path),
                call(path + "/pages", {"source": {"branch": "main", "path": "/"}}),
            ],
        )
        p.guard.assert_called_once_with("new")
        self.assertTrue(p.cached("new"))

    def test_refresh_evicts_disabled_and_discovers_existing(self):
        p.api.side_effect = [repo("old", False), repo("new", True)]
        self.invoke("--refresh")
        self.assertFalse(p.cached("old"))
        self.assertTrue(p.cached("new"))
        p.auth.assert_not_called()

    def test_live_check_bypasses_cache(self):
        p.api.side_effect = [repo("old", True), repo("new", True)]
        self.invoke("--check")
        self.assertEqual(p.check_pdf.call_count, 2)
        self.assertTrue(p.cached("new"))

    def test_conflict_is_not_cached(self):
        missing = repo("new", False)
        p.api.side_effect = [missing, missing, None]
        with self.assertRaises(SystemExit):
            self.invoke("--apply")
        self.assertFalse(p.cached("new"))
