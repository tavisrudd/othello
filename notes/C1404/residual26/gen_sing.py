# usage: gen_sing.py CHAR JFILE NDET : singular locus of V(J) via random 9x9 compressions of the Jacobian (codim 9)
import sys, random
char, jf, nd = sys.argv[1], sys.argv[2], int(sys.argv[3])
rnd = random.Random(9009)
X = 'a1,a2,a3,a4,b1,b2,b3,b4,c1,c2,c3,c4'
p = f"ring r={char},({X}),dp;\noption(redSB);\nexecute(\"ideal J=\"+read(\"{jf}\")+\";\");\nJ=std(J);\n"
p += "ideal Q; int k; for(k=1;k<=size(J);k++){ if(deg(J[k])==2){Q=Q,J[k];} }\nQ=simplify(Q,2); \"NQ\"; size(Q);\nmatrix Jac=jacob(Q);\nideal D;\n"
for i in range(nd):
    A = [rnd.randint(-5, 5) for _ in range(9 * 36)]
    B = [rnd.randint(-5, 5) for _ in range(12 * 9)]
    p += f"matrix A{i}[9][36]={','.join(map(str, A))};\nmatrix B{i}[12][9]={','.join(map(str, B))};\nD[{i+1}]=det(A{i}*Jac*B{i});\n"
p += "int t0=timer; ideal S=std(J+D); \"SINGDIM\"; dim(S); \"SINGMULT\"; mult(S); \"TIME\"; timer-t0;\nquit;\n"
open('sing_32003.sing', 'w').write(p)
