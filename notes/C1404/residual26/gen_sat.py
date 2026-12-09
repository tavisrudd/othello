import sys, json, random
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
char=sys.argv[1]
d=json.load(open('pieces.json'))
X=sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
L=[sum(X[k]*E.B12[k][x] for k in range(12)) for x in range(25)]
polys=[sp.expand(sum(E.SIG[x]*L[x]**2 for x in l)) for l in E.NSLINES]
rnd=random.Random(20261208)
forms=[]
for piece in d['flats']+d['hexes']:
    V=sp.Matrix([[sp.Rational(c) for c in v] for v in piece])
    ann=V.nullspace()  # vectors w with V w = 0 -> linear forms w.X vanish on span
    w=sum((rnd.randint(-9,9)*a for a in ann), sp.zeros(12,1))
    w=w*sp.ilcm(*[sp.fraction(c)[1] for c in w])
    forms.append(sp.expand(sum(w[i]*X[i] for i in range(12))))
prog=f"ring r={char},({','.join(map(str,X))}),dp;\noption(redSB);\nLIB \"elim.lib\";\nideal I={','.join(map(E._sing_poly,polys))};\n"
prog+="int t0=timer; ideal J=I;\n"
for i,f in enumerate(forms):
    prog+=f"J=sat(J,ideal({E._sing_poly(f)}))[1]; \"STEP {i}\"; timer-t0;\n"
prog+="J=std(J); \"DIM\"; dim(J); \"MULT\"; mult(J); \"NGENS\"; size(J); \"DEGS\"; string(maxdeg(J[1]));\n"
prog+="int k; intvec dg; for(k=1;k<=size(J);k++){dg[k]=deg(J[k]);} \"GENDEGS\"; dg;\n"
prog+=f"write(\":w J_{char}.txt\", string(J));\nquit;\n"
open(f'sat_{char}.sing','w').write(prog)
json.dump([str(f) for f in forms],open('forms.json','w'))
