"""Build in a clean directory and verify the published PDF byte for byte."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STEM = "sym5_griffiths_exceptional"
EPOCH = "1796342400"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="replace the tracked PDF")
    update = parser.parse_args().update
    with tempfile.TemporaryDirectory() as directory:
        build = Path(directory)
        for path in ROOT.glob("*.tex"):
            shutil.copyfile(path, build / path.name)
        for path in ROOT.glob("*.bib"):
            shutil.copyfile(path, build / path.name)
        if (ROOT / "sections").is_dir():
            shutil.copytree(ROOT / "sections", build / "sections")
        env = dict(os.environ, SOURCE_DATE_EPOCH=EPOCH, FORCE_SOURCE_DATE="1", TZ="UTC")
        subprocess.run(["latexmk", "-xelatex", "-halt-on-error",
                        "-interaction=nonstopmode", STEM + ".tex"], cwd=build, env=env,
                       check=True)
        log = (build / (STEM + ".log")).read_text()
        warnings = [line for line in log.splitlines()
                    if "Overfull" in line or "LaTeX Warning" in line
                    or "undefined references" in line or "multiply defined" in line]
        if warnings:
            raise SystemExit("\n".join(warnings))
        biblog = (build / (STEM + ".blg")).read_text()
        if "Warning--" in biblog or not (build / (STEM + ".bbl")).stat().st_size:
            raise SystemExit("Unresolved bibliography.")
        pdf = build / (STEM + ".pdf")
        target = ROOT / pdf.name
        if update:
            shutil.copyfile(pdf, target)
        elif not target.is_file() or pdf.read_bytes() != target.read_bytes():
            raise SystemExit("Fresh build differs from the tracked PDF.")
        print("PDF SHA-256", hashlib.sha256(pdf.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
