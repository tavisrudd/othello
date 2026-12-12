"""Rebuild the manuscript and visual companion with a fixed clock."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "manuscript": Path("sunset-order.tex"),
    "visual": Path("visual_proof/sunset-guide.tex"),
}
PAGES = Path("visual_proof/pages")
PAGE_COUNT = 8  # Cover and seven plates.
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
    if target == "visual":
        run("pdftoppm", "-r", "180", "-png", pdf.name, "page", cwd=temporary)
        pages = sorted(temporary.glob("page-*.png"))
        if len(pages) != PAGE_COUNT:
            raise SystemExit(f"Expected the cover and seven plates, got {len(pages)} pages")
        outputs.update({PAGES / page.name: page for page in pages})
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=(*SOURCES, "all"), default="all", nargs="?")
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()

    os.environ.update(SOURCE_DATE_EPOCH="1797033600", FORCE_SOURCE_DATE="1")
    with tempfile.TemporaryDirectory() as directory:
        outputs = {}
        for target in SOURCES if args.target == "all" else [args.target]:
            outputs.update(build(target, Path(directory)))

        if args.target != "manuscript":
            extra_pages = sorted(path.relative_to(ROOT) for path in (ROOT / PAGES).glob("page-*.png")
                                 if path.relative_to(ROOT) not in outputs)
            if extra_pages:
                raise SystemExit(f"Unexpected visual page {extra_pages[0]}")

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
