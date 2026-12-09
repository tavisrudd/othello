"""C1421 ej/tt: j-invariants of the Sym^5 curves at special members of the A5 pencil.
Member h*s + 3c  <->  s + t*c with t = 3/h; z = h^2 (C1421 scoping dictionary).
j1 = root curve, j2 = quotient curve (Sym^5 papers), 3-isogenous.
Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I cm_points.py
"""
from sympy import sqrt, radsimp, simplify, factorint, Integer
j1=lambda z:(z+27)*(z+3)**3/z
j2=lambda z:(z+27)*(z+243)**3/z**3
cases=[('Fermat s+sqrt(-3)c', (3/sqrt(-3))**2),
       ('Klein 9s+(4+sqrt(-11))c', (27/(4+sqrt(-11)))**2),
       ('chordal 5s+3sqrt5 c', Integer(5)),
       ('5A2 pair', Integer(-27)),
       ('Fricke fixed point z=27', Integer(27))]
for name,z in cases:
    z=radsimp(simplify(z)); a=radsimp(simplify(j1(z))); b=radsimp(simplify(j2(z)))
    print(f"{name:26s} z={z}  j_root={a}  j_quot={b}")
