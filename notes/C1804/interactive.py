"""Publish a paper's interactive plates beside its Reader.

The sources open from disk on their own. The public copy uses the site's fonts
and theme, and leaves out plates that are not part of the paper.
"""
from pathlib import Path

NOTES = Path(__file__).resolve().parents[1]
PLATES = {
    'structural-balance-almost-every-start': (NOTES/'C1852/demo', ('entropy', 'three', 'rest', 'convex', 'race', 'spread')),
}


def swap(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Check the interactive source near {old!r}')
    return text.replace(old, new)


def publish(alias, paper):
    """Write paper/<alias>/interactive/ and return the number of plates."""
    if alias not in PLATES:
        return 0
    source, names = PLATES[alias]
    out = paper/'interactive'
    out.mkdir(exist_ok=True)
    css = (source/'atlas.css').read_text()
    (out/'atlas.css').write_text(''.join(line for line in css.splitlines(True) if not line.startswith('@font-face')))
    (out/'flow.js').write_text(swap((source/'flow.js').read_text(), 'const PUBLIC=false;', 'const PUBLIC=true;'))
    for name in names:
        page = (source/f'{name}.html').read_text()
        page = swap(page, '<link rel="stylesheet" href="atlas.css">',
                    '<link rel="stylesheet" href="../../../../assets/fonts.css"><link rel="stylesheet" href="../atlas.css">')
        page = swap(page, 'src="flow.js"', 'src="../flow.js"')
        if 'Private' in page or 'working note' in page:
            raise ValueError(f'Private wording in {name}')
        (out/name).mkdir(exist_ok=True)
        (out/name/'index.html').write_text(page)
    return len(names)
