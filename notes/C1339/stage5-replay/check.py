"""Validate the tracked C1339 SHA-256 manifests against the worktree."""
import hashlib
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
BUNDLE = Path("notes/C1339")
ROW = re.compile(r"([0-9a-f]{64}) [ *](.+)")


def main():
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", str(BUNDLE)], cwd=ROOT
    ).decode().split("\0")
    manifests = [
        Path(path) for path in paths
        if Path(path).name.startswith("SHA256") or Path(path).suffix == ".sha256"
    ]
    if not manifests:
        raise SystemExit("No tracked manifests")
    entries = 0
    failed = False
    for manifest in manifests:
        rows = (ROOT / manifest).read_text().splitlines()
        if not rows:
            raise SystemExit(f"Empty manifest: {manifest}")
        for row in rows:
            match = ROW.fullmatch(row)
            if match is None:
                raise SystemExit(f"Malformed manifest entry in {manifest}: {row!r}")
            expected, name = match.groups()
            relative = Path(name)
            if relative.is_absolute():
                raise SystemExit(f"Invalid manifest path in {manifest}: {name}")
            # The root-relative manifests spell out notes/ and papers/ paths.
            parent = ROOT if relative.parts[0] in {"notes", "papers"} else ROOT / manifest.parent
            path = (parent / relative).resolve()
            if not path.is_relative_to(ROOT):
                raise SystemExit(f"Path leaves repository in {manifest}: {name}")
            entries += 1
            if path.is_file():
                with path.open("rb") as source:
                    if hashlib.file_digest(source, "sha256").hexdigest() == expected:
                        continue
            failed = True
            print(f"{manifest}: missing file or digest mismatch: {path.relative_to(ROOT)}")
    if failed:
        return 1
    print(f"PASS: {len(manifests)} manifests, {entries} SHA-256 entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
