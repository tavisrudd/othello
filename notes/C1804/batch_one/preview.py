# /// script
# dependencies = ["pylatexenc==2.10", "pymupdf", "pypdf", "pygments==2.21.0"]
# ///
"""Run uv run notes/C1804/batch_one/preview.py NEW_DIR and serve NEW_DIR on loopback."""
from html import escape
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(here))
from batch_one.reader import PAPERS, ms


def preview(root):
    root.mkdir(parents=True, exist_ok=False)
    site = root / 'reader-batch'
    site.mkdir()
    summary = ms.PAPERS / 'summary'
    for name in ('site.js', 'site.css', 'assets'):
        (site / name).symlink_to(summary / name)
    links = []
    for alias, (slug, title, guide, *_) in PAPERS.items():
        paper = root / alias
        paper.mkdir()
        (paper / 'visual_proof').mkdir()
        for name in (ms.STEMS.get(alias,'main')+'.pdf', 'visual_proof/pages', 'visual_proof/' + guide):
            (paper / name).symlink_to((ms.PAPERS / alias / name).resolve(strict=True))
        route = f'paper/{slug}/'
        (site / route).mkdir(parents=True)
        shutil.copyfile(summary / route / 'index.html', site / route / 'index.html')
        subprocess.run([sys.executable, here / 'build.py', site, '--batch', alias], check=True)
        links.append(f'<li><a href="{route}read/">{escape(title)} →</a>'
                     f'<a href="{route}proof/">Explore proof</a></li>')
    (site / 'index.html').write_text("""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Interactive Reader · Paper previews</title><link rel="stylesheet" href="site.css">
<style>main{max-width:48rem;margin:10vh auto;padding:1rem}ul{padding:0}
li{display:flex;align-items:baseline;gap:1rem;justify-content:space-between;flex-wrap:wrap;
border-top:1px solid #8886;padding:1.3rem 0}li a:first-child{font-size:1.4rem}</style>
<main><small>LOCAL PREVIEW</small><h1>Interactive Reader</h1><ul>""" +
        ''.join(links) + '</ul></main></html>')


if __name__ == '__main__':
    preview(Path(sys.argv[1]).resolve())
