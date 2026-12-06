\\ Polynomial identities behind the local-sign proof (paper, Proposition prop:root-number).
\\ Run from the paper root:  gp -q verification/root-numbers/symbolic.gp   -> prints OK lines, errors on failure.
N = 5*a^2-729*b^2; D = a^2-5*b^2; P = a^2-27*b^2; R = 31*a^2-243*b^2;
S = N^2-486*N*D-19683*D^2;
A = -27*704^2*256*P*R; B = -54*704^3*32*P*S;
z = N/D; d = z-5; mu = b/D;
A0 = -27*d^2*(z+27)*(z+243); B0 = 54*d^3*(z+27)*(z^2-486*z-19683);
if(A0/mu^4 != A || B0/mu^6 != B, error("scaled model"));
print("OK model: E_u ~ y^2 = x^3 + A x + B via mu = b/D");
if(z+27 != 32*P/D, error("z+27"));
c = simplify((-16*(4*A^3+27*B^2))/(N^3*P^2*D));
if(type(c) != "t_INT", error("discriminant not constant times N^3 P^2 D"));
print("OK disc = ", factorint(c), " * N^3 P^2 D");
res(f,g) = factorint(abs(polresultant(subst(f,b,1),subst(g,b,1))));
print("OK Res(N,D) ", res(N,D), "  Res(P,D) ", res(P,D), "  Res(N,P) ", res(N,P));
print("OK Res(R,N) ", res(R,N), "  Res(R,D) ", res(R,D));
\\ leading coefficients in a (b = 0 locus): N,D,P,R have leading coefficients 5,1,1,31
\\ congruences used for the split test
if((N - 5*D) != -704*b^2 || (P - D) != -22*b^2 || (N - 5*P) != -594*b^2, error("linear relations"));
print("OK N-5D = -704 b^2, P-D = -22 b^2, N-5P = -594 b^2");
if(S - N^2 != D*(-486*N-19683*D), error("S mod D"));
print("OK S = N^2 mod D");
if(S + 19683*D^2 != N*(N-486*D), error("S mod N"));
print("OK S = -19683 D^2 mod N");
\\ split constants (mod squares): p | D: 864*54*704^3*32*22 ; p | N, p > 5: 864*54*704^3*32*594*19683/5 ;
\\ p = 5 | b: 864*54*704^3*32*19683
if(!issquare(864*54*704^3*32*22), error("p|D constant"));
print("OK p|D: -c6 = square * 864*54*704^3*32*22, a perfect square");
if(!issquare(5*(864*54*704^3*32*594*19683/5)), error("p|N constant"));
print("OK p|N, p>5: -c6 = square * 5");
if(kronecker(864*54*704^3*32*19683, 5) != 1, error("p=5 constant"));
print("OK p=5|b: -c6 = square * (QR mod 5)");
quit;
