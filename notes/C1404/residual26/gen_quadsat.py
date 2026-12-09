# usage: gen_quadsat.py CHAR JFILE  : saturate J by one generic quadric through the 30 isolated (kernel-1) rays
import sys, json, random, itertools as it
import sympy as sp
char, jf = sys.argv[1], sys.argv[2]
d=json.load(open('pieces.json'))
X=sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
mons=[X[i]*X[j] for i,j in it.combinations_with_replacement(range(12),2)]
pts=[[sp.Rational(c) for c in v] for k,v in d['rays'].items() if d['kd'][int(k)]==1]
assert len(pts)==30
M=sp.Matrix([[m.subs(dict(zip(X,p))) for m in mons] for p in pts])
ns=M.nullspace()
rnd=random.Random(91)
w=sum((rnd.randint(-9,9)*v for v in ns), sp.zeros(len(mons),1))
w=w*sp.ilcm(*[sp.fraction(c)[1] for c in w])
q=sp.expand(sum(w[i]*mons[i] for i in range(len(mons))))
assert all(q.subs(dict(zip(X,p)))==0 for p in pts)
tag=jf.split('.')[0]
prog=f"ring r={char},({','.join(map(str,X))}),dp;\noption(redSB);\nLIB \"elim.lib\";\nexecute(\"ideal J=\"+read(\"{jf}\")+\";\");\n"
prog+=f"int t0=timer; def S=sat(J,ideal({str(q).replace('**','^')})); if(typeof(S)==\"list\"){{J=S[1];}}else{{J=S;}}\n"
prog+="J=std(J); \"DIM\"; dim(J); \"MULT\"; mult(J); \"TIME\"; timer-t0;\nint k; intvec dg; for(k=1;k<=size(J);k++){dg[k]=deg(J[k]);} \"GENDEGS\"; dg;\n"
prog+=f"write(\":w {tag}_clean.txt\", string(J));\nquit;\n"
open(f'quadsat_{tag}.sing','w').write(prog)
json.dump(str(q),open('isoquad.json','w'))
