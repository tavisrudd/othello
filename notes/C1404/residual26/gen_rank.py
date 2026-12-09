# usage: gen_rank.py CHAR JFILE R NDET  -> Singular program: locus on V(J) where rank Nmat <= R (R+1 minors vanish)
import sys, random
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
char, jf, R, nd = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
X=sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
L=[sum(X[k]*E.B12[k][x] for k in range(12)) for x in range(25)]
N=E.Nmat(L)  # 15 x 12, linear entries
rnd=random.Random(7000+R)
m=R+1
prog=f"ring r={char},({','.join(map(str,X))}),dp;\noption(redSB);\nexecute(\"ideal J=\"+read(\"{jf}\")+\";\");\n"
prog+="matrix N[15][12]="+",".join(E._sing_poly(e) for row in N for e in row)+";\n"
prog+="ideal D;\n"
for i in range(nd):
    A=[[rnd.randint(-5,5) for _ in range(15)] for _ in range(m)]
    B=[[rnd.randint(-5,5) for _ in range(m)] for _ in range(12)]
    prog+=f"matrix A{i}[{m}][15]="+",".join(map(str,sum(A,[])))+f";\nmatrix B{i}[12][{m}]="+",".join(map(str,sum(B,[])))+f";\nD[{i+1}]=det(A{i}*N*B{i});\n"
prog+="int t0=timer; ideal K=std(J+D); \"DIM\"; dim(K); \"MULT\"; mult(K); \"TIME\"; timer-t0;\n"
prog+="ideal Kr=radical(K); Kr=std(Kr); \"RDIM\"; dim(Kr); \"RMULT\"; mult(Kr);\n"
prog+=f"write(\":w K_{char}_{R}.txt\", string(Kr));\nquit;\n"
open(f'rank_{char}_{R}.sing','w').write(prog)
