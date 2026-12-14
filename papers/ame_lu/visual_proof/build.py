"""Rebuild the visual guide in isolation and install or compare its outputs."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent
PAGES = {f"page-{n}.png" for n in range(1, 8)}  # Cover and six plates


def build(work):
    shutil.copyfile(ROOT / "guide.tex", work / "guide.tex")
    # The Makefile fixes the clock. Omit the path-dependent pdfTeX trailer ID.
    for _ in range(2):
        result = subprocess.run(
            ["pdflatex", "-shell-restricted", "-halt-on-error", "-interaction=nonstopmode",
             "-jobname=guide", r"\pdftrailerid{}\input{guide.tex}"],
            cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, errors="replace",
        )
        if result.returncode:
            raise SystemExit("\n".join(result.stdout.splitlines()[-20:]))
    for line in result.stdout.splitlines():
        if any(word in line for word in ("Warning", "Overfull", "Underfull", "Missing character")):
            print(line)

    (work / "pages").mkdir()
    subprocess.run(["pdftoppm", "-png", "-r", "180", "guide.pdf", "pages/page"],
                   cwd=work, check=True)
    if {p.name for p in (work / "pages").iterdir()} != PAGES:
        raise SystemExit("Expected a cover and six plates in guide.pdf")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        build(work)
        pages = ROOT / "pages"
        if pages.exists():
            extra = {p.name for p in pages.iterdir()} - PAGES
            if extra:
                raise SystemExit(f"Unexpected files in visual_proof/pages: {sorted(extra)}")
        if not args.check:
            pages.mkdir(exist_ok=True)
        outputs = [work / "guide.pdf", *sorted((work / "pages").iterdir())]
        for source in outputs:
            path = source.relative_to(work)
            output = ROOT / path
            if args.check:
                if not output.is_file() or output.read_bytes() != source.read_bytes():
                    raise SystemExit(f"Missing or stale visual_proof/{path}. Run make guide.")
            else:
                shutil.copyfile(source, output)
    action = "Verified" if args.check else "Updated"
    print(f"{action} guide.pdf and seven pages.")


if __name__ == "__main__":
    main()
