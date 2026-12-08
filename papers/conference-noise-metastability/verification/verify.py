#!/usr/bin/env python3
"""Canonical verification runner for conference-noise-metastability.

Runs all four exact algebraic/symbolic certificate scripts and records their
canonical outputs, script SHA-256 digests, and byte counts into
verification/certificate.json and verification/SHA256SUMS.

Separately runs the two illustrative numerical diagnostics (estimate_constant.py
and explore_order10.py) only when --include-diagnostics is passed; neither
diagnostic is load-bearing for any theorem in the manuscript.

Usage:
  uv run --frozen python verification/verify.py          # regenerate certificate
  uv run --frozen python verification/verify.py --check  # verify in temp dir without mutating tree
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PAPER_ROOT = Path(__file__).resolve().parent.parent
CERT_DIR = PAPER_ROOT / "certificates"
VERIF_DIR = PAPER_ROOT / "verification"
CERT_JSON = VERIF_DIR / "certificate.json"
SUMS_FILE = VERIF_DIR / "SHA256SUMS"

EXACT_SCRIPTS = [
    "check_constants.py",
    "verify_degree.py",
    "verify_graph.py",
    "verify_orbits.py",
]

DIAGNOSTIC_SCRIPTS = [
    "estimate_constant.py",
    "explore_order10.py",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def run_script(script_name: str) -> dict:
    script_path = CERT_DIR / script_name
    raw = script_path.read_bytes()
    env = {**os.environ, "PYTHONHASHSEED": "0"}
    proc = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(CERT_DIR),
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    stdout_lines = proc.stdout.splitlines()
    return {
        "bytes": len(raw),
        "path": f"certificates/{script_name}",
        "sha256": sha256_bytes(raw),
        "stdout_lines": stdout_lines,
        "stdout_sha256": sha256_bytes(proc.stdout.encode("utf-8")),
    }


def build_certificate(include_diagnostics: bool = False) -> dict:
    exact_results = {name: run_script(name) for name in sorted(EXACT_SCRIPTS)}
    diag_meta = {}
    for name in sorted(DIAGNOSTIC_SCRIPTS):
        p = CERT_DIR / name
        raw = p.read_bytes()
        entry = {
            "bytes": len(raw),
            "load_bearing": False,
            "path": f"certificates/{name}",
            "role": "illustrative numerical diagnostic only; no theorem depends on its output",
            "sha256": sha256_bytes(raw),
        }
        if include_diagnostics:
            res = run_script(name)
            entry["stdout_lines"] = res["stdout_lines"]
            entry["stdout_sha256"] = res["stdout_sha256"]
        diag_meta[name] = entry

    return {
        "conventions": {
            "diffusion_generator": "eps * Delta - grad(U) . grad",
            "measure": "quotient Riemannian volume on T^9 = T^10 / S^1 (unnormalized coupling)",
            "order_ten_energy_shift": "U = E + 15, E = -1/2 z^* C z, C^2 = 9 I",
        },
        "diagnostics": diag_meta,
        "exact_certificates": exact_results,
        "paper": "conference-noise-metastability",
        "schema_version": 1,
    }


def canonical_json(obj: dict) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode("utf-8")


def build_sha256sums(cert_bytes: bytes) -> bytes:
    entries = []
    for name in sorted(EXACT_SCRIPTS + DIAGNOSTIC_SCRIPTS):
        p = CERT_DIR / name
        entries.append((sha256_file(p), f"certificates/{name}"))
    entries.append((sha256_file(VERIF_DIR / "verify.py"), "verification/verify.py"))
    entries.append((sha256_bytes(cert_bytes), "verification/certificate.json"))
    entries.sort(key=lambda item: item[1])
    return "".join(f"{digest}  {rel}\n" for digest, rel in entries).encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify conference-noise-metastability certificates.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Regenerate in a temporary directory and verify byte-equality against tracked artifacts.",
    )
    parser.add_argument(
        "--include-diagnostics",
        action="store_true",
        help="Also run non-load-bearing numerical diagnostic scripts (not compared in --check).",
    )
    args = parser.parse_args()

    cert_obj = build_certificate(include_diagnostics=False)
    cert_bytes = canonical_json(cert_obj)
    sums_bytes = build_sha256sums(cert_bytes)

    if args.check:
        with tempfile.TemporaryDirectory(prefix="cnm-verify-") as tmpdir:
            tmp_cert = Path(tmpdir) / "certificate.json"
            tmp_sums = Path(tmpdir) / "SHA256SUMS"
            tmp_cert.write_bytes(cert_bytes)
            tmp_sums.write_bytes(sums_bytes)

            if not CERT_JSON.exists() or not SUMS_FILE.exists():
                print("FAIL: tracked verification/certificate.json or verification/SHA256SUMS missing", file=sys.stderr)
                return 1
            if CERT_JSON.read_bytes() != tmp_cert.read_bytes():
                print("FAIL: verification/certificate.json differs from fresh replay", file=sys.stderr)
                return 1
            if SUMS_FILE.read_bytes() != tmp_sums.read_bytes():
                print("FAIL: verification/SHA256SUMS differs from fresh replay", file=sys.stderr)
                return 1
        print(f"PASS: all {len(EXACT_SCRIPTS)} exact certificates and SHA256SUMS match tracked artifacts.")
    else:
        VERIF_DIR.mkdir(parents=True, exist_ok=True)
        CERT_JSON.write_bytes(cert_bytes)
        SUMS_FILE.write_bytes(sums_bytes)
        print(f"Wrote {CERT_JSON.relative_to(PAPER_ROOT)} and {SUMS_FILE.relative_to(PAPER_ROOT)}.")

    if args.include_diagnostics:
        for name in sorted(DIAGNOSTIC_SCRIPTS):
            res = run_script(name)
            print(f"DIAGNOSTIC PASS ({name}): {len(res['stdout_lines'])} lines, sha256={res['stdout_sha256'][:16]}...")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
