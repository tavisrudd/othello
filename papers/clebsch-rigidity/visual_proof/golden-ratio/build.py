"""Build the visual guide in a temporary directory using the paper's Nix shell."""

import argparse
import filecmp
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
SOURCES = ("guide.tex", "cover.tex", "plane.tex", *(f"gold{i}.tex" for i in range(4)))
PAGES = {f"page-{i}.png" for i in range(1, 8)}
OUTPUTS = ("guide.pdf", *(f"pages/{name}" for name in sorted(PAGES)))


def build(work):
    for name in SOURCES:
        shutil.copyfile(ROOT / name, work / name)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1797033600", FORCE_SOURCE_DATE="1",
               TZ="UTC", LC_ALL="C")
    for _ in range(2):
        result = subprocess.run(
            ["pdflatex", "-halt-on-error", "-interaction=nonstopmode", "guide.tex"],
            cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        if result.returncode:
            raise SystemExit("\n".join(result.stdout.splitlines()[-18:]))
    log = (work / "guide.log").read_text(errors="replace")
    problems = [line for line in log.splitlines()
                if line.startswith(("Overfull", "Missing character", "LaTeX Warning",
                                    "LaTeX Font Warning", "Package hyperref Warning"))]
    if problems:
        raise SystemExit("\n".join(problems[:18]))
    (work / "pages").mkdir()
    subprocess.run(["pdftoppm", "-png", "-r", "180", "guide.pdf", "pages/page"],
                   cwd=work, env=env, check=True)
    if {p.name for p in (work / "pages").iterdir()} != PAGES:
        raise SystemExit("Expected seven rendered pages")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "update"))
    args = parser.parse_args()
    with TemporaryDirectory(prefix="clebsch-golden-ratio-") as directory:
        work = Path(directory)
        build(work)
        pages = ROOT / "pages"
        actual = {p.name for p in pages.iterdir()} if pages.is_dir() else set()
        if args.mode == "update":
            pages.mkdir(exist_ok=True)
            for name in actual - PAGES:
                path = pages / name
                if path.match("page-*.png"):
                    path.unlink()
            for name in OUTPUTS:
                shutil.copyfile(work / name, ROOT / name)
            actual = {p.name for p in pages.iterdir()}
        stale = [name for name in OUTPUTS if not (ROOT / name).is_file()
                 or not filecmp.cmp(work / name, ROOT / name, shallow=False)]
        if stale or actual != PAGES:
            raise SystemExit(f"Stale files: {stale}. Page set difference: {sorted(actual ^ PAGES)}")
    print("Verified guide.pdf and all seven 180 dpi PNG pages.")


if __name__ == "__main__":
    main()
