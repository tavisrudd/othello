# /// script
# dependencies = ["pymupdf"]
# ///
"""Build a private figure preview under an existing local portfolio preview root."""
from pathlib import Path
import argparse
import re
from barrier_preflight import inspect, snapshot

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('preview_root',type=Path)
root = parser.parse_args().preview_root.resolve()
if not root.is_relative_to('/tmp') or not (root/'math-papers-summary/site.css').is_file():
    parser.error('Expected a temporary local web root containing math-papers-summary/')
files = snapshot()
inventory = inspect(files)
if inventory['errors']:
    raise SystemExit(inventory['errors'][:4])
pages = {x['label']:x['page'] for x in inventory['landmarks'] if 'label' in x}
pages['sec:skewness'] = next(x['page'] for x in inventory['landmarks']
                             if x['kind']=='section' and x['title'].endswith(' What skewness measures'))
html = re.sub(r'@page\(([^)]+)\)',lambda m:str(pages[m[1]]),(here/'barrier.html').read_text())
if files != snapshot():
    raise SystemExit('Draft changed during inspection')
dest = root/'barrier-preview'
dest.mkdir(exist_ok=True)
for asset in ['barrier.js','barrier_saddles.js','barrier.css']:
    (dest/asset).write_bytes((here/asset).read_bytes())
(dest/'main.pdf').write_bytes(files['main.pdf'])
(dest/'index.html').write_text(html)
print('Private snapshot',dest)
