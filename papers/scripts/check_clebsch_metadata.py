#!/usr/bin/env python3
"""Check a notation-only clebsch-rigidity mirror update against the last pinned replay.

This private check proves export identity and carries forward prior evidence.
It neither runs the full verifier nor certifies the mathematical meaning of a map.
There is deliberately no command-line override for the trusted baseline.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from guide_symbols import unique

spec = importlib.util.spec_from_file_location("export_paper_repos", Path(__file__).with_name("export-paper-repos.py"))
exporter = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = exporter
spec.loader.exec_module(exporter)

NAME = "clebsch-rigidity"
SOURCE = f"papers/{NAME}"
MIRROR = Path.home() / "src/math-papers" / NAME
# Both full replays are recorded in notes/C1822/review.org. Refresh together only
# after a new full guarded authority and mirror replay has been reviewed.
AUTHORITY_BASE = "b2285faee7c01832074047e02d77fb4a81d35a37"
MIRROR_BASE = "c69af1defcfa750f2b41cebf12ef2a5938949b39"
TAG = "v0.11.6"
SURFACE = "5428aabb7b4b80d04e9fd5321d3181cb692389da40a29b5f9c6ccf7e38bcea86"
MAPS = {"notation/symbols.tex", "visual_proof/notation.json"}
GENERATED = {"PROVENANCE.md", "export-manifest.json"}
OUTPUT = "verification/verify-release-output.json"
SLUG = "reconstructing-the-clebsch-code-from-its-deep-hole-syndrome-locus"


def require(condition, message):
    if not condition:
        raise exporter.Refused(message)


def git(root, *args):
    return exporter.repository_git(root, "--no-replace-objects", *args)


def snapshot(root, *paths):
    require(Path(git(root, "rev-parse", "--show-toplevel").decode().strip()) == root.resolve(),
            f"not a Git root: {root}")
    dirty = git(root, "status", "--porcelain=v1", "--untracked-files=all", "--", *paths)
    require(not dirty, f"dirty inputs in {root}: {dirty[:180]!r}")
    return git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()


def tree(root, ref):
    result = {}
    for rec in git(root, "ls-tree", "-rz", ref).split(b"\0"):
        if rec:
            header, path = rec.split(b"\t", 1)
            result[path.decode()] = header
    return result


def delta(root, base, head, source=False):
    git(root, "merge-base", "--is-ancestor", base, head)
    suffix = ":" + SOURCE if source else ""
    old, new = tree(root, base + suffix), tree(root, head + suffix)
    changed = {k for k in old.keys() | new.keys() if old.get(k) != new.get(k)}
    extra = changed - MAPS - (set() if source else GENERATED)
    require(not extra, f"outside notation scope in {root}: {sorted(extra)[:5]}")
    for path in changed:
        require(new.get(path, b"").startswith(b"100644 blob "), f"deleted or non-regular update: {path}")
    # Status alone can miss assume-unchanged files, filters and mode changes.
    folder = root / SOURCE if source else root
    for path, header in new.items():
        file = folder / path
        require(file.is_file() and not file.is_symlink() and file.resolve() == file.absolute(),
                f"missing or redirected input: {path}")
        data = file.read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        mode = "100755" if file.stat().st_mode & 0o100 else "100644"
        require(header == f"{mode} blob {blob}".encode(),
                f"worktree differs from commit: {file}")
    return changed


def check_identity(root):
    manifest = json.loads((root / "verification/trust_manifest.json").read_bytes())
    receipt = (root / OUTPUT).read_bytes()
    output = manifest["verify_all"].pop("output")
    require(output == {"path": OUTPUT, "repository": "paper", "sha256": exporter.sha256(receipt)},
            "release output hash mismatch")
    # Same projection as verification/verify_release.py, without importing paper code.
    digest = exporter.sha256(json.dumps(manifest, separators=(",", ":"), sort_keys=True).encode())
    require(digest == SURFACE, "canonical release surface mismatch")
    checks = [{"id": row["id"], "status": "passed"} for row in manifest["verify_all"]["checks"]]
    report = json.loads(receipt)
    require(len(checks) == report["check_count"] == 27 and report["status"] == "passed"
            and report["checks"] == checks, "missing or failed release checks")
    files = {
        "checker_outputs": "verification/checker_outputs.json",
        "companion_manuscript": "clebsch_rigidity_computational_companion.tex",
        "companion_pdf": "clebsch_rigidity_computational_companion.pdf",
        "companion_trust": "verification/computational_companion_trust.json",
        "formal_companion": "FORMAL_COMPANION.json",
        "manuscript_pdf": "clebsch_rigidity.pdf",
        "manuscript": "clebsch_rigidity.tex",
        "statement_identity": "verification/statement_identity.json",
    }
    inputs = {k + "_sha256": exporter.sha256((root / path).read_bytes()) for k, path in files.items()}
    require(report["inputs"] == dict(inputs, release_surface_sha256=digest), "release input hashes differ")


def fixed_manifest_fields(manifest):
    # All repository identities, release policies, exclusions and non-map rows
    # must survive even if the current exporter or registry has changed.
    payload = dict(manifest)
    del payload["content_sha256"]
    payload["files"] = [item for item in manifest["files"] if item["path"] not in MAPS | GENERATED]
    return payload


def check_map(path):
    raw = path.read_text(encoding="utf-8")
    if path.suffix == ".tex":
        require(re.search(r"(?m)^\\ReaderSymbol\{", raw), f"missing notation in {path.name}")
        return
    data = json.loads(raw, object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == {"slug", "titles", "plates"}
            and data["slug"] == SLUG, "wrong guide or unsupported metadata")
    titles, plates = data["titles"], data["plates"]
    require(isinstance(titles, list) and titles and all(isinstance(t, str) and t.strip() for t in titles)
            and isinstance(plates, dict) and plates, "missing guide titles or plates")
    for scope, entries in plates.items():
        require(re.fullmatch(r"[1-9]\d*(?:\.[12](?:\.[1-9]\d*)?)?", scope)
                and int(scope.split(".")[0]) <= len(titles) and isinstance(entries, dict),
                f"invalid guide scope {scope}")
        for form, target in entries.items():
            if isinstance(target, dict) and set(target) == {"title", "meaning"}:
                target = list(target.values())
            require(form.strip() and isinstance(target, list) and len(target) == 2
                    and all(isinstance(s, str) and s.strip() for s in target),
                    f"invalid guide binding in {scope}")


def check():
    root = exporter.REPO_ROOT
    source = snapshot(root, SOURCE)
    mirror = snapshot(MIRROR)
    require(git(MIRROR, "rev-parse", f"refs/tags/{TAG}^{{commit}}").decode().strip() == MIRROR_BASE,
            f"{TAG} differs from the pinned full replay")
    maps = delta(root, AUTHORITY_BASE, source, source=True)
    require(maps, "no notation delta from the verified release")
    changes = delta(MIRROR, MIRROR_BASE, mirror)
    require(changes == maps | GENERATED, f"unexpected mirror delta: {sorted(changes)}")
    # Recompute the two generated files, including provenance and the per-file
    # source object IDs. A self-consistent hand-edited manifest is insufficient.
    with TemporaryDirectory(dir=Path.home() / ".cache", prefix="clebsch-notation-") as tmp:
        candidate = Path(tmp) / NAME
        exporter.materialize_repository(source, NAME, candidate)
        # The exporter's filesystem check expects its own exact chmod values.
        # Apply it to the generated tree and compare Git modes on the checkout.
        expected = exporter.verify_materialized_tree(candidate)
        baseline = json.loads(git(MIRROR, "show", MIRROR_BASE + ":export-manifest.json"))
        require(fixed_manifest_fields(expected) == fixed_manifest_fields(baseline),
                "non-notation export manifest fields changed")
        items = {row["path"]: row["mode"] for row in expected["files"]}
        items["export-manifest.json"] = "100644"
        require(items.keys() == tree(MIRROR, mirror).keys(), "unexpected paths in mirror")
        for rel, mode in items.items():
            file = MIRROR / rel
            require(bool(file.stat().st_mode & 0o100) == (mode == "100755")
                    and (candidate / rel).read_bytes() == file.read_bytes(),
                    f"mirror differs from committed export: {rel}")
        for rel in maps:
            check_map(candidate / rel)
        check_identity(candidate)
    require((snapshot(root, SOURCE), snapshot(MIRROR)) == (source, mirror), "HEAD changed during check")
    return {"authority": source, "mirror": mirror, "baseline": MIRROR_BASE, "tag": TAG,
            "scope": "notation-only", "changed": sorted(changes), "release_surface_sha256": SURFACE,
            "full_replay": False, "checks_carried_forward": 27}


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        report = check()
    except (exporter.Refused, OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Notation-only check refused: {error}\n"
                 "Resolve export or cleanliness mismatches first. For other changes run the full guarded "
                 "release check in papers/clebsch-rigidity/verification/README.md.")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
