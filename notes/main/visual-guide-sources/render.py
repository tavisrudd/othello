"""Rebuild the print companions from private sources in an isolated directory."""
import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPERS = HERE.parents[2] / 'papers'


def render(alias, action):
    source = HERE / alias
    paper = PAPERS / alias
    public = paper / 'visual_proof'
    with tempfile.TemporaryDirectory(prefix='print-guide-') as tmp:
        work = Path(tmp)
        tree = work / 'visual_proof'
        for name in ('README.md', 'flake.lock', 'flake.nix'):
            if (paper / name).is_file():
                shutil.copyfile(paper / name, work / name)
        shutil.copytree(source, tree, ignore=shutil.ignore_patterns('__pycache__'))
        outputs = []
        for file in public.rglob('*'):
            if not file.is_file():
                continue
            if file.name != 'guide.pdf' and not (file.parent.name == 'pages'
                                                 and file.match('page-*.png')):
                raise ValueError(f'Unexpected public file {file}')
            relative = file.relative_to(public)
            outputs.append(relative)
            dest = tree / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, dest)
        targets = [tree]
        if alias == 'clebsch-rigidity':
            targets.append(tree / 'golden-ratio')
        for directory in targets:
            subprocess.run(['make', action], cwd=directory, check=True)
        if alias == 'cubic-stabilization-m1':
            # The Firefox build checks the primary guide. Check the TeX guides here.
            readme = (work / 'README.md').read_text()
            for companion, count in [('comparison', 6), ('afterwards', 6), ('stabilization', 6)]:
                prefix = f'visual_proof/{companion}/'
                pages = re.findall(r'\]\(' + re.escape(prefix) + r'pages/(page-\d+\.png)\)\]'
                                   r'\(' + re.escape(prefix) + r'guide\.pdf\)', readme)
                if pages != [f'page-{n}.png' for n in range(1, count + 1)]:
                    raise ValueError(f'{companion}: unexpected README sequence {pages}')
                for relative in [Path(companion) / 'guide.pdf',
                                 *(Path(companion) / 'pages' / name for name in pages)]:
                    if relative not in outputs:
                        outputs.append(relative)
        if action == 'update':
            for relative in outputs:
                (public / relative).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(tree / relative, public / relative)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['check', 'update'])
    parser.add_argument('alias', choices=sorted(p.name for p in HERE.iterdir()
                                                if (p / 'Makefile').is_file()))
    args = parser.parse_args()
    render(args.alias, args.action)
