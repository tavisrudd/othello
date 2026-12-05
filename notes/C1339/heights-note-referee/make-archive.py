#!/usr/bin/env python3
"""Create a byte-reproducible computational referee packet and its digest."""
import gzip
import hashlib
import io
import tarfile
from pathlib import Path

PAPER = Path(__file__).resolve().parent.parent.parent
VERIFY = PAPER / "verification"
NAME = "sym5-fano-heights-computation-v2.tar.gz"
OUTPUT = VERIFY / "referee" / NAME
DIGEST = VERIFY / "referee" / (NAME + ".sha256")
PREFIX = "sym5-fano-heights-computation-v2"


def main():
    paths = [PAPER / name for name in ("sym5_fano_heights.tex", "refs.bib",
                                      "formal-annotations.tex", "Makefile",
                                      "flake.nix", "flake.lock")]
    paths.extend((PAPER / "sections").glob("*.tex"))
    paths.extend(p for p in VERIFY.rglob("*") if p.is_file()
                 and "__pycache__" not in p.parts
                 and not (p.parent == OUTPUT.parent and
                          (p.name.endswith(".tar.gz") or p.name.endswith(".tar.gz.sha256")))
                 and not p.name.endswith(".pyc"))
    entries = {p.relative_to(PAPER).as_posix(): p.read_bytes() for p in paths}
    if "MANIFEST.sha256" in entries:
        raise ValueError("reserved manifest name")
    manifest = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                       for name, data in sorted(entries.items()))
    entries["MANIFEST.sha256"] = manifest.encode()
    with OUTPUT.open("wb") as dest, gzip.GzipFile(fileobj=dest, mode="wb", filename="", mtime=0) as zipped:
        with tarfile.open(fileobj=zipped, mode="w", format=tarfile.PAX_FORMAT) as archive:
            for name, data in sorted(entries.items()):
                info = tarfile.TarInfo(f"{PREFIX}/{name}")
                info.size, info.mode, info.mtime = len(data), 0o644, 0
                info.uid = info.gid = 0
                info.uname = info.gname = ""
                archive.addfile(info, io.BytesIO(data))
    digest = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    DIGEST.write_text(f"{digest}  {NAME}\n")
    print(f"{len(entries) - 1} files; {digest}  {NAME}")


if __name__ == "__main__":
    main()
