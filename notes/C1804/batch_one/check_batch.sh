#!/usr/bin/env bash
# From the repository root, pass a fresh directory for a private preview.
set -euo pipefail
root=${1:?usage: bash notes/C1804/batch_one/check_batch.sh NEW_DIRECTORY}
batch=notes/C1804/batch_one
uv run "$batch/check_fragments.py"
uv run "$batch/preview.py" "$root"
uv run papers/scripts/reader_audit.py --site "$root/reader-batch"
python3 - "$root" <<'PY'
import json
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
site = root / 'reader-batch'
readers = re.findall(r'href="(paper/[^"]+/read/)"', (site/'index.html').read_text())
assert readers and len(set(readers)) == len(readers)
for route in readers:
    html = (site/route/'index.html').read_text()
    data = json.loads(re.search(r'<script id="sources" type="application/json">(.*?)</script>', html, re.S)[1])
    nodes, profile = data['nodes'], data['profile']
    ids = set(re.findall(r' id="([^"]+)"', html))
    for key, node in nodes.items():
        assert key in ids, key
        for dep in node['uses'] + node['context'] + node['sources']:
            assert dep in nodes, (key, dep)
    for target in re.findall(r'data-passage href="([^"]+)"', html):
        path, anchor = target.split('#')
        assert path == route and anchor in ids, target
    guide = site/profile['directory']/'visual_proof'
    assert (guide/profile['guidePDF']).is_file(), guide
    for page in profile['guidePages']:
        assert (guide/'pages'/f'page-{page}.png').is_file(), (guide, page)
    for key, step in profile['visuals'].items():
        assert key in nodes and step['alt'] == data['plateCaptions'][step['plate']-1], key
    print(route, len(nodes), 'nodes and', len(profile['visuals']), 'guide links checked')
PY
