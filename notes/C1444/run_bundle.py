"""Canonical reproducibility runner and --check verifier for C1444 (deformation ceiling & general-q extension)."""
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

import collapse_allq  # noqa: E402  (needs python-flint; see report replay command)
import decode  # noqa: E402
import general_q_check  # noqa: E402
import integrate  # noqa: E402
import tower  # noqa: E402
import verify  # noqa: E402
import verify_strategies  # noqa: E402

TRACKED_INPUTS = [
    "run_bundle.py",
    "code/verify.py",
    "code/verify_strategies.py",
    "code/integrate.py",
    "code/decode.py",
    "code/tower.py",
    "code/general_q_check.py",
    "code/collapse_allq.py",
    "data/ghz_r3.txt",
    "data/ghz_r4.txt",
    "data/ghz_r5.txt",
    "data/ghz_r6.txt",
]

RESULT_FILES = [
    "verify.json",
    "ghz_witnesses.json",
    "integrate.json",
    "decode.json",
    "tower.json",
    "general_q_check.json",
    "collapse_allq.json",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(obj: object) -> bytes:
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode("utf-8")


def generate_all() -> dict[str, bytes]:
    return {
        "verify.json": canonical_json(verify.compute()),
        "ghz_witnesses.json": canonical_json(verify_strategies.compute(ROOT / "data")),
        "integrate.json": canonical_json(integrate.compute()),
        "decode.json": canonical_json(decode.compute()),
        "tower.json": canonical_json(tower.compute()),
        "general_q_check.json": canonical_json(general_q_check.compute()),
        "collapse_allq.json": canonical_json(collapse_allq.compute()),
    }


def write_bundle() -> None:
    res_dir = ROOT / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    manifest_lines: list[str] = []
    for rel in TRACKED_INPUTS:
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

    expected_keys = set(TRACKED_INPUTS) | {f"results/{f}" for f in RESULT_FILES}
    if set(expected_hashes) != expected_keys:
        raise SystemExit(f"manifest key mismatch: {sorted(expected_hashes)} != {sorted(expected_keys)}")

    for rel in TRACKED_INPUTS:
        actual = sha256_bytes((ROOT / rel).read_bytes())
        if actual != expected_hashes[rel]:
            raise SystemExit(f"input hash mismatch for {rel}: {actual} != {expected_hashes[rel]}")

    with tempfile.TemporaryDirectory(prefix="c1444-check-") as tmp:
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

    print("C1444 --check PASSED (all inputs & regenerated certificates match SHA256SUMS)")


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
