\\ C1350: smoothness of the marked icosahedral cubic X_s (Paper B sec. 2.1) at CM parameters, via the
\\ Jacobian-ideal criterion used in the heights note's anchor proof: if the five partials times all quartic
\\ monomials span all 210 sextics mod p, the projective singular locus is empty over Fpbar, hence in char 0.
\\ Points of P^1(F_5): encode infinity as 5. Positions 0..5 = (inf,0,1,4,2,3).
pts = [5,0,1,4,2,3];
mob(g,x) = { my(a=g[1,1],b=g[1,2],c=g[2,1],d=g[2,2]);
  if(x==5, if(c%5==0, 5, lift(Mod(a,5)/Mod(c,5))),
     my(den=Mod(c*x+d,5)); if(den==0, 5, lift(Mod(a*x+b,5)/den))) };
G = List(); forvec(v=vector(4,i,[0,4]), my(g=[v[1],v[2];v[3],v[4]], dt=Mod(matdet(g),5)); if(dt!=0 && issquare(dt), listput(G,g)));
orb = Set(); foreach(G,g, orb = setunion(orb, [vecsort(apply(x->mob(g,x),[5,0,1]))]));
if(#orb != 10, error("orbit size ", #orb));
pos(x) = select(i->pts[i]==x, [1..6])[1];
X = [x0,x1,x2,x3,x4]; X6 = concat(X, -(x0+x1+x2+x3+x4));
p3 = sum(i=1,6, X6[i]^3);
g3 = sum(i=1,#orb, my(T=orb[i]); prod(j=1,3, X6[pos(T[j])]));
monos(d) = { my(L=List()); forvec(e=vector(5,i,[0,d]), if(vecsum(e)==d, listput(L, prod(i=1,5,X[i]^e[i])))); Vec(L) };
M4 = monos(4); M6 = monos(6);
coeffvec(P) = { my(v=vector(#M6)); for(i=1,#M6, v[i] = polcoef_mono(P, M6[i])); v };
polcoef_mono(P, m) = { my(Q=P); for(i=1,5, my(e=poldegree(m, X[i])); Q = polcoef(Q, e, X[i])); Q };
rankJ(t, p) = { my(F = p3 + t*g3, rows=List());
  for(i=1,5, my(D=deriv(F, X[i])); for(j=1,#M4, listput(rows, coeffvec(D*M4[j]))));
  my(R=Vec(rows)); matrank(matrix(#R, #M6, i, j, Mod(R[i][j],p))) };
test(sq, p, lbl) = { \\ s^2 = sq in F_p, both signs
  my(s = sqrt(Mod(sq,p))); for(e=0,1, my(ss = if(e,-s,s)); if(ss==1, print(lbl," s=1 (t=inf) skip"); next);
     my(t = 6/(ss-1)); print(lbl, "  p=",p,"  s=",lift(ss),"  rank of Jacobian sextic span: ", rankJ(t,p), " / 210")) };
test(27, 23, "z=27 (control, heights note)");
test(-3, 31, "z=-3 (j=-12288000, D=-27)");
test(-3, 37, "z=-3 (second prime)");
test(-243, 31, "z=-243 (j=0, D=-3)");
test(-243, 37, "z=-243 (second prime)");
test(5, 29, "z=5 (expected singular control)");
test(0, 29, "z=0 (control)");
