"""Compare finite manuscript inputs when run within the complete paper tree."""
from pathlib import Path
root=Path(__file__).resolve().parent
sections=root.parent.parent/'sections'
if sections.is_dir():
    source=(sections/'mixed-dyadic-unit.tex').read_text().split('Take the matrix with entries',1)[1]
    block=source.split('\\begin{pmatrix}',1)[1].split('\\end{pmatrix}',1)[0]
    printed=[[int(e) for e in row.strip().split('&')] for row in block.strip().split('\\\\') if row.strip()]
    copied=[list(map(int,line.split())) for line in (root/'pairs/exponents.txt').read_text().splitlines()]
    assert printed==copied, 'Printed exponent matrix differs from bundled input'
    ternary=''.join((sections/'mixed-three-unit.tex').read_text().split())
    assert "Q'&=-ab(a+b)+ax^2+by^2-(a+b)w^2" in ternary
    assert 'P&=a^3+a^2b-2ab^2-b^3-bx^2+(a+b)y^2+2xyw-aw^2' in ternary
    print('Manuscript inputs match: labelled exponent matrix and primitive cubic parts.')
else:
    print('Standalone bundle: manuscript sources absent; bundled inputs are checksum pinned.')
