\\ Fresh enumeration of lines L with hF(L)=L on the reduced marked cubics, and
\\ fresh evaluation of the edge maps f_ij by the incidence recipe of
\\ Definition def:edge-maps (Section 2).  Written from the manuscript only.
\\ Usage: gp -q fixedlines.gp  with globals set before reading, e.g.
\\   echo 'PP=23;SS=[9];CLS=["1","h2","h5","h5p","h3"];CHK2=1;OUT="x.out";read("fixedlines.gp")' | gp -q
read("a5_setup.gp");
ENUM = if(type(ENUMBIN) == "t_STR", ENUMBIN, "./enumlines");
SCR  = if(type(SCRATCH) == "t_STR", SCRATCH, ".");
clsel(c) = if(c == "1", [0,1,2,3,4,5], c == "h2", H2, c == "h5", H5, c == "h5p", H5P, c == "h3", H3, c == "h5inv", pinv(H5), c == "h3inv", pinv(H3), error("cls"));
ffp(x) = my(q = x.pol); if(poldegree(q) > 0, error("not in F_p")); polcoef(q, 0);
fflift(x, p) = Mod(ffp(x), p);
\\ ---- twisted F_p-structure: v with (hF v) = v, i.e. v_{h(q)} = v_q^p ----
{
twist(p, s, h) =
  my(n = pord(h), N = 2*n, g = ffgen(p^N, 'a), gam = ffprimroot(g), B = matrix(6, 6), col = 0, seen = vector(6), t, K0, M, T);
  for(q0 = 0, 5, if(seen[q0+1], next);
    my(cyc = [q0], q = h[q0+1]); while(q != q0, cyc = concat(cyc, q); q = h[q+1]);
    my(k = #cyc, th = gam^((p^N - 1)/(p^k - 1)));
    for(i = 1, k, seen[cyc[i]+1] = 1);
    for(j = 0, k-1, col++; my(be = th^j);
      for(i = 1, k, B[cyc[i]+1, col] = be^(p^(i-1)))));
  \\ check hF-invariance of the basis
  for(c = 1, 6, my(v = B[,c]~, Fv = apply(x -> x^p, v)); if(gact(h, Fv) != v, error("basis not hF-fixed")));
  if(matrank(B) != 6, error("B rank"));
  my(srow = vector(6, c, ffp(sum(i = 1, 6, B[i, c]))));
  K0 = lift(matker(Mod(Mat(srow), p)));
  M = B * K0;
  t = 6/((s - 1) * g^0);
  T = vector(5, i, vector(5, j, vector(5, k, ffp(trif(t, M[,i], M[,j], M[,k])) % p)));
  [g, M, T, t, n];
}
{
runenum(p, T, tag, mode) =
  my(fin = Str(SCR, "/T-", tag, ".txt"), fout = Str(SCR, "/L-", tag, "-", mode, ".txt"), s = Str(p));
  foreach(T, A, foreach(A, B, foreach(B, x, s = Str(s, " ", x))));
  system(Str("rm -f ", fin)); write(fin, s);
  system(Str("rm -f ", fout, "; ", ENUM, " ", mode, " < ", fin, " > ", fout, " 2>", fout, ".err"));
  readvec(fout);
}
\\ ---- incidence recipe ----
\\ curve data over K for marked parameter s
{
curvedata(g, s, t) =
  my(z = s^2, f = fcub(t, 'v), al = polcoef(f, 3, 'v), be = polcoef(f, 2, 'v), k = 18*(z + 3)/(s - 1), R = Rzc(z));
  [ellinit([0, 0, 0, R[1], R[2]] * g^0), al, be, k, f, z];
}
\\ returns [point or "undef", flags] for f_45 of the line spanned by P1,P2
{
f45(CD, t, P1, P2) =
  my(c1 = tocoord(P1), c2 = tocoord(P2), E = CD[1], al = CD[2], be = CD[3], k = CD[4], fc = CD[5]);
  if(matrank([c1[1], c1[2], c1[3]; c2[1], c2[2], c2[3]]) < 2, return(["undef", 0]));
  my(Qf = (m, n) -> my(a = m*c1[1] + n*c2[1], b = m*c1[2] + n*c2[2], x = m*c1[3] + n*c2[3]);
                  (t*a + (t+3)*b)*(-(t+3)*a - 3*b) - t^2*x^2);
  my(A = Qf(1, 0), C = Qf(0, 1), Bq = Qf(1, 1) - A - C, roots, flag = 0, tot = [0]);
  if(A != 0, my(D = Bq^2 - 4*A*C, sq = sqrt(D)); if(D == 0, flag = 1);
             roots = [[(-Bq + sq)/(2*A), 1], [(-Bq - sq)/(2*A), 1]],
     if(Bq != 0, roots = [[1, 0], [-C/Bq, 1]],
       if(C != 0, roots = [[1, 0], [1, 0]]; flag = 1, error("Q0 contains projected line"))));
  foreach(roots, rt, my(cc = rt[1]*c1 + rt[2]*c2, a = cc[1], b = cc[2], x = cc[3], y = cc[4], w = cc[5], lam = -(t+3)*a - 3*b);
    if(lam == 0, if(x != 0, error("Lw=0 but x!=0")); flag += 2; next);   \\ u = oo: point at infinity of D maps to O
    my(u = t*x/lam, r = (w + u*y)/lam, v = u^2);
    if(r^2 != subst(fc, 'v, v), error("point not on D"));
    my(m = t^2 + 3*t + 9); if(a/lam != (-3*v - t - 3)/m || b/lam != ((t+3)*v + t)/m, error("Q0 normalization"));
    my(X = al*v + be/3, Y = al*r, Pt = [k^2*X, k^3*Y]);
    if(!ellisoncurve(E, Pt), error("rho image not on R_z"));
    tot = elladd(E, tot, Pt));
  [tot, flag];
}
\\ choose g in A5 with g(4)=i, g(5)=j
gpick(i, j) = for(c = 1, #A5, if(A5[c][5] == i && A5[c][6] == j, return(A5[c]))); error("gpick");
IK = [1, 0, 3, 2, 4, 5];  \\ iota*kappa = (0 1)(2 3) on labels
lineq(P1, P2, Q1, Q2) = matrank(matconcat([P1; P2; Q1; Q2])) == 2;
\\ ---- one class and marking ----
{
doclass(p, s, cname, chk2) =
  my(h = clsel(cname), TW = twist(p, s, h), g = TW[1], M = TW[2], T = TW[3], t = TW[4], n = TW[5]);
  my(tag = Str(p, "_", s, "_", cname), Ls = runenum(p, T, tag, "hyp"));
  my(CD = curvedata(g, s * g^0, t), E = CD[1]);
  my(Rq = Rzc(Mod(s, p)^2), Ep = ellinit([0, 0, 0, Rq[1], Rq[2]]), nR = ellcard(Ep));
  my(GR = firstlex(Ep, p, nR), G7 = ellmul(Ep, GR, nR/7));
  my(sig = vector(5, i, [0]), nskip = 0, ntan = 0, ninf = 0, nincons = 0, nik = 0, orb = Map());
  my(G = vector(6, i, vector(6, j, if(i != j, gpick(i-1, j-1)))));
  for(li = 1, #Ls, my(a = Ls[li][1..5], b = Ls[li][6..10], P1 = (M * a~)~, P2 = (M * b~)~);
    \\ Frobenius orbit length of L
    my(Q1 = P1, Q2 = P2, ol = 0); until(lineq(P1, P2, Q1, Q2), Q1 = apply(x -> x^p, Q1); Q2 = apply(x -> x^p, Q2); ol++);
    mapput(orb, ol, if(mapisdefined(orb, ol), mapget(orb, ol), 0) + 1);
    \\ all 30 ordered edges
    my(fe = matrix(6, 6), def = matrix(6, 6), sk = 0);
    for(i = 0, 5, for(j = 0, 5, if(i == j, next);
      my(gi = pinv(G[i+1][j+1]), R = f45(CD, t, gact(gi, P1), gact(gi, P2)));
      if(type(R[1]) == "t_STR", sk = 1, def[i+1, j+1] = 1; fe[i+1, j+1] = R[1];
         if(i == 4 && j == 5, if(R[2] % 2, ntan++); if(R[2] >= 2, ninf++)));
      if(chk2 && type(R[1]) != "t_STR",
        my(g2 = pcomp(G[i+1][j+1], IK), R2 = f45(CD, t, gact(pinv(g2), P1), gact(pinv(g2), P2)));
        nik++; if(R2[1] != R[1], error("f_ij depends on g")))));
    nskip += sk;
    \\ antisymmetry check
    for(i = 1, 6, for(j = 1, 6, if(i != j && def[i,j] && def[j,i] && fe[i,j] != ellneg(E, fe[j,i]), error("f_ji != -f_ij"))));
    \\ assemble star f_{i5} by BFS from label 5 through defined edges (t_ij = 0: #R odd)
    my(st = vector(6), kn = vector(6)); kn[6] = 1; st[6] = [0];
    my(ch = 1); while(ch, ch = 0; for(i = 1, 6, if(kn[i], next); for(j = 1, 6, if(kn[j] && def[i,j], st[i] = elladd(E, fe[i,j], st[j]); kn[i] = 1; ch = 1; break))));
    if(vecmin(kn) == 0, error("defined edges do not connect the six labels"));
    for(i = 1, 6, for(j = 1, 6, if(i != j && def[i,j] && fe[i,j] != elladd(E, st[i], ellneg(E, st[j])), nincons++)));
    for(i = 1, 5, sig[i] = elladd(E, sig[i], st[i])));
  \\ rationality and logs
  my(logs = vector(5, i, if(sig[i] == [0], 0,
      if(sig[i][1]^p != sig[i][1] || sig[i][2]^p != sig[i][2], "nonrational",
         my(Pp = [fflift(sig[i][1], p), fflift(sig[i][2], p)]); dlog7(Ep, G7, ellmul(Ep, Pp, nR/7))))));
  my(aR = ellap(Ep), fx = nfix(h), fx2 = nfix(pcomp(h, h)), lef = 1 + p^2 - (1+p)*aR*(fx-1) + (aR^2*(fx-1)^2 - (aR^2 - 2*p)*(fx2-1))/2);
  [cname, #Ls, lef, Mat(orb), logs, nskip, ntan, ninf, nincons, nik, lift(GR)];
}
firstlex(e, p, n) = for(x = 0, p-1, my(r = Mod(x,p)^3 + e.a4*x + e.a6); if(issquare(r), my(y = lift(sqrt(r)), ys = vecsort([y, (p - y) % p])); foreach(ys, yy, my(Q = [Mod(x,p), Mod(yy,p)]); if(ellorder(e, Q) == n, return(Q)))));
dlog7(e, G, Q) = for(k = 0, 6, if(ellmul(e, G, k) == Q, return(k))); error("not in <G>");
\\ ---- canonical reduced echelon form of a line given by [a,b] over F_p ----
{
rref2(v, p) =
  my(A = Mod(matconcat([v[1..5]; v[6..10]]), p), r = 1);
  for(c = 1, 5, if(r > 2, break); my(piv = 0); for(i = r, 2, if(A[i, c] != 0, piv = i; break));
    if(!piv, next); if(piv != r, my(tmp = A[r,]); A[r,] = A[piv,]; A[piv,] = tmp);
    A[r,] = A[r,] / A[r, c]; for(i = 1, 2, if(i != r, A[i,] -= A[i, c]*A[r,])); r++);
  if(r != 3, error("rank<2")); lift(A);
}
\\ compare the two enumerators on one class/marking
cmpenum(p, s, cname) = my(TW = twist(p, s, clsel(cname)), tag = Str(p, "_", s, "_", cname), L1 = runenum(p, TW[3], tag, "hyp"), L2 = runenum(p, TW[3], tag, "brute"), S1 = Set(apply(v -> rref2(v, p), L1)), S2 = Set(apply(v -> rref2(v, p), L2))); [#L1, #S1, #L2, #S2, S1 == S2];
