# usage: gen_verifyQ.py CHAR : exact checks of the interpolated quadric ideal RQ (quadrics_Q.json) in characteristic CHAR
import sys, json, random
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
char = sys.argv[1]
q = json.load(open('quadrics_Q.json'))['quadrics']; d = json.load(open('pieces.json'))
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
qs = [sp.Poly(sp.sympify(s), *X).clear_denoms()[1].as_expr() for s in q]
Lx = [sum(X[k]*E.B12[k][x] for k in range(12)) for x in range(25)]
cone = [sp.expand(sum(E.SIG[x]*Lx[x]**2 for x in l)) for l in E.NSLINES]
p = f"ring r={char},({','.join(map(str, X))}),dp;\noption(redSB);\n"
p += "LIB \"primdec.lib\";\n"
p += f"ideal RQ={','.join(map(E._sing_poly, qs))};\nideal I={','.join(map(E._sing_poly, cone))};\n"
p += "int t0=timer; ideal G=std(RQ); \"DIM\"; dim(G); \"MULT\"; mult(G); \"HILBPOLY\"; hilbPoly(G); \"TIME\"; timer-t0;\n"
p += "\"CONE_IN_RQ\"; size(reduce(I,G));\n"
if char != '0':
    p += "execute(\"ideal Jp=\"+read(\"J_32003_clean.txt\")+\";\"); Jp=std(Jp); \"MODP_EQ\"; size(reduce(Jp,G))+size(reduce(G,Jp));\n"
for name, pcs in (('flat', d['flats']), ('hex', d['hexes'])):
    for i, piece in enumerate(pcs):
        V = sp.Matrix([[sp.Rational(c) for c in v] for v in piece])
        ann = [sp.expand(sum(w[k]*X[k] for k in range(12)) * sp.ilcm(*[sp.fraction(c)[1] for c in w])) for w in V.nullspace()]
        p += f"ideal P=std(G+ideal({','.join(map(E._sing_poly, ann))})); \"PIECE {name}{i}\"; dim(P);\n"
N = E.Nmat(Lx); rnd = random.Random(7006)
p += "matrix N[15][12]=" + ",".join(E._sing_poly(e) for row in N for e in row) + ";\nideal D;\n"
for i in range(8):
    A = [rnd.randint(-5, 5) for _ in range(7*15)]; Bm = [rnd.randint(-5, 5) for _ in range(12*7)]
    p += f"matrix A{i}[7][15]={','.join(map(str, A))};\nmatrix B{i}[12][7]={','.join(map(str, Bm))};\nD[{i+1}]=det(A{i}*N*B{i});\n"
p += "t0=timer; ideal K=std(G+D); \"RANK6_DIM\"; dim(K); \"RANK6_TIME\"; timer-t0;\n"
p += f"write(\":w RQ_{char}_std.txt\", string(G));\nquit;\n"
open(f'verifyQ_{char}.sing', 'w').write(p)
