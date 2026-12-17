"""Render the portfolio in isolation and check or install the public files."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
root = here.parents[2] / 'papers/summary'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--install', action='store_true', help='write changed site files to papers/summary')
args = parser.parse_args()
fixed = ['index.html', 'docs/index.html', 'site.css', 'site.js', 'absence.js', 'repair.js', 'clocks.js']
sections = ['discover', 'papers', 'investigate', 'explore', 'visual-guides', 'ergodis', 'paper', 'subject']

with tempfile.TemporaryDirectory() as work:
    site = Path(work) / 'math-papers-summary'
    shutil.copytree(root/'assets', site/'assets')
    subprocess.run([sys.executable, '-B', here/'build.py', site], check=True)
    reader = here.parents[1]/'C1804/build.py'
    for flags in ([], ['--m1'], ['--recovery'], ['--ame'], ['--chordal'], ['--rigidity'], ['--barrier'], ['--skewness'], ['--cycle']):
        subprocess.run(['uv', 'run', '--no-project', reader, site, *flags], check=True)
    subprocess.run([sys.executable, '-B', here/'check.py', site], check=True)
    files = [Path(name) for name in fixed]
    for section in sections:
        files.extend(p.relative_to(site) for p in sorted((site/section).rglob('index.html')))
    for folder in ('read', 'proof'):
        files.extend(p.relative_to(site) for p in sorted((site/'paper').glob('*/'+folder+'/*'))
                     if p.suffix in {'.css', '.js', '.svg'} or p.match('ame-*.png'))
    # A new slug must not silently leave an old paper or subject behind.
    stale = {p.relative_to(root) for s in sections for p in (root/s).rglob('index.html')} - set(files)
    if stale:
        raise SystemExit(f'Review obsolete routes: {sorted(stale)[:5]}')
    changes = []
    for rel in files:
        source, dest = site/rel, root/rel
        if source.resolve() != source or dest.resolve() != dest:
            raise SystemExit(f'Unexpected symlink: {rel}')
        data = source.read_bytes()
        if any(token in data for token in (b'/home/', b'/tmp/', b'127.0.0.1', b'localhost', b'file://', b'notes/C')):
            raise SystemExit(f'Private reference: {rel}')
        if not dest.is_file() or data != dest.read_bytes():
            changes.append(rel)
    if changes and not args.install:
        raise SystemExit(f'{len(changes)} stale files, starting with {changes[:3]}')
    for rel in changes:
        (root/rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(site/rel, root/rel)
    print(f'{len(files)} site files verified, {len(changes)} installed')
