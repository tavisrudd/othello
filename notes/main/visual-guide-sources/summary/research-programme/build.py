"""Typeset the guide in isolation and verify the linked page images."""
from pathlib import Path
import argparse
import re
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=("check", "update"))
args = parser.parse_args()
footers = [
    ("math-papers-summary",),
    ("clebsch-rigidity",),
    ("conference-noise-metastability",),
    ("skewness-k3",),
    ("cubic-stabilization-m1", "cubic-stabilization-irrationality"),
    ("sym5-griffiths-density",),
    ("compositional-recovery",),
    ("ergodis",),
    ("ergodis",),
]
count = len(footers)
with tempfile.TemporaryDirectory() as work:
    tmp = Path(work)
    for _ in range(2):
        res = subprocess.run(["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
                              f"-output-directory={tmp}", "-jobname=guide", "introduction.tex"],
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if res.returncode:
            raise SystemExit(res.stdout[-1500:])
    issues = re.findall(r"^.*(?:Overfull|Missing character|LaTeX Warning|Package .* Warning).*$",
                        (tmp / "guide.log").read_text(errors="replace"), re.M)
    if issues:
        raise SystemExit("\n".join(issues[:10]))
    pdf = tmp / "guide.pdf"
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    links = subprocess.check_output(["pdfinfo", "-url", pdf], text=True)
    if not re.search(rf"^Pages:\s+{count}$", info, re.M):
        raise SystemExit("Unexpected page count")
    targets = {(int(cols[0]), cols[-1]) for row in links.splitlines()
               if (cols := row.split()) and cols[0].isdigit()}
    text = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
    for page, repos in enumerate(footers, 1):
        footer = text.split("\f")[page - 1].strip().splitlines()[-1]
        for slug in repos:
            url = f"github.com/tavisrudd/{slug}"
            if url not in footer or (page, "https://" + url) not in targets:
                raise SystemExit(f"Missing footer or link on page {page}: {url}")
        if (page, "https://github.com/tavisrudd/math-papers-summary") not in targets:
            raise SystemExit(f"Missing portfolio link on page {page}")
    subprocess.run(["pdftoppm", "-r", "180", "-png", pdf, tmp / "page"], check=True)
    pages = Path("pages")
    expected = [pages / f"page-{n}.png" for n in range(1, count + 1)]
    if set(pages.glob("*.png")) - set(expected):
        raise SystemExit("Unexpected page images")
    files = [Path("guide.pdf"), *expected]
    if args.action == "update":
        pages.mkdir(exist_ok=True)
        for target in files:
            shutil.copyfile(tmp / target.name, target)
    else:
        stale = [str(p) for p in files if not p.is_file() or p.read_bytes() != (tmp / p.name).read_bytes()]
        if stale:
            raise SystemExit(f"Run make update here. Stale files: {stale}")
    print(f"Visual guide and {count} pages verified.")
