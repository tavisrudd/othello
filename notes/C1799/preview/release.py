"""Render the portfolio in isolation and check or install the public files."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import catalogue

here = Path(__file__).resolve().parent
root = here.parents[2] / 'papers/summary'
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument('--stage-batch', type=Path, metavar='NEW_DIR',
                  help='keep an isolated preview of the complete site and a list of changed files')
mode.add_argument('--install', action='store_true', help='write changed site files to papers/summary')
args = parser.parse_args()
fixed = ['index.html', 'docs/index.html', 'site.css', 'site.js', 'absence.js', 'repair.js', 'clocks.js']
sections = ['discover', 'papers', 'investigate', 'explore', 'visual-guides', 'ergodis', 'paper', 'subject', 'series']

with tempfile.TemporaryDirectory() as work:
    site = Path(work) / 'math-papers-summary'
    shutil.copytree(root/'assets', site/'assets')
    subprocess.run([sys.executable, '-B', here/'build.py', site], check=True)
    sys.path.insert(0, str(here.parents[1]/'C1804'))
    from sync_readers import READERS, build_command
    for alias in READERS:
        subprocess.run(build_command(alias, site), check=True)
    catalogue.mark_readers(site)
    catalogue.paper_routes.redirects(site)
    subprocess.run([sys.executable, '-B', here/'check.py', site], check=True)
    files = [Path(name) for name in fixed]
    for section in sections:
        files.extend(p.relative_to(site) for p in sorted((site/section).rglob('index.html')))
    for folder in ('read', 'proof', 'interactive'):
        files.extend(p.relative_to(site) for p in sorted((site/'paper').glob('*/'+folder+'/*'))
                     if p.suffix in {'.css', '.js', '.svg'} or p.match('ame-*.png'))
    # A changed path must not silently leave an old page or its assets behind.
    # Keep former paper paths in papers/summary/paper-redirects.json
    # and former subject paths in papers/summary/subject-redirects.json.
    stale = {p.relative_to(root) for s in sections for p in (root/s).rglob('index.html')} - set(files)
    stale |= {p.relative_to(root) for p in (root/'paper').rglob('*') if p.is_file()} - set(files)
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
    if args.stage_batch:
        args.stage_batch.mkdir(parents=True, exist_ok=False)
        shutil.copytree(site, args.stage_batch/site.name)
        (args.stage_batch/'changes.txt').write_text(''.join(str(rel)+'\n' for rel in changes))
        print(f'{len(files)} files checked, {len(changes)} differences staged for review')
        raise SystemExit(0)
    if changes and not args.install:
        raise SystemExit(f'{len(changes)} stale files, starting with {changes[:3]}')
    for rel in changes:
        (root/rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(site/rel, root/rel)
    print(f'{len(files)} site files verified, {len(changes)} installed')
