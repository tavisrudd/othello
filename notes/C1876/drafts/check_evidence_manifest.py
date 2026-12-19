#!/usr/bin/env python3
"""Check that a paper prints the SHA-256 of its evidence manifest.

Draft reference. In a paper these checks belong in the script that already reads
the manuscript, never in a file the manifest lists.

    check_evidence_manifest.py ROOT MANIFEST TEX

MANIFEST and the paths it lists are relative to ROOT. It is either in sha256sum
format or a JSON file with a ``files`` list.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

MANUSCRIPT_SUFFIXES = {".tex", ".pdf", ".bib"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entries(manifest: Path) -> list[tuple[str, str]]:
    if manifest.suffix == ".json":
        files = json.loads(manifest.read_text())["files"]
        return [(record["paper_iv_path"], record["sha256"]) for record in files]
    pairs = [line.split(maxsplit=1) for line in manifest.read_text().splitlines() if line]
    return [(name.strip(), value) for value, name in pairs]


def main() -> int:
    root, name, tex = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    manifest = root / name
    absent = []
    listed = entries(manifest)
    for entry, expected in listed:
        if Path(entry).suffix in MANUSCRIPT_SUFFIXES:
            raise SystemExit(f"FAIL: manifest lists a manuscript file: {entry}")
        path = root / entry
        if not path.is_file():
            absent.append(entry)
        elif digest(path) != expected:
            raise SystemExit(f"FAIL: {entry} differs from the manifest")

    printed = re.findall(r"\\texttt\{([0-9a-f]{64})\}", tex.read_text())
    if printed != [digest(manifest)]:
        raise SystemExit(f"FAIL: the paper prints {printed}, not the manifest hash")
    print(f"PASS: {digest(manifest)}; {len(listed)} listed, {len(absent)} absent")
    for entry in absent[:3]:
        print(f"  absent: {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
