\\ A5 = PSL_2(F_5) on labels 0..5 = points (oo,0,1,4,2,3) of P^1(F_5), the cubic
\\ p3 + t g3, and helpers.  Fresh code written from the manuscript (Section 2).
\\ Points: label -> element of P^1(F_5); oo encoded as 5.
LBL = [5, 0, 1, 4, 2, 3];
pt2lbl(q) = for(i = 1, 6, if(LBL[i] == q, return(i-1))); error("pt");
{
mob(M, q) = my(a = M[1,1], b = M[1,2], c = M[2,1], d = M[2,2], den);
  if(q == 5, return(if(c % 5 == 0, 5, lift(Mod(a,5)/Mod(c,5)))));
  den = (c*q + d) % 5; if(den == 0, 5, lift(Mod(a*q+b,5)/Mod(den,5)));
}
\\ permutations as 6-vectors of images (0-based labels)
{
mkA5() = my(S = Map());
  forvec(e = [[0,4],[0,4],[0,4],[0,4]], my(M = [e[1],e[2];e[3],e[4]], dt = matdet(M) % 5);
    if(dt == 1 || dt == 4, mapput(S, vector(6, i, pt2lbl(mob(M, LBL[i]))), 1)));
  Mat(S)[,1]~;
}
A5 = mkA5();
if(#A5 != 60, error("A5 size"));
inA5(pm) = setsearch(Set(A5), pm) > 0;
pcomp(g, h) = vector(6, i, g[h[i]+1]);          \\ (g o h)(i)
pinv(g) = my(r = vector(6)); for(i = 1, 6, r[g[i]+1] = i-1); r;
pord(g) = my(x = g, k = 1); while(x != [0,1,2,3,4,5], x = pcomp(g, x); k++); k;
nfix(g) = sum(i = 1, 6, g[i] == i-1);
oneline(s) = vector(6, i, eval(Strchr(Vecsmall(s)[i])));
H2 = oneline("013254"); H5 = oneline("024153"); H5P = oneline("045231"); H3 = oneline("120534");
\\ orbit of the triple {oo,0,1} = labels {0,1,2}
ORB = Set(apply(g -> vecsort([g[1], g[2], g[3]]), A5));
\\ cubic forms (coordinates X[1..6] indexed by label+1)
p3f(X) = sum(i = 1, 6, X[i]^3);
g3f(X) = sum(k = 1, #ORB, X[ORB[k][1]+1]*X[ORB[k][2]+1]*X[ORB[k][3]+1]);
\\ symmetric trilinear form of p3 + t g3
{
trif(t, U, V, W) = sum(i = 1, 6, U[i]*V[i]*W[i]) + t/6*sum(k = 1, #ORB, my(o = ORB[k] + [1,1,1]);
   U[o[1]]*(V[o[2]]*W[o[3]] + V[o[3]]*W[o[2]]) + U[o[2]]*(V[o[1]]*W[o[3]] + V[o[3]]*W[o[1]])
   + U[o[3]]*(V[o[1]]*W[o[2]] + V[o[2]]*W[o[1]]));
}
\\ act: (g v)_q = v_{g^{-1} q}
gact(g, v) = my(gi = pinv(g)); vector(#v, i, v[gi[i]+1]);
\\ Section 2 coordinates: (x_oo,x_0,x_1,x_4,x_2,x_3) = (a+x, a-x, b+y, b-y, -a-b+w, -a-b-w)
tocoord(v) = [(v[1]+v[2])/2, (v[3]+v[4])/2, (v[1]-v[2])/2, (v[3]-v[4])/2, (v[5]-v[6])/2];  \\ [a,b,x,y,w]
Pab(t, a, b) = t*(a^3 + a^2*b - 2*a*b^2 - b^3) - 3*a*b*(a+b);
fcub(t, v) = my(m = t^2 + 3*t + 9, a = (-3*v - t - 3)/m, b = ((t+3)*v + t)/m); -Pab(t, a, b) - (3*a - t*b)*v/t^2;
\\ short Weierstrass model of r^2 = f(v) via X = alpha v + beta/3, Y = alpha r
{
wmodel(t) = my(f = fcub(t, 'v), al = polcoef(f, 3, 'v), be = polcoef(f, 2, 'v), ga = polcoef(f, 1, 'v), de = polcoef(f, 0, 'v), F, G);
  F = 'X^3 + be*'X^2 + al*ga*'X + al^2*de; G = subst(F, 'X, 'X - be/3); [polcoef(G,1,'X), polcoef(G,0,'X), al, be];
}
Rzc(z) = my(d = z - 5); [-27*d^2*(z+3)*(z+27), 54*d^3*(z+27)*(z^2+18*z-27)];
