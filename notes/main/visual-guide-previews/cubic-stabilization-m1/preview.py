"""Build a private preview with one extra plate, leaving the public guide alone."""
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
base = here.parents[1] / 'visual-guide-sources' / here.name
# Freeze the original four-plate inputs so promotion does not reapply the insert.
def original(name):
    return subprocess.check_output(
        ['git', 'show', 'e55cb46bd4116861ea5abb50074f6af6b7302f19:./' + name], cwd=base, text=True)


source = original('comparison/guide.tex')
for old, new in [
    (r'\pageno/4', r'\pageno/5'),
    ('in four plates', 'in five plates'),
    ('on plate 4', 'on plate 5'),
    (r'\plate{4}', r'\plate{5}'),
    (r'\plate{3}', (here / 'bridge.tex').read_text() + '\n' + r'\plate{4}'),
    (r'(1,4.6);', r'(1,6.5);'),
    ('{4.35,2.3,.25}', '{6.4,4.35,2.3,.25}'),
    (r'\node[right] at(1.43,4.55){\aug};', r'''\node[right] at(1.43,6.6){\href{https://doi.org/10.5281/zenodo.21974256}{\textcolor{blue}{17 August 2026}}};
\node[right] at(1.43,6.04){Rudd, v0.8.0 \quad Rank-two residue discriminant};
\node[right] at(1.43,4.55){\textbf{\aug}};'''),
    ('The cubic theorem}', 'Faithful base change in the cubic proof}'),
    ('The core cubic proof was public on', 'The core formal proof was public on'),
    ('The dates link to the archived versions.', 'Rudd circulated versions in August. The timeline records deposits and the arXiv submission.'),
]:
    if source.count(old) != 1:
        raise ValueError(old)
    source = source.replace(old, new)

with tempfile.TemporaryDirectory() as work:
    tmp = Path(work)
    (tmp / 'guide.tex').write_text(source)
    make = original('supplement.mk')
    for old, new in [('1 2 3 4 5)', '1 2 3 4 5 6)'), (' = 5;', ' = 6;'), ('n <= 5', 'n <= 6')]:
        assert make.count(old) == 1
        make = make.replace(old, new)
    (tmp / 'Makefile').write_text(make)
    pin = 'github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e'
    subprocess.run(['nix', 'shell', pin + '#texliveFull', pin + '#poppler-utils',
                    '--command', 'make', 'update', 'check'], check=True, cwd=tmp)
    (here / 'comparison-preview.pdf').write_bytes((tmp / 'guide.pdf').read_bytes())
