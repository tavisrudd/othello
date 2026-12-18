"""Exercise the notation check on synthetic Git histories and real exporter output."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import check_clebsch_metadata as gate

MAP = "notation/symbols.tex"
GUIDE = "visual_proof/notation.json"
TRUST = "verification/trust_manifest.json"
SYMBOL = r"\ReaderSymbol{paper-start}{A}{Arc}{Set}{Points}{}{paper-start}"
BINDINGS = json.dumps({"slug": gate.SLUG, "titles": ["Arc"],
                       "plates": {"1.2.3": {"A": ["paper-start", "A"]}}})


def write(root, path, text):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)


def commit(root):
    if not (root / ".git").exists():
        gate.git(root, "init", "-q")
    gate.git(root, "add", "--", ".")
    gate.git(root, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
             "-c", "commit.gpgsign=false", "commit", "-qm", "Synthetic release")
    return gate.git(root, "rev-parse", "HEAD").decode().strip()


class MetadataTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.authority = Path(tmp.name).resolve() / "authority"
        self.paper = self.authority / gate.SOURCE
        self.mirror = self.authority.parent / "mirror"
        self.patch(gate.exporter, REPO_ROOT=self.authority, PAPER_REGISTRY="registry.toml")
        write(self.authority, "registry.toml", f"""schema_version = 1
[[paper]]
id = "test"
dir = "{gate.SOURCE}"
main = "clebsch_rigidity.tex"
""")
        write(self.authority, gate.exporter.REPOSITORY_MAP, f"""schema_version = 1
[destinations]
local_root = "~/src/math-papers"
github_owner = "tavisrudd"
[[repository]]
name = "{gate.NAME}"
source = "{gate.SOURCE}"
paper_ids = ["test"]
disposition = "active"
include_release_pdfs = true
""")
        # All eight pinned inputs are synthetic files with identical contents.
        inputs = dict(checker_outputs="verification/checker_outputs.json",
                      companion_manuscript="clebsch_rigidity_computational_companion.tex",
                      companion_pdf="clebsch_rigidity_computational_companion.pdf",
                      companion_trust="verification/computational_companion_trust.json",
                      formal_companion="FORMAL_COMPANION.json",
                      manuscript_pdf="clebsch_rigidity.pdf", manuscript="clebsch_rigidity.tex",
                      statement_identity="verification/statement_identity.json")
        for path in (*inputs.values(), "README.md", "verification/verify_release.py"):
            write(self.paper, path, "{}")
        rows = [{"id": str(n)} for n in range(27)]
        trust = {"verify_all": {"checks": rows}}
        surface = gate.exporter.sha256(json.dumps(trust, sort_keys=True, separators=(",", ":")).encode())
        hashes = {name + "_sha256": gate.exporter.sha256(b"{}") for name in inputs}
        report = json.dumps(dict(check_count=27, status="passed", checks=[dict(r, status="passed") for r in rows],
                                 inputs=dict(hashes, release_surface_sha256=surface)))
        write(self.paper, gate.OUTPUT, report)
        trust["verify_all"]["output"] = dict(path=gate.OUTPUT, repository="paper",
                                              sha256=gate.exporter.sha256(report.encode()))
        write(self.paper, TRUST, json.dumps(trust))
        source = commit(self.authority)
        gate.exporter.materialize_repository(source, gate.NAME, self.mirror)
        mirror = commit(self.mirror)
        gate.git(self.mirror, "tag", gate.TAG, mirror)
        self.patch(gate, AUTHORITY_BASE=source, MIRROR_BASE=mirror, MIRROR=self.mirror, SURFACE=surface)

    def patch(self, obj, **values):
        context = patch.multiple(obj, **values)
        context.start()
        self.addCleanup(context.stop)

    def export(self, path=MAP, data=SYMBOL):
        write(self.paper, path, data)
        rev = commit(self.authority)
        with tempfile.TemporaryDirectory() as tmp:
            candidate = Path(tmp) / "export"
            gate.exporter.materialize_repository(rev, gate.NAME, candidate)
            shutil.copytree(candidate, self.mirror, dirs_exist_ok=True)
        commit(self.mirror)

    def test_paper_notation_and_unrelated_dirt(self):
        self.export()
        write(self.authority, "other-lane", "unrelated")
        (self.paper / MAP).chmod(0o664)
        (self.mirror / MAP).chmod(0o444)
        result = gate.check()
        self.assertEqual(result["changed"], sorted(gate.GENERATED | {MAP}))
        self.assertFalse(result["full_replay"])

    def test_guide_metadata_and_both(self):
        self.export(GUIDE, BINDINGS)
        self.assertIn(GUIDE, gate.check()["changed"])
        self.export()
        self.assertEqual(set(gate.check()["changed"]), gate.MAPS | gate.GENERATED)

    def test_invalid_guide(self):
        self.export(GUIDE, BINDINGS.replace("1.2.3", "2"))
        with self.assertRaisesRegex(gate.exporter.Refused, "guide scope"):
            gate.check()

    def test_dirty_inputs(self):
        self.export()
        for root in (self.paper, self.mirror):
            write(root, "unexpected", "untracked")
            with self.assertRaisesRegex(gate.exporter.Refused, "dirty inputs"):
                gate.check()
            (root / "unexpected").unlink()

    def test_hidden_worktree_drift(self):
        self.export()
        gate.git(self.mirror, "update-index", "--assume-unchanged", "README.md")
        write(self.mirror, "README.md", "changed")
        with self.assertRaisesRegex(gate.exporter.Refused, "worktree differs"):
            gate.check()

    def test_source_and_proof_changes(self):
        self.export()
        for path in ("README.md", "clebsch_rigidity.tex", "clebsch_rigidity.pdf",
                     "visual_proof/pages/page-1.png", "verification/verify_release.py", TRUST):
            with self.subTest(path=path):
                write(self.paper, path, "changed")
                commit(self.authority)
                with self.assertRaisesRegex(gate.exporter.Refused, "outside notation"):
                    gate.check()
                if path.startswith("visual_proof"):
                    (self.paper / path).unlink()
                else:
                    gate.git(self.authority, "restore", "--source", gate.AUTHORITY_BASE, "--", gate.SOURCE + "/" + path)
                commit(self.authority)

    def test_tampered_generated_files(self):
        self.export()
        for path in sorted(gate.GENERATED):
            original = (self.mirror / path).read_text()
            write(self.mirror, path, original + " ")
            commit(self.mirror)
            with self.assertRaisesRegex(gate.exporter.Refused, "differs from committed export"):
                gate.check()
            write(self.mirror, path, original)
            commit(self.mirror)

    def test_maps_must_match(self):
        self.export()
        write(self.mirror, MAP, SYMBOL + "\n")
        commit(self.mirror)
        with self.assertRaisesRegex(gate.exporter.Refused, "differs from committed export"):
            gate.check()

    def test_full_replay_input_and_receipt(self):
        self.export()
        write(self.mirror, "clebsch_rigidity.pdf", "different")
        with self.assertRaisesRegex(gate.exporter.Refused, "release input hashes"):
            gate.check_identity(self.mirror)
        write(self.mirror, gate.OUTPUT, "{}")
        with self.assertRaisesRegex(gate.exporter.Refused, "release output hash"):
            gate.check_identity(self.mirror)

    def test_clean_mirror_only_proof_edit(self):
        self.export()
        write(self.mirror, "verification/verify_release.py", "changed")
        commit(self.mirror)
        with self.assertRaisesRegex(gate.exporter.Refused, "outside notation"):
            gate.check()

    def test_mode_change(self):
        self.export()
        (self.mirror / MAP).chmod(0o755)
        commit(self.mirror)
        with self.assertRaisesRegex(gate.exporter.Refused, "non-regular update"):
            gate.check()

    def test_wrong_pin_or_surface(self):
        self.export()
        with patch.object(gate, "SURFACE", "0" * 64), self.assertRaisesRegex(gate.exporter.Refused, "surface mismatch"):
            gate.check()
        with patch.object(gate, "MIRROR_BASE", "0" * 40), self.assertRaisesRegex(gate.exporter.Refused, "pinned full replay"):
            gate.check()


if __name__ == "__main__":
    unittest.main()
