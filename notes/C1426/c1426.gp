\\ C1426: rational points of D_h and Q-lines of X_h meeting the base line l0.
\\ Replay (repository root):
\\   nix shell nixpkgs#pari --command gp -q -D parisize=2000000000 notes/C1426/c1426.gp < /dev/null > notes/C1426/c1426-output.txt
\\ PARI/GP 2.17.3.  Deterministic (setrand(1)).  Any failed exact check prints
\\ "CHECK FAILED" and exits with status 1; a complete run ends with "DONE".
\\ ellrank bounds: lower = PARI's independent points (incl. the D_h images),
\\ upper = 2-Selmer bound; both unconditional.

setrand(1);
VARS = [x, v, lam, Xv, a, b, c, y, w, t, h];   \\ fix variable priority (polynomial variables before parameters)
BOX = 10;        \\ h = +-n/d, 1 <= n,d <= BOX, gcd 1, h != 1  (card box is BOX=7, h>0)
HSEARCH = 10^4;  \\ naive height bound for hyperellratpoints on D_h
NEED(c, msg) = if(!c, print("CHECK FAILED: ", msg); quit(1));

\\ ---------------- 1. the pencil, coordinates, A5 ----------------
\\ index of q in P^1(F5): q=0..4 -> q+1, q=inf -> 6
mob(g, q) = {
  my([A1,B1,C1,D1] = g, den);
  if(q == 5, return(if(C1 % 5 == 0, 5, lift(Mod(A1,5)/Mod(C1,5)))));
  den = (C1*q + D1) % 5;
  if(den == 0, 5, lift(Mod(A1*q + B1, 5)/Mod(den, 5)));
}
GL = List();
{for(a1=0,4, for(b1=0,4, for(c1=0,4, for(d1=0,4,
  if((a1*d1 - b1*c1) % 5 == 1, listput(GL, [a1,b1,c1,d1]))))));}
\\ perm[i] = image index (1..6) of index i
PERMS = Set(vector(#GL, k, vector(6, i, mob(GL[k], i-1) + 1)));
NEED(#PERMS == 60, "PSL2(F5) has 60 elements");
OO = Set(vector(60, k, my(p = PERMS[k]); vecsort([p[6], p[1], p[2]])));
NEED(#OO == 10, "orbit of {inf,0,1} has size 10");
print("A5 = PSL2(F5) on P^1(F5): 60 permutations; orbit O of {inf,0,1}: ", #OO, " triples");

\\ cubic X_h: (h-1) sum x_q^3 + 6 sum_O x_i x_j x_k, coordinates indexed as above
FX(X, hh) = (hh-1)*sum(i=1,6, X[i]^3) + 6*sum(k=1,#OO, X[OO[k][1]]*X[OO[k][2]]*X[OO[k][3]]);
\\ (a,b,c,y,w) -> (x_0,x_1,x_2,x_3,x_4,x_inf); paper: (x_inf,x_0,x_1,x_4,x_2,x_3)=(a+c,a-c,b+y,b-y,-a-b+w,-a-b-w)
TOX(p) = my([a1,b1,c1,y1,w1] = p); [a1-c1, b1+y1, -a1-b1+w1, -a1-b1-w1, b1-y1, a1+c1];
ACT0(g, X) = my(Y = vector(6)); for(i=1,6, Y[g[i]] = X[i]); Y;

\\ decomposition identity of Rudd sec 2.3 (with t = 6/(h-1) the cubic is (h-1)(p3 + t g3))
Pab = t*(a^3+a^2*b-2*a*b^2-b^3) - 3*a*b*(a+b);
Ly = t*a + (t+3)*b; Lw = -(t+3)*a - 3*b;
{
  my(X = TOX([a,b,c,y,w]), p3 = sum(i=1,6,X[i]^3),
     g3 = sum(k=1,#OO, X[OO[k][1]]*X[OO[k][2]]*X[OO[k][3]]));
  NEED((p3 + t*g3)/2 - (Pab + (3*a-t*b)*c^2 + Ly*y^2 + 2*t*c*y*w + Lw*w^2) == 0,
       "decomposition identity");
  print("decomposition (p3+t*g3)/2 = P+(3a-tb)c^2+Ly*y^2+2t*c*y*w+Lw*w^2: verified");
}

\\ odd symmetry: sigma: q -> 2q (in PGL2(F5) \ PSL2(F5), an odd permutation normalizing A5) maps O to its complement,
\\ and on H (p3 = 3 e3) it carries X_h to X_{-h}.
{
  my(sig = vector(6, i, if(i == 6, 6, ((2*(i-1)) % 5) + 1)), X = TOX([a,b,c,y,w]), sX = ACT0(sig, X));
  NEED(#setintersect(OO, Set(vector(#OO, k, vecsort(apply(i -> sig[i], OO[k]))))) == 0, "sigma swaps O and its complement");
  NEED(FX(sX, h) == -FX(X, -h), "sigma(X_h) = X_{-h}");
  print("sigma: q -> 2q carries X_h to X_{-h} (F_h(sigma X) = -F_{-h}(X) on H): verified; so X_h = X_{-h} over Q");
}

\\ ---------------- 2. f_h, D_h and its two elliptic quotients ----------------
mm = t^2 + 3*t + 9;
Av = (-3*v - t - 3)/mm; Bv = ((t+3)*v + t)/mm;
NEED(subst(subst(Ly,a,Av),b,Bv) == v && subst(subst(Lw,a,Av),b,Bv) == 1, "Q0 parametrization");
ft = -subst(subst(Pab,a,Av),b,Bv) - (3*Av - t*Bv)*v/t^2;   \\ f in terms of t
TH = 6/(h-1);
fh = subst(ft, t, TH);
gh = 16*h*v^3 - (h^4+18*h^2-24*h-27)*v^2 - (h^4+18*h^2+24*h-27)*v - 16*h;
Kh = -(h-1)^2*(h^2-5)/(36*(h^2+3)^3);
NEED(fh == Kh*gh, "f_h = K_h g_h");
print("f_h(v) = K_h*g_h(v), K_h = -(h-1)^2(h^2-5)/(36(h^2+3)^3),");
print("  g_h(v) = ", gh);
print("disc(f_h) = ", factor(poldisc(fh)));
[al,be,ga,de] = Vec(fh);
\\ quotient 1: r^2=f(v), model W1: Y^2 = X^3+be X^2+al*ga X+al^2 de, (X,Y)=(al v, al r)
W1 = [0, be, 0, al*ga, al^2*de];
\\ quotient 2: Y^2 = v f(v) (Y=u r); v=1/Xs, eta=Y Xs^2; model W2 with (X',eta')=(de Xs, de eta)
W2 = [0, ga, 0, be*de, al*de^2];
zz = h^2; dd = zz - 5;
RZ = [0, 0, 0, -27*dd^2*(zz+3)*(zz+27), 54*dd^3*(zz+27)*(zz^2+18*zz-27)];
e1 = ellinit(W1); e2 = ellinit(W2); er = ellinit(RZ);
NEED(e1.j == (zz+27)*(zz+3)^3/zz, "j(quotient 1) = j(R_{h^2})");
NEED(e1.c4 == e2.c4 && e1.c6 == e2.c6, "quotient 2 has the same c4,c6 as quotient 1");
kk = 18*(zz+3)/(h-1);
NEED(e1.c4*kk^4 == er.c4 && e1.c6*kk^6 == er.c6, "scaling k = 18(z+3)/(h-1)");
{
  my(Xs = kk^2*(al*v + be/3));
  NEED(kk^6*al^2*fh - (Xs^3 + RZ[4]*Xs + RZ[5]) == 0, "rho identity");
}
print("j(r^2=f_h(v)) = (z+27)(z+3)^3/z with z=h^2: verified");
print("rho(u,r) = (k^2(al u^2+be/3), k^3 al r), k=18(z+3)/(h-1), maps D_h -> R_{h^2}: verified");
print("second quotient Y^2 = v f_h(v): same c4,c6 as r^2=f_h(v), so E'_h = R_{h^2} over Q(h): verified");
\\ the isomorphism W2 -> W1 is the x-translation X1 = X' + (ga-be)/3 (a1=a3=0, same c4,c6)
{
  my(sh = (ga-be)/3, cub1 = Xv^3+be*Xv^2+al*ga*Xv+al^2*de, cub2 = Xv^3+ga*Xv^2+be*de*Xv+al*de^2);
  NEED(subst(cub1, Xv, Xv+sh) == cub2, "translation isomorphism");
  print("isomorphism W2 -> W1: (X',eta') -> (X'+(ga-be)/3, eta')  [ga-be = ", ga-be, "]");
}

{
  my(gm = subst(gh, h, -h), km = subst(Kh, h, -h));
  NEED(gm == v^3*subst(gh, v, 1/v), "g_{-h}(v) = v^3 g_h(1/v)");
  NEED(km/Kh == (h+1)^2/(h-1)^2, "K_{-h}/K_h square");
  print("g_{-h}(v) = v^3 g_h(1/v), K_{-h}/K_h = ((h+1)/(h-1))^2: D_{-h} = D_h via (x,y) -> (1/x, (h+1)/(h-1) y/x^3): verified");
}

\\ ---------------- 3. generic points of D_h over Q(h) ----------------
GEN = [[(h+1)/2, (h-1)*(h^2-5)/24], [2/(h-1), (h^2-5)/(3*(h-1)^2)]];
{for(i=1,2, NEED(subst(fh, v, GEN[i][1]^2) == GEN[i][2]^2, "generic point"));}
print("generic points of D_h over Q(h): (+-(h+1)/2, +-(h-1)(h^2-5)/24), (+-2/(h-1), +-(h^2-5)/(3(h-1)^2)): verified");

\\ line of X_h from a point (u,r) of D_h (affine), as two points in (a,b,c,y,w)
LINEPTS(u, r, tt) = {
  my(vv = u^2, m1 = tt^2+3*tt+9);
  [[(-3*vv-tt-3)/m1, ((tt+3)*vv+tt)/m1, u/tt, 0, r], [0, 0, 0, 1, -u]];
}
ONX(L, hh) = {   \\ exact: F(X1 + lam X2) == 0 identically in lam
  my(X1 = TOX(L[1]), X2 = TOX(L[2]));
  FX(X1 + lam*X2, hh) == 0;
}
PLUCK(L) = {
  my(X1 = TOX(L[1]), X2 = TOX(L[2]), p = List(), k);
  for(i=1,5, for(j=i+1,6, listput(p, X1[i]*X2[j] - X1[j]*X2[i])));
  p = Vec(p); k = 1; while(p[k] == 0, k++); p / p[k];
}
ACT(g, X) = my(Y = vector(6)); for(i=1,6, Y[g[i]] = X[i]); Y;
PLG(g, L) = {   \\ Pluecker of g(L), L given by its two 6-vectors
  my(X1 = ACT(g, L[1]), X2 = ACT(g, L[2]), p = List(), k);
  for(i=1,5, for(j=i+1,6, listput(p, X1[i]*X2[j] - X1[j]*X2[i])));
  p = Vec(p); k = 1; while(p[k] == 0, k++); p / p[k];
}
L6(L) = [TOX(L[1]), TOX(L[2])];
STAB(L) = my(p0 = PLG(PERMS[1], L), n = 0); for(k=1,60, if(PLG(PERMS[k], L) == p0, n++)); n;
NEED(PERMS[1] == [1,2,3,4,5,6], "identity first");


\\ ---------------- 4. the cubic component: lines through the vertex ----------------
\\ Over the cubic C: P(a,b)+(3a-tb)c^2 = 0 the residual conic is Ly y^2+2tc yw+Lw w^2 = 0,
\\ a pair of lines through the vertex p=(a,b,c,0,0); they are rational iff
\\ s^2 = t^2c^2 - Ly*Lw has a rational root s.  G_h: {(pt of C, s)} is the genus-4 cover.
GLINES(a1, b1, c1, tt) = {
  my(ly = tt*a1 + (tt+3)*b1, lw = -(tt+3)*a1 - 3*b1, s2 = tt^2*c1^2 - ly*lw, sq, pv = [a1,b1,c1,0,0], out = List());
  if(!issquare(s2, &sq), return([]));
  if(lw != 0, for(e=-1,1, if(e, listput(out, [pv, [0,0,0,lw,-tt*c1+e*sq]]))),
   if(ly != 0, for(e=-1,1, if(e, listput(out, [pv, [0,0,0,-tt*c1+e*sq,ly]]))),
     listput(out, [pv,[0,0,0,1,0]]); listput(out, [pv,[0,0,0,0,1]])));
  Vec(out);
}
\\ quotients of G_h: C (genus 1), E3: Y^2=(3a-tb)(-t^2 P - Ly Lw (3a-tb)), H: Y^2 = P (t^2 P + Ly Lw (3a-tb)) (genus 2)
CQ(tt) = subst(subst(subst(-Pab*(3*a-t*b), t, tt), b, 1), a, x);
E3Q(tt) = subst(subst(subst((3*a-t*b)*(-t^2*Pab - Ly*Lw*(3*a-t*b)), t, tt), b, 1), a, x);
{
  my(eC = ellinit(ellfromeqn(y^2 - CQ(TH))), e3 = ellinit(ellfromeqn(y^2 - E3Q(TH))));
  NEED(e3.j == er.j && issquare(simplify((e3.c6/er.c6)/(e3.c4/er.c4))), "E3 = R_{h^2} over Q(h)");
  NEED(eC.j == 16*(zz+3)^3*(zz+27)/(zz*(zz-5)^2), "j(C)");
  print("G_h quotient E3 is Q(h)-isomorphic to R_{h^2}; j(C_h) = 16(z+3)^3(z+27)/(z(z-5)^2): verified");
}
\\ generic point of C over Q(h): [a:b:c] = [-2 : h+1 : +-2]
{
  my(ok = 1, cnt = 0);
  for(e=-1,1, if(!e, next);
    my(pt = [-2, h+1, 2*e]);
    NEED(subst(subst(subst(Pab + (3*a-t*b)*c^2, a, pt[1]), b, pt[2]), c, pt[3]) == 0 || 
         subst(subst(subst(subst(Pab + (3*a-t*b)*c^2, t, TH), a, pt[1]), b, pt[2]), c, pt[3]) == 0, "generic C point");
    my(Ls = GLINES(pt[1], pt[2], pt[3], TH));
    NEED(#Ls == 2, "generic G point is rational");
    for(k=1,#Ls, NEED(ONX(Ls[k], h), "generic G line on X_h"); cnt++));
  my(s2 = TH^2*4 - subst(subst(Ly*Lw,a,-2),b,h+1)); s2 = subst(s2, t, TH);
  print("generic points of C over Q(h): [a:b:c] = [-2:h+1:+-2]; s^2 = ", factor(s2), " (a square)");
  print("the ", cnt, " generic G-lines lie on X_h over Q(h): verified");
}

\\ all generic Q(h)-lines meeting l0: 8 from D_h, 4 from G_h, 2 from the l0-orbit (vertex [0:0:1])
GENLINES = List();
{
  for(i=1,2, for(su=-1,1, for(sr=-1,1, if(su*sr == 0, next);
    my(L = LINEPTS(su*GEN[i][1], sr*GEN[i][2], TH)); NEED(ONX(L, h), "generic D line");
    listput(GENLINES, ["D", i, su, sr, L]))));
  for(e=-1,1, if(!e, next); my(Ls = GLINES(-2, h+1, 2*e, TH));
    for(k=1,#Ls, listput(GENLINES, ["G", 1, e, 2*k-3, Ls[k]])));
  my(Ls = GLINES(0, 0, 1, TH));
  for(k=1,#Ls, NEED(ONX(Ls[k], h), "orbit line"); listput(GENLINES, ["O", 0, 0, 2*k-3, Ls[k]]));
  print("generic Q(h)-lines meeting l0 (D-type 8, G-type 4, l0-orbit 2), explicit spanning points in (a,b,c,y,w), t=6/(h-1):");
  for(k=1,#GENLINES, print("  ", GENLINES[k][1..4], ": ", GENLINES[k][5]));
}

ORBITSET(L6v) = Set(vector(60, k, PLG(PERMS[k], L6v)));
\\ partition a list of lines (5-coord pairs) into A5-orbits; returns [orbit index per line, orbit sizes, stab orders]
ORBITS(Ls) = {
  my(n = #Ls, idx = vector(n), sets = List(), sz = List(), st = vector(n));
  for(k=1,n, my(L = L6(Ls[k]), pl = PLG(PERMS[1], L), found = 0);
    st[k] = STAB(L);
    for(j=1,#sets, if(setsearch(sets[j], pl), idx[k] = j; found = 1; break));
    if(!found, my(S = ORBITSET(L)); listput(sets, S); listput(sz, #S); idx[k] = #sets));
  [idx, Vec(sz), st];
}
{
  my(Ls = vector(#GENLINES, k, GENLINES[k][5]), l0 = [[0,0,0,1,0],[0,0,0,0,1]]);
  my(R = ORBITS(concat([l0], Ls)));
  print("generic A5-orbit structure over Q(h) of [l0] + the 14 generic lines:");
  print("  orbit index per line: ", R[1]);
  print("  orbit sizes: ", R[2], "   stabilizer orders: ", R[3]);
}

\\ ---------------- 5. generic rank lower bound for R_{h^2} over Q(h) ----------------
\\ images of the generic D-points on model W1 (= R_{h^2} over Q): via quotient 1 and via quotient 2
IMG(u, r, hh) = {
  my(f0 = subst(fh, h, hh), [A1,B1,C1,D1] = Vec(f0), vv = u^2, out = List());
  listput(out, [A1*vv, A1*r]);
  if(vv != 0, listput(out, [D1/vv + (C1-B1)/3, D1*u*r/vv^2]));
  Vec(out);
}
{
  foreach([2, 3, 1/11, -1/2], h0,
    my(f0 = subst(fh, h, h0), [A1,B1,C1,D1] = Vec(f0), e = ellinit([0,B1,0,A1*C1,A1^2*D1]), pts = List());
    for(i=1,2, my(Q = IMG(subst(GEN[i][1],h,h0), subst(GEN[i][2],h,h0), h0));
       for(k=1,#Q, NEED(ellisoncurve(e, Q[k]), "image on W1"); listput(pts, Q[k])));
    my(M = ellheightmatrix(e, Vec(pts)), ev = qfjacobi(M)[1]);
    print("h=", h0, ": height matrix of the 4 generic images has eigenvalues ", apply(x->precision(x,4)*1., ev),
          " -> numerical rank ", #select(x -> abs(x) > 1e-20, ev)));
}

\\ torsion locus: rational h at which a generic image is torsion (Mazur: orders 2..10, 12)
\\ Generic images on W1 over Q(h): quotient 1 of both generic points, and quotient 2 (translated) of both.
{
  my(Eg = ellinit(W1), ims = List(), tl = List());
  for(i=1,2, my(u0 = GEN[i][1], vv = u0^2);
    listput(ims, al*vv); listput(ims, de/vv + (ga-be)/3));
  for(k=1,#ims, my(rts = Set());
    for(n=2,12, if(n == 11, next);
      my(q = numerator(subst(elldivpol(Eg, n, x), x, ims[k])));
      rts = setunion(rts, Set(nfroots(, q))));
    listput(tl, rts));
  print("torsion locus of the 4 generic images (rational h with n*P = O for some n in {2..10,12}): ", Vec(tl));
  my(all = setintersect(setintersect(tl[1], tl[2]), setintersect(tl[3], tl[4])));
  print("  h in Q where all four are torsion: ", all, "  (h = 0, 1 are degenerate; h = -3 is z = 9)");
}

\\ ---------------- 6. members of the box ----------------
\\ D_h(Q) search by hyperellratpoints (naive height < HSEARCH); G_h(Q) search through C via
\\ the quartic model Y^2 = -P(T,1)(3T-t) (T = a/b), plus b = 0 and the vertex [0:0:1].
SQRTQ(q) = my(r); if(issquare(q, &r), r, error("not a square"));
DPOINTS(hh) = {
  my(f0 = subst(fh, h, hh), F = subst(f0, v, x^2), dn = denominator(content(F)), pts, xs, out = List());
  pts = hyperellratpoints(F*dn^2, HSEARCH);
  xs = Set(vector(#pts, k, pts[k][1]));
  for(k=1,#xs, my(r = SQRTQ(subst(f0, v, xs[k]^2))); listput(out, [xs[k], r]); if(r != 0, listput(out, [xs[k], -r])));
  Vec(out);
}
DINF(hh) = {  \\ lines over u = infinity on Q0 (rational iff leading coefficient of f is a square)
  my(tt = 6/(hh-1), m1 = tt^2+3*tt+9, q = -subst(subst(subst(Pab,t,tt),a,-3),b,tt+3)/m1, al0 = pollead(subst(fh,h,hh)), r);
  if(!issquare(al0), return([]));
  NEED(issquare(q, &r), "infinity line rational iff alpha square");
  [[[-3,tt+3,0,r,0],[0,0,0,0,1]], [[-3,tt+3,0,-r,0],[0,0,0,0,1]]];
}
GPOINTS(hh) = {
  my(tt = 6/(hh-1), Q = subst(subst(subst(-Pab*(3*a-t*b), t, tt), b, 1), a, x), dn = denominator(content(Q)),
     pts = hyperellratpoints(Q*dn^2, HSEARCH), out = List(), cc);
  listput(out, [0,0,1]);
  if(issquare(-tt/3, &cc), listput(out, [1,0,cc]); if(cc, listput(out, [1,0,-cc])));
  for(k=1,#pts, my(T = pts[k][1]); if(T == tt/3, next); listput(out, [T, 1, pts[k][2]/dn/(3*T-tt)]));
  Set(Vec(out));
}
PRIM(X) = my(d = denominator(X)); X = X*d; X / content(X);

print("\n# member table: h | box7 | rank R_{h^2} [lo,hi] | tors | #D(Q) pts found (|x|-classes: generic+extra[+inf]) | #C pts found | rank C [lo,hi] | #G-lines | Q-lines meeting l0 found | A5-orbits (sizes) | status");
EXTRA = List();
{
  my(hs = List());
  for(sg=-1,1, if(!sg, next); for(n=1,BOX, for(d=1,BOX, if(gcd(n,d) != 1, next); my(hh = sg*n/d); if(hh != 1, listput(hs, hh)))));
  hs = vecsort(Vec(hs));
  foreach(hs, hh,
    my(tt = 6/(hh-1), f0 = subst(fh, h, hh), [A1,B1,C1,D1] = Vec(f0), e1 = ellinit([0,B1,0,A1*C1,A1^2*D1]), em, ch,
       dp = DPOINTS(hh), gens = [abs(subst(GEN[1][1],h,hh)), abs(subst(GEN[2][1],h,hh))],
       lines = List(), tags = List(), imgs = List(), nG = 0, cpts, xs, ngo = 0, nxo = 0, rk, tor, R, nl);
    NEED(e1.j == (hh^2+27)*(hh^2+3)^3/hh^2, "j at member");
    \\ D lines
    for(k=1,#dp, my([u,r] = dp[k], L = LINEPTS(u, r, tt)); NEED(ONX(L, hh), "D line on X_h");
      listput(lines, L); listput(tags, ["D", u, r]);
      my(Q = IMG(u, r, hh)); for(j=1,#Q, NEED(ellisoncurve(e1, Q[j]), "img"); listput(imgs, Q[j])));
    my(Li = DINF(hh)); for(k=1,#Li, NEED(ONX(Li[k], hh), "D inf line"); listput(lines, Li[k]); listput(tags, ["Dinf", k]));
    xs = Set(apply(abs, vector(#dp, k, dp[k][1])));
    for(k=1,#xs, if(setsearch(Set(gens), xs[k]), ngo++, nxo++));
    \\ G lines
    cpts = GPOINTS(hh);
    for(k=1,#cpts, my(Ls = GLINES(cpts[k][1], cpts[k][2], cpts[k][3], tt));
      for(j=1,#Ls, NEED(ONX(Ls[j], hh), "G line on X_h"); listput(lines, Ls[j]); listput(tags, ["G", cpts[k], j]); nG++));
    \\ dedupe by Pluecker
    my(pl = vector(#lines, k, PLG(PERMS[1], L6(lines[k]))), keep = List());
    for(k=1,#lines, if(#select(j -> pl[j] == pl[k], vector(k-1,j,j)) == 0, listput(keep, k)));
    nl = #keep;
    R = ORBITS(vector(nl, k, lines[keep[k]]));
    \\ rank of R_{h^2} = W1 (minimal model), with the D-images as known points
    em = ellminimalmodel(e1, &ch);
    rk = ellrank(em, 0, apply(P -> ellchangepoint(P, ch), Vec(imgs)));
    tor = elltors(em)[2];
    my(eC = ellminimalmodel(ellinit(ellfromeqn(y^2 - CQ(tt)))), rC = ellrank(eC));
    NEED(rk[1] >= 1, "positive rank (so the quotient method does not apply)");
    print(hh, " | ", if(abs(numerator(hh)) <= 7 && denominator(hh) <= 7 && hh > 0, "Y", "-"), " | ", rk[1..2], " | ", tor,
          " | ", #dp + #Li, " (", ngo, "+", nxo, if(#Li, "+inf", ""), ") | ", #cpts, " | ", rC[1..2], " | ", nG, " | ", nl, " | ", #R[2], " ", R[2], " | open");
    \\ record non-generic lines
    for(k=1,nl, my(tg = tags[keep[k]]);
      my(isgen = (tg[1] == "D" && setsearch(Set(gens), abs(tg[2]))) || (tg[1] == "G" && (tg[2] == [0,0,1] || (tg[2][1]*(hh+1) + 2*tg[2][2] == 0 && abs(tg[2][3]) == abs(tg[2][1])))));
      if(!isgen, listput(EXTRA, [hh, tg, R[3][k], R[2][R[1][k]], apply(PRIM, L6(lines[keep[k]]))]))));
}
print("\n# non-generic Q-lines meeting l0 found in the box: [h, tag, |Stab|, |A5-orbit|, spanning points in (x_0,x_1,x_2,x_3,x_4,x_inf)]");
{ for(k=1,#EXTRA, print(EXTRA[k])); print("count: ", #EXTRA); }
print("DONE");
