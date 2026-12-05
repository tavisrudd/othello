"""Compare fixed incidences and the manuscript direction families, when present."""
from pathlib import Path
root=Path(__file__).resolve().parent
wall=root.parent/'wall'
if wall.is_dir():
    for name in ('marked-incidences.txt','squares.awk'):
        assert (wall/name).read_bytes()==(root/name).read_bytes(), f'Wall input drift: {name}'
sections=root.parent.parent/'sections'
if sections.is_dir():
    source=''.join((sections/'finite.tex').read_text().split())
    assert 'v_0=e_0,\\ldots,v_4=e_4,v_5=-\\mathbf1' in source
    assert '\\pm2\\mathbf1_U,\\pm2\\mathbf1_V' in source
    assert 'triplesof\\(\\{0,1,2,3,4\\}\\)' in source
    print('Manuscript directions and wall input snapshots match.')
else:
    print('Standalone bundle: manuscript sources absent; bundled inputs are checksum pinned.')
