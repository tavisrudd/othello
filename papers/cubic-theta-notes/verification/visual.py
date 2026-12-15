"""Rebuild the visual companion and its README plates with the pinned tools."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
guide = root / "visual_proof"
pages = guide / "pages"
repo = "https://github.com/tavisrudd/cubic-theta-notes"
parser = argparse.ArgumentParser()
parser.add_argument("--update", action="store_true")
args = parser.parse_args()
os.environ.update(SOURCE_DATE_EPOCH="1767225600", FORCE_SOURCE_DATE="1")

with tempfile.TemporaryDirectory() as tmp:
    pdf = Path(tmp) / "cubic-guide.pdf"
    for _ in range(2):
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             "-file-line-error", f"-output-directory={tmp}", "cubic-guide.tex"],
            cwd=guide, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if result.returncode:
            raise SystemExit(result.stdout[-1500:])
    log = pdf.with_suffix(".log").read_text(errors="replace")
    issues = re.findall(r"^.*(?:Overfull|Missing character|LaTeX Warning|Package .* Warning).*$",
                        log, re.MULTILINE)
    if issues:
        raise SystemExit("\n".join(issues[:10]))
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    count = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE)[1])
    urls = subprocess.check_output(["pdfinfo", "-url", pdf], text=True)
    linked = [int(line.split()[0]) for line in urls.splitlines() if line.endswith(repo)]
    if count != 9 or linked != list(range(1, count + 1)):
        raise SystemExit(f"Expected cover and eight plates, each linked to {repo}.\n{urls}")
    subprocess.run(["pdftoppm", "-png", "-r", "180", pdf, "page"], cwd=tmp, check=True)
    outputs = {guide / pdf.name: pdf}
    images = [f"page-{i}.png" for i in range(1, count + 1)]
    extra = sorted(p.name for p in pages.glob("*.png") if p.name not in images)
    if extra:
        raise SystemExit(f"Unexpected page images: {extra}")
    outputs.update({pages / name: Path(tmp) / name for name in images})
    if args.update:
        pages.mkdir(exist_ok=True)
        for target, source in outputs.items():
            shutil.copyfile(source, target)
    else:
        stale = [target.name for target, source in outputs.items()
                 if not target.is_file() or target.read_bytes() != source.read_bytes()]
        if stale:
            raise SystemExit(f"Run make update-visual. Stale files: {stale}")
        readme = (root / "README.md").read_text()
        embedded = re.findall(r"\[!\[[^\]]+\]\(visual_proof/pages/([^)]+)\)\]"
                              r"\(https://tavisrudd\.github\.io/cubic-theta-notes/"
                              r"visual_proof/cubic-guide\.pdf(#page=\d+)?\)", readme)
        if embedded != [(name, f"#page={i}" if i > 1 else "")
                        for i, name in enumerate(images, 1)]:
            raise SystemExit("Check the README links and plate order.")
    print(f"Visual guide and {len(images)} page images verified.")
