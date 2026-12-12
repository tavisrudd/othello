"""Rebuild both manuscripts and their visual guides with a fixed clock."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "monodromy": Path("sunset-monodromy.tex"),
    "congruence": Path("sunset-congruence.tex"),
    "integral": Path("visual_proof/integral-guide.tex"),
    "level": Path("visual_proof/level-guide.tex"),
}
PAGE_COUNTS = {"integral": 10, "level": 8}
TEX_WARNING = re.compile(
    r"^(Overfull|Underfull|LaTeX Warning|Package .* Warning|LaTeX Font Warning|Missing character)"
)


def run(*command, cwd):
    result = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    if result.returncode:
        raise SystemExit(result.stdout[-1600:])


def build(target, temporary):
    source = SOURCES[target]
    for _ in range(3):
        run("pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", f"-output-directory={temporary}", source.name,
            cwd=(ROOT / source).parent)
    log = (temporary / source.with_suffix(".log").name).read_text(errors="replace")
    warnings = [line for line in log.splitlines() if TEX_WARNING.search(line)]
    if warnings:
        raise SystemExit("\n".join(warnings[:8]))

    pdf = source.with_suffix(".pdf")
    outputs = {pdf: temporary / pdf.name}
    if target in PAGE_COUNTS:
        run("pdftoppm", "-r", "180", "-png", pdf.name, "page", cwd=temporary)
        pages = sorted(temporary.glob("page-*.png"))
        if len(pages) != PAGE_COUNTS[target]:
            raise SystemExit(f"Expected {PAGE_COUNTS[target]} pages in {target}, got {len(pages)} pages")
        for page in pages:
            number = int(page.stem.split("-")[-1])
            outputs[source.parent / f"{target}-pages" / f"page-{number}.png"] = page
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=("manuscript", "visual", "all"), default="all", nargs="?")
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()

    os.environ.update(SOURCE_DATE_EPOCH="1797033600", FORCE_SOURCE_DATE="1",
                      LC_ALL="C", TZ="UTC")
    with tempfile.TemporaryDirectory() as directory:
        outputs = {}
        for target in SOURCES:
            visual = target in PAGE_COUNTS
            if args.target != "all" and visual != (args.target == "visual"):
                continue
            work = Path(directory) / target
            work.mkdir()
            outputs.update(build(target, work))
            if visual:
                pages = ROOT / SOURCES[target].parent / f"{target}-pages"
                for page in pages.glob("page-*.png"):
                    if page.relative_to(ROOT) not in outputs:
                        raise SystemExit(f"Unexpected page {page.name} in {target}")

        for path, fresh in outputs.items():
            destination = ROOT / path
            if args.update:
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(fresh, destination)
            elif not destination.is_file() or destination.read_bytes() != fresh.read_bytes():
                raise SystemExit(f"Missing or stale {path}")
        print("Updated" if args.update else "Reproduced", len(outputs), "files")


if __name__ == "__main__":
    main()
