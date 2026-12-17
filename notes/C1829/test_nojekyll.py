"""Exercise the release surface in disposable standalone Git repositories."""

import os
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch


SOURCE = Path(__file__).resolve().parents[2] / "papers/compositional-recovery"
VERIFIER = Path("verification/verify_release.py")


class PagesMarkerTest(unittest.TestCase):
    def setUp(self):
        # Keep inherited Git overrides away from the disposable test indexes.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.enterContext(patch.dict(os.environ, env, clear=True))
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.marker = self.root / ".nojekyll"
        paths = runpy.run_path(str(SOURCE / VERIFIER))["distribution_paths"]()
        self.assertNotIn(self.marker.name, paths)
        for path in paths:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / path, target)
        self.git("init", "--quiet")
        self.git("add", "--force", "--", *paths)
        self.check = runpy.run_path(str(self.root / VERIFIER))["check_public_surface"]

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True)

    def track_marker(self):
        self.git("add", "--", self.marker.name)

    def reject_marker(self):
        with self.assertRaisesRegex(SystemExit, r"\.nojekyll must be an empty regular file"):
            self.check()

    def test_omitted(self):
        self.check()

    def test_empty(self):
        self.marker.touch()
        self.track_marker()
        self.check()

    def test_nonempty(self):
        self.marker.write_text("unexpected")
        self.track_marker()
        self.reject_marker()

    def test_symlink_to_empty_file(self):
        target = self.root / "empty"
        target.touch()
        self.marker.symlink_to(target)
        self.track_marker()
        self.reject_marker()

    def test_dangling_symlink(self):
        self.marker.symlink_to("missing")
        self.reject_marker()

    def test_directory(self):
        self.marker.mkdir()
        self.reject_marker()

    def test_tracked_missing(self):
        self.marker.touch()
        self.track_marker()
        self.marker.unlink()
        with self.assertRaisesRegex(SystemExit, r"missing tracked \.nojekyll"):
            self.check()

    def test_unexpected_tracked_file(self):
        self.marker.touch()
        self.track_marker()
        (self.root / "surplus").touch()
        self.git("add", "--", "surplus")
        with self.assertRaisesRegex(SystemExit, r"unexpected=\['surplus'\]"):
            self.check()


if __name__ == "__main__":
    unittest.main()
