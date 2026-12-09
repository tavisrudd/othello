# usage: gen_rankI.py CHAR NDET : rank<=6 locus of Nmat on the full vertex cone I (15 quadrics)
import sys, random
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
char, nd = sys.argv[1], int(sys.argv[2])
X=sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
L=[sum(X[k]*E.B12[k][x] for k in range(12)) for x in range(25)]
polys=[sp.expand(sum(E.SIG[x]*L[x]**2 for x in l)) for l in E.NSLINES]
N=E.Nmat(L)
rnd=random.Random(7006)
prog=f"ring r={char},({','.join(map(str,X))}),dp;\noption(redSB);\nLIB \"primdec.lib\";\nideal I={','.join(map(E._sing_poly,polys))};\n"
prog+="matrix N[15][12]="+",".join(E._sing_poly(e) for row in N for e in row)+";\nideal D;\n"
for i in range(nd):
    A=[[rnd.randint(-5,5) for _ in range(15)] for _ in range(7)]
    B=[[rnd.randint(-5,5) for _ in range(7)] for _ in range(12)]
    prog+=f"matrix A{i}[7][15]="+",".join(map(str,sum(A,[])))+f";\nmatrix B{i}[12][7]="+",".join(map(str,sum(B,[])))+f";\nD[{i+1}]=det(A{i}*N*B{i});\n"
prog+="int t0=timer; ideal K=std(I+D); \"DIM\"; dim(K); \"MULT\"; mult(K); \"TIME\"; timer-t0;\n"
prog+="ideal Kr=std(radical(K)); \"RDIM\"; dim(Kr); \"RMULT\"; mult(Kr); \"TIME2\"; timer-t0;\n"
prog+=f"write(\":w KI_{char}.txt\", string(Kr));\nquit;\n"
open(f'rankI_{char}.sing','w').write(prog)
