"""Canonical reproducibility runner and --check verifier for theta reconstruction."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
import tempfile
from typing import Callable

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))

import a5_fricke_overlap_theorems  # noqa: E402
import doors_1_to_4  # noqa: E402
import geometry  # noqa: E402
import level10_hafnian_and_canonical  # noqa: E402
import level1_modular_global  # noqa: E402
import level20_fricke_r10_duality  # noqa: E402
import level2_five_adic_descent  # noqa: E402
import level3_toroidal_chart  # noqa: E402
import lift  # noqa: E402
import modular_parameter  # noqa: E402
import phase_audit  # noqa: E402
import portfolio_bridges_resolvent_theta_lattice  # noqa: E402
import r10_nodal_stratification  # noqa: E402
import segre_marked_chart_theorem  # noqa: E402
import segre_r10_voronoi_chart  # noqa: E402
import theta  # noqa: E402

RESULT_FILES = [
    "theta.json",
    "phase_audit.json",
    "geometry.json",
    "lift.json",
    "modular_parameter.json",
    "level1_modular_global.json",
    "level2_five_adic_descent.json",
    "level3_toroidal_chart.json",
    "doors_1_to_4.json",
    "r10_nodal_stratification.json",
    "segre_r10_voronoi_chart.json",
    "level10_hafnian_and_canonical.json",
    "level20_fricke_r10_duality.json",
    "segre_marked_chart_theorem.json",
    "a5_fricke_overlap_theorems.json",
    "portfolio_bridges_resolvent_theta_lattice.json",
]

TRACKED_CODE = [
    "run_bundle.py",
    "code/theta.py",
    "code/phase_audit.py",
    "code/geometry.py",
    "code/lift.py",
    "code/modular_parameter.py",
    "code/level1_modular_global.py",
    "code/level2_five_adic_descent.py",
    "code/level3_toroidal_chart.py",
    "code/doors_1_to_4.py",
    "code/r10_nodal_stratification.py",
    "code/segre_r10_voronoi_chart.py",
    "code/level10_hafnian_and_canonical.py",
    "code/level20_fricke_r10_duality.py",
    "code/segre_marked_chart_theorem.py",
    "code/a5_fricke_overlap_theorems.py",
    "code/portfolio_bridges_resolvent_theta_lattice.py",
]


def generate_all() -> dict[str, bytes]:
    theta_data = theta.compute()
    mod_data = modular_parameter.compute()
    return {
        "theta.json": canonical_json(theta_data),
        "phase_audit.json": canonical_json(phase_audit.compute()),
        "geometry.json": canonical_json(geometry.compute()),
        "lift.json": canonical_json(lift.compute()),
        "modular_parameter.json": canonical_json(mod_data),
        "level1_modular_global.json": canonical_json(level1_modular_global.compute(theta_data)),
        "level2_five_adic_descent.json": canonical_json(level2_five_adic_descent.compute(mod_data)),
        "level3_toroidal_chart.json": canonical_json(level3_toroidal_chart.compute()),
        "doors_1_to_4.json": canonical_json(doors_1_to_4.compute()),
        "r10_nodal_stratification.json": canonical_json(r10_nodal_stratification.compute()),
        "segre_r10_voronoi_chart.json": canonical_json(segre_r10_voronoi_chart.compute()),
        "level10_hafnian_and_canonical.json": canonical_json(level10_hafnian_and_canonical.compute()),
        "level20_fricke_r10_duality.json": canonical_json(level20_fricke_r10_duality.compute()),
        "segre_marked_chart_theorem.json": canonical_json(segre_marked_chart_theorem.compute()),
        "a5_fricke_overlap_theorems.json": canonical_json(a5_fricke_overlap_theorems.compute()),
        "portfolio_bridges_resolvent_theta_lattice.json": canonical_json(
            portfolio_bridges_resolvent_theta_lattice.compute()
        ),
    }


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(obj: object) -> bytes:
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode("utf-8")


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
        out_path = res_dir / fname
        out_path.write_bytes(payload)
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

    with tempfile.TemporaryDirectory(prefix="theta-check-") as tmp:
        tmp_dir = Path(tmp)
        generated = generate_all()
        for fname in RESULT_FILES:
            payload = generated[fname]
            tmp_file = tmp_dir / fname
            tmp_file.write_bytes(payload)
            rel = f"results/{fname}"
            tracked = (ROOT / rel).read_bytes()
            if payload != tracked:
                raise SystemExit(f"regenerated {rel} differs from tracked file")
            actual = sha256_bytes(payload)
            if actual != expected_hashes[rel]:
                raise SystemExit(f"result hash mismatch for {rel}: {actual} != {expected_hashes[rel]}")
            print(f"OK {rel} ({len(payload)} bytes, sha256={actual[:12]}...)")

    print("Theta --check PASSED (all code & regenerated certificates match SHA256SUMS)")


def main() -> None:
    if not __debug__:
        raise RuntimeError("assertions required")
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
