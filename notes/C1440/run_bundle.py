"""Canonical reproducibility runner and --check verifier for C1440 (residue code lifting)."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))

import edge_codes  # noqa: E402
import lift  # noqa: E402
import paley  # noqa: E402
import sublines  # noqa: E402

TRACKED_CODE = [
    "run_bundle.py",
    "code/modular.py",
    "code/field.py",
    "code/edge_codes.py",
    "code/paley.py",
    "code/sublines.py",
    "code/lift.py",
]

RESULT_FILES = [
    "edge_codes.json",
    "paley.json",
    "sublines.json",
    "flag_lift.json",
    "local_tight_lifts.json",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(obj: object) -> bytes:
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode("utf-8")


def generate_all() -> dict[str, bytes]:
    paley_data = paley.compute()
    return {
        "edge_codes.json": canonical_json(edge_codes.compute()),
        "paley.json": canonical_json(paley_data),
        "sublines.json": canonical_json(sublines.compute(paley_data)),
        "flag_lift.json": canonical_json(lift.compute_flag_lift()),
        "local_tight_lifts.json": canonical_json(lift.compute_local_tight_lifts()),
    }


def write_bundle() -> None:
    res_dir = ROOT / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    manifest_lines: list[str] = []
    for rel in TRACKED_CODE:
        p = ROOT / rel
        manifest_lines.append(f"{sha256_bytes(p.read_bytes())}  {rel}")
    generated = generate_all()
    for fname in RESULT_FILES:
        payload = generated[fname]
        (res_dir / fname).write_bytes(payload)
        manifest_lines.append(f"{sha256_bytes(payload)}  results/{fname}")
        print(f"wrote results/{fname} ({len(payload)} bytes)")
    manifest = "\n".join(sorted(manifest_lines, key=lambda line: line.split("  ", 1)[1])) + "\n"
    (ROOT / "SHA256SUMS").write_text(manifest, encoding="utf-8")
    print("wrote SHA256SUMS")


def check_bundle() -> None:
    manifest_path = ROOT / "SHA256SUMS"
    if not manifest_path.exists():
        raise SystemExit(f"missing manifest: {manifest_path}")
    expected_hashes: dict[str, str] = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        expected_hashes[rel] = digest

    expected_keys = set(TRACKED_CODE) | {f"results/{f}" for f in RESULT_FILES}
    if set(expected_hashes) != expected_keys:
        raise SystemExit(f"manifest key mismatch: {sorted(expected_hashes)} != {sorted(expected_keys)}")

    for rel in TRACKED_CODE:
        actual = sha256_bytes((ROOT / rel).read_bytes())
        if actual != expected_hashes[rel]:
            raise SystemExit(f"code hash mismatch for {rel}: {actual} != {expected_hashes[rel]}")

    with tempfile.TemporaryDirectory(prefix="c1440-check-") as tmp:
        tmp_dir = Path(tmp)
        generated = generate_all()
        for fname in RESULT_FILES:
            payload = generated[fname]
            (tmp_dir / fname).write_bytes(payload)
            rel = f"results/{fname}"
            tracked = (ROOT / rel).read_bytes()
            if payload != tracked:
                raise SystemExit(f"regenerated {rel} differs from tracked file")
            actual = sha256_bytes(payload)
            if actual != expected_hashes[rel]:
                raise SystemExit(f"result hash mismatch for {rel}: {actual} != {expected_hashes[rel]}")
            print(f"OK {rel} ({len(payload)} bytes, sha256={actual[:12]}...)")

    print("C1440 --check PASSED (all code & regenerated certificates match SHA256SUMS)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="Regenerate results/ and SHA256SUMS")
    group.add_argument("--check", action="store_true", help="Verify tracked results/ and SHA256SUMS in tempdir")
    args = parser.parse_args()
    if args.write:
        write_bundle()
    else:
        check_bundle()


if __name__ == "__main__":
    main()
