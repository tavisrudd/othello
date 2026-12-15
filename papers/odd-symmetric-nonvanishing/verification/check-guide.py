"""Build the visual guide in isolation and compare its PDF and all eight PNGs."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

GUIDE = Path(__file__).resolve().parents[1] / "visual_proof"
STEM = "odd_guide"
EPOCH = "1796342400"
PAGES = {f"page-{i}.png" for i in range(1, 9)}


def build_guide(build):
    env = dict(os.environ, SOURCE_DATE_EPOCH=EPOCH, FORCE_SOURCE_DATE="1", TZ="UTC")
    source = GUIDE / (STEM + ".tex")
    shutil.copyfile(source, build / source.name)
    for _ in range(2):
        result = subprocess.run(
            ["pdflatex", "-no-shell-escape", "-halt-on-error",
             "-interaction=nonstopmode", source.name],
            cwd=build, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        if result.returncode:
            raise SystemExit(result.stdout.decode(errors="replace")[-2000:])
    log = (build / (STEM + ".log")).read_text(errors="replace")
    warnings = [line for line in log.splitlines() if any(word in line for word in
                ("Overfull", "Missing character:", "LaTeX Warning:", "LaTeX Font Warning:",
                 "undefined references", "multiply defined", "Rerun to get"))]
    if warnings:
        raise SystemExit("\n".join(warnings))
    pages = build / "pages"
    pages.mkdir()
    subprocess.run(["pdftoppm", "-png", "-r", "180", STEM + ".pdf", "pages/page"],
                   cwd=build, env=env, check=True)
    if {p.name for p in pages.iterdir()} != PAGES:
        raise SystemExit("Expected one cover and seven plates.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="replace the PDF and page images")
    update = parser.parse_args().update
    with tempfile.TemporaryDirectory() as directory:
        build = Path(directory)
        build_guide(build)
        pages = GUIDE / "pages"
        extra = {p.name for p in pages.glob("*.png")} - PAGES
        if extra:
            raise SystemExit("Unexpected page images: " + ", ".join(sorted(extra)))
        if update:
            pages.mkdir(exist_ok=True)
        pdf = Path(STEM + ".pdf")
        for rel in [pdf, *(Path("pages") / name for name in sorted(PAGES))]:
            source, target = build / rel, GUIDE / rel
            if update:
                shutil.copyfile(source, target)
            elif not target.is_file() or source.read_bytes() != target.read_bytes():
                raise SystemExit(f"Missing or changed {rel}. Run make guide to update.")
        print("Guide PDF SHA-256", hashlib.sha256((build / pdf).read_bytes()).hexdigest())
        print("Verified eight page images at 180 dpi.")


if __name__ == "__main__":
    main()
