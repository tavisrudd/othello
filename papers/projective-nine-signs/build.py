"""Rebuild the paper in an empty directory and check the published PDF."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("mode", choices=("check", "update"))
args = parser.parse_args()
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    shutil.copy("main.tex", root)
    shutil.copy("geometry.tex", root)
    for _ in range(3):
        subprocess.run(["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
                        "main.tex"], cwd=root, check=True)
    log = (root / "main.log").read_text(errors="replace")
    issues = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character:).*$",
                        log, re.MULTILINE)
    if issues:
        raise SystemExit("\n".join(issues))
    pdf = (root / "main.pdf").read_bytes()
    if args.mode == "update":
        Path("main.pdf").write_bytes(pdf)
    elif Path("main.pdf").read_bytes() != pdf:
        raise SystemExit("The rebuilt PDF differs from main.pdf")
    print("main.pdf SHA-256", hashlib.sha256(pdf).hexdigest())

guide = Path("visual_proof")
pages = guide / "pages"
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    shutil.copy(guide / "signs-guide.tex", root)
    for _ in range(2):
        subprocess.run(["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
                        "signs-guide.tex"], cwd=root, check=True)
    log = (root / "signs-guide.log").read_text(errors="replace")
    issues = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character:).*$",
                        log, re.MULTILINE)
    if issues:
        raise SystemExit("\n".join(issues))
    (root / "pages").mkdir()
    subprocess.run(["pdftoppm", "-png", "-r", "180", "signs-guide.pdf", "pages/page"],
                   cwd=root, check=True)
    names = {f"page-{i}.png" for i in range(1, 7)}
    if {f.name for f in (root / "pages").iterdir()} != names:
        raise SystemExit("Expected a cover and five plates")
    if args.mode == "update":
        pages.mkdir(exist_ok=True)
        shutil.copy(root / "signs-guide.pdf", guide)
        for name in sorted(names):
            shutil.copy(root / "pages" / name, pages)
    if {f.name for f in pages.iterdir()} != names:
        raise SystemExit("Wrong set of page images")
    for src in [root / "signs-guide.pdf", *sorted((root / "pages").iterdir())]:
        target = guide / src.relative_to(root)
        if src.read_bytes() != target.read_bytes():
            raise SystemExit(f"Rebuilt file differs from {target}")
    print("Guide and six images verified")
