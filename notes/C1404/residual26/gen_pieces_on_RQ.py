# usage: gen_pieces_on_RQ.py : RQ restricted to the span of each known piece (3 or 4 parameters), minimal primes over Q
import sys, json
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
q = json.load(open('quadrics_Q.json'))['quadrics']; d = json.load(open('pieces.json'))
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4'); u = sp.symbols('u1:5')
qs = [sp.Poly(sp.sympify(s), *X).clear_denoms()[1].as_expr() for s in q]
p = 'LIB "primdec.lib";\n'
for name, pcs in (('flat', d['flats']), ('hex', d['hexes'])):
    for i, piece in enumerate(pcs):
        V = sp.Matrix([[sp.Rational(c) for c in v] for v in piece]); basis = []
        for row in V.tolist():
            if sp.Matrix(basis + [row]).rank() > len(basis): basis.append(row)
        m = len(basis); us = u[:m]
        sub = {X[k]: sum(us[a] * basis[a][k] for a in range(m)) for k in range(12)}
        rq = [sp.expand(e.subs(sub)) for e in qs]; rq = [e for e in rq if e != 0]
        p += f"ring r{name}{i}=0,({','.join(map(str, us))}),dp;\nideal K={','.join(map(E._sing_poly, rq))};\nlist P=minAssGTZ(K);\nint k; for(k=1;k<=size(P);k++){{ ideal S=std(P[k]); \"COMP {name}{i} \"+string(dim(S))+\" \"+string(mult(S))+\" \"+string(S); kill S; }}\nkill k; kill P;\n"
p += "quit;\n"
open('pieces_on_RQ.sing', 'w').write(p)
