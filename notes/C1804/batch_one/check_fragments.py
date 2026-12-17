# /// script
# dependencies = ["pymupdf>=1.25"]
# ///
"""Exercise the three pre-integration fragments using the portfolio KaTeX bundle."""
from html import unescape
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from manuscripts import PAPERS, PAPERS_IN_BATCH, article

CHECK = r"""
<script>
window.onload=()=>{
  const paper=document.querySelector('article');
  renderMathInElement(paper,{throwOnError:false,strict:false});
  const errors=Array.from(paper.querySelectorAll('.katex-error'),e=>e.title.slice(0,150));
  for(const img of paper.querySelectorAll('img'))if(!img.naturalWidth)errors.push('image');
  for(const link of paper.querySelectorAll('a[href^="#"]'))
    if(!document.getElementById(link.hash.slice(1)))errors.push(link.hash);
  const count=paper.querySelectorAll('.katex').length;
  if(!count)errors.push('no math rendered');
  document.body.textContent=JSON.stringify({count,errors});
};
</script>"""


def check(alias):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "dist").symlink_to(PAPERS / 'summary/assets/package/dist', target_is_directory=True)
        page = root / 'index.html'
        page.write_text("""<!doctype html><meta charset="utf-8">
<link rel="stylesheet" href="dist/katex.min.css">
<script src="dist/katex.min.js"></script><script src="dist/contrib/auto-render.min.js"></script>
<article>""" + article(alias) + '</article>' + CHECK)
        result = subprocess.run(['chromium','--headless','--disable-gpu','--disable-background-networking',
                                 '--no-first-run','--host-resolver-rules=MAP * ~NOTFOUND',
                                 '--user-data-dir='+str(root/'profile'),'--dump-dom',page.as_uri()],
                                capture_output=True,text=True,timeout=45,check=True)
        body = re.search(r'<body>(.*?)</body>',result.stdout,re.S)
        if not body or not body[1].startswith('{'):
            raise ValueError(f'{alias} fragment test incomplete')
        return json.loads(unescape(body[1]))


if __name__ == '__main__':
    failed = False
    for alias in PAPERS_IN_BATCH:
        result = check(alias)
        print(alias, result['count'], 'math expressions,',len(result['errors']),'errors',result['errors'][:2])
        failed |= bool(result['errors'])
    raise SystemExit(int(failed))
