\\ Independent check of Proposition prop:unit-kernel, Lemma lem:index-prime, Lemma lem:overgroup
\\ and the residue-field embeddings at the split primes.  Fresh PARI/GP code; reads only witnesses.gp.
default(parisizemax, 6*10^9);
read("witnesses.gp");
M = nfinit(Mpol); AUT = nfgaloisconj(M);
a = Mod(img_a, Mpol); b = Mod(img_b, Mpol); c = Mod(img_c, Mpol);
E = ellinit([0,-1,0,-77,289]);
ap(f, z) = subst(lift(f), 'x, z);                       \\ apply an automorphism (as poly) to a polmod
act(s, u) = subst(lift(u), 'x, Mod(s, Mpol));
\\ ---------- 1. the automorphisms over K -------------------------------------------------------
info = vector(#AUT, i, my(s=AUT[i]); [act(s,a)==a, if(act(s,c)==c,1,if(act(s,c)==-c,-1,0)), act(s,b)==b]);
print("automorphisms: [fixes a, c-sign, fixes b] = ", info);
\\ ---------- 2. places above a split prime and their attached (line, generator) ----------------
\\ place r (root of Mpol mod q) is attached to (L, v): roots of h_l(a(r)) = x-coords of L;
\\ c(r) = y(v) y(2v) y(3v); b(r) = x(phi(w)) on E/L (Velu over F_q); e7(v,w) = zeta.
attach(q, P1, P2, zeta, r) =
{
  my(Eq = ellinit(E, q), ar = ap(img_a, r), br = ap(img_b, r), cr = ap(img_c, r), hq, res = []);
  hq = Pol(apply(t -> subst(lift(t), 'y, ar), Vec(hl)), 'x);
  for(i = 0, 7,
    my(g = if(i < 7, elladd(Eq, P1, ellmul(Eq, P2, i)), P2), xs);
    xs = Set([ellmul(Eq, g, k)[1] | k <- [1..3]]);
    if(Set(polrootsmod(hq, q)) == xs,
      for(t = 1, 6,
        my(v = ellmul(Eq, g, t), s, iso, w);
        s = v[2] * ellmul(Eq, v, 2)[2] * ellmul(Eq, v, 3)[2];
        if(s != cr, next);
        \\ complementary w with e7(v,w) = zeta, w modulo L
        w = 0;
        forvec(ij = [[0,6],[0,6]], my(P = elladd(Eq, ellmul(Eq, P1, ij[1]), ellmul(Eq, P2, ij[2])));
          if(P != [0] && ellweilpairing(Eq, v, P, 7) == zeta, w = P; break));
        iso = ellisogeny(Eq, hq * Mod(1, q));
        my(Ei = iso[1], mp = iso[2], X);
        X = subst(subst(mp[1], 'x, w[1]), 'y, w[2]) / subst(mp[3], 'x, w[1])^2;
        if(X == br, res = concat(res, [[i, t]])))));
  res
};
\\ archive torsion bases (TB) are checked independently: order 7 and Weil pairing value
places(q, P1, P2, zeta) =
{
  my(R = polrootsmod(Mpol, q));
  if(#R != 48, error("not split"));
  vector(#R, k, my(at = attach(q, P1, P2, zeta, R[k])); if(#at != 1, error("ambiguous ", at)); [R[k], at[1][1], at[1][2]])
};
\\ ---------- 3. the torsion basis at 65731 and the 48 places ---------------------------------
{
q = 65731; Eq = ellinit(E, q); P1 = Mod([351,29077], q); P2 = Mod([513,30543], q);
print("q0: P1,P2 on E, orders, e7(P1,P2): ", [ellisoncurve(Eq,P1), ellisoncurve(Eq,P2), ellorder(Eq,P1), ellorder(Eq,P2)], " ", ellweilpairing(Eq,P1,P2,7));
t0 = getwalltime(); PL = places(q, P1, P2, Mod(50842,q));
print("q0: 48 places attached in ms ", getwalltime()-t0, "; distinct (line,gen): ", #Set(apply(p->[p[2],p[3]], PL)));
}
\\ ---------- 4. which automorphism is sigma (theta(sigma) = 5 <=> v -> 3v with pairing fixed) ----
ratio(PLq, s, q) =
{
  my(out = Set());
  for(k = 1, #PLq, my(r2 = subst(s, 'x, PLq[k][1]), m = [p | p <- PLq, p[1] == r2][1]);
    if(m[2] != PLq[k][2], return(-1));
    out = setunion(out, [lift(Mod(m[3], 7) / PLq[k][3])]));
  out
};
{
cands = [k | k <- [1..6], info[k][2] == -1 && !info[k][3]];
for(k = 1, #cands, print("automorphism ", cands[k], ": fixes every line; v -> t v with t in ", ratio(PL, AUT[cands[k]], q)));
sig = [k | k <- cands, ratio(PL, AUT[k], q) == [3]];
if(#sig != 1, error("sigma not identified")); SIG = AUT[sig[1]];
SIGP = vector(6); SIGP[1] = 'x; for(j = 2, 6, SIGP[j] = lift(subst(SIGP[j-1], 'x, Mod(SIG, Mpol))));
print("sigma^6 = id: ", lift(subst(SIGP[6], 'x, Mod(SIG, Mpol))) == 'x);
}
\\ ---------- 5. unit checks and the residue logarithms ------------------------------------------
{
U = vector(4, j, nfbasistoalg(M, U4[j]~));
for(j = 1, 4, my(u = U[j], s3 = act(SIGP[4], u), s2 = act(SIGP[3], u), s4 = act(SIGP[5], u));
  print("u", j, ": integral ", denominator(content(lift(nfalgtobasis(M,u)))) == 1, " N_M/Q = ", norm(u),
        "  u*s^3u = ", u*s3 == 1, "  u*s^2u*s^4u = ", u*s2*s4 == 1));
}
\\ f(u, place) = discrete log base zeta of the 7th power residue symbol u(r)^((q-1)/7)
dlog(z, zeta) = for(k = 0, 6, if(zeta^k == z, return(k))); error("not a 7th root of unity");
resid(u, r, q) = Mod(subst(lift(lift(u)), 'x, r), q);
\\ place with (line L, generator index t): t means t*g_L, g_L = P1 + i P2 (i < 7) or P2
plc(PLq, L, t) = [p | p <- PLq, p[2] == L && p[3] == lift(Mod(t,7))][1][1];
\\ x_L(u) with weights w_j at the places (L, 3^j * t0)
linelog(PLq, u, L, q, zeta, w, t0 = 1) = lift(Mod(sum(j = 0, 5, w[j+1] * dlog(resid(u, plc(PLq, L, t0 * 3^j), q)^((q-1)/7), zeta)), 7));
W = vector(6, j, 3^(j-1)); WI = vector(6, j, 5^(j-1));
{
zeta0 = Mod(50842, q);
LL = matrix(4, 8, j, L, linelog(PL, U[j], L-1, q, zeta0, W));
LI = matrix(4, 8, j, L, linelog(PL, U[j], L-1, q, zeta0, WI));
print("theta line logs (lines 0..7): ", LL);
print("  lines 0..3 det mod 7: ", lift(matdet(Mod(LL[,1..4], 7))));
print("theta^-1 line logs: ", LI);
print("  lines 0..3 det mod 7: ", lift(matdet(Mod(LI[,1..4], 7))));
vL = vector(8, L, if(L < 8, [1, L-1], [0, 1]));
MOM = vector(4, j, lift(Mod(6 * sum(L = 1, 8, LL[j, L] * vL[L]), 7)));
print("mom = 6 sum_L x_L v_L: ", MOM);
\\ direct sum over the 48 places of f(place) * v_place, f = log of x_theta at the place
dir = vector(4, j, lift(Mod(sum(k = 1, 48, my(p = PL[k]); linelog(PL, U[j], p[2], q, zeta0, W, p[3]) * p[3] * vL[p[2]+1]), 7)));
print("direct 48-place moment equals formula: ", dir == MOM);
\\ homogeneity of the induced module: f(t v) = t^5 f(v)
hom = 1; for(j = 1, 4, for(L = 0, 7, for(t = 1, 6,
  if(Mod(linelog(PL, U[j], L, q, zeta0, W, t), 7) != Mod(t, 7)^5 * linelog(PL, U[j], L, q, zeta0, W), hom = 0))));
print("f(tv) = t^5 f(v) at all 48 places for all four units: ", hom);
}
\\ ---------- 6. the other split primes: moments of the two kernel vectors ------------------------
{
for(n = 2, 3, my(qq = TB[n][1], B = TB[n][2], Eqq = ellinit(E, qq), Q1 = Mod(B[1], qq), Q2 = Mod(B[2], qq), z = Mod(TB[n][3], qq), PLn, LLn, MOMn, K1, K2);
  if(ellweilpairing(Eqq, Q1, Q2, 7) != z || ellorder(Eqq, Q1) != 7 || ellorder(Eqq, Q2) != 7, error("torsion basis"));
  PLn = places(qq, Q1, Q2, z);
  if(ratio(PLn, SIG, qq) != [3], error("sigma at ", qq));
  LLn = matrix(4, 8, j, L, linelog(PLn, U[j], L-1, qq, z, W));
  MOMn = vector(4, j, Mod(6 * sum(L = 1, 8, LLn[j, L] * vL[L]), 7));
  K1 = lift(MOMn[1] + 6*MOMn[3] + MOMn[4]); K2 = lift(MOMn[2] + 3*MOMn[3]);
  print("q=", qq, ": sigma acts by v->3v; mom(u_j) = ", apply(lift, MOMn), "; mom(u1 u3^6 u4) = ", K1, ", mom(u2 u3^3) = ", K2));
}
\\ ---------- 7. loc_7: the prime of M above v1 and logarithms modulo P^3 --------------------------
{
my(K = nfinit(Kpol), dK7 = idealprimedec(K, 7), dM7 = idealprimedec(M, 7));
print("primes of K above 7 [e,f]: ", apply(P -> [P.e, P.f], dK7));
print("primes of M above 7 [e,f]: ", apply(P -> [P.e, P.f], dM7));
cand = [P | P <- dM7, P.e == 2 && P.f == 3];
\\ the restriction to K: valuation of the K-prime's uniformizer image; keep P lying over a degree-one prime of K
for(i = 1, #cand, my(P = cand[i], over = [Q | Q <- dK7, idealval(M, subst(lift(nfbasistoalg(K, Q.gen[2])), 'y, a), P) > 0 || Q.gen[2] == 0]);
  print("candidate ", i, ": stable under sigma ", nfgaloisapply(M, SIG, P) == P || idealval(M, idealhnf(M, nfgaloisapply(M, SIG, P)), P) == 1,
        "; K-primes below [e,f]: ", apply(Q -> [Q.e, Q.f], over)));
}
{
P7 = cand[1]; bid = idealstar(M, idealpow(M, P7, 3), 2);
print("(O/P^3)^* cyc = ", bid.cyc);
I7 = [i | i <- [1..#bid.cyc], bid.cyc[i] % 7 == 0];
}
lg7(y) = my(v = ideallog(M, y, bid)); vector(#I7, k, Mod(v[I7[k]] / (bid.cyc[I7[k]] / 7), 7));
thlog(y) = sum(j = 0, 5, 3^j * lg7(nfgaloisapply(M, SIGP[j+1], y)));
{
zt = thlog(Mod('x, Mpol));
print("z_theta log (mod 7) = ", lift(zt), "  nonzero: ", zt != 0*zt);
R7 = vector(4, j, my(v = thlog(U[j]), k = [i | i <- [1..#v], zt[i] != 0][1], r = v[k] / zt[k]); if(v != r * zt, error("not proportional")); lift(r));
print("loc_7 (r with u_theta = r z_theta) = ", R7);
\\ the theta-part is a line: theta-projections of further elements are multiples of z_theta
ok = 1; for(t = 1, 20, my(y = Mod('x + t, Mpol), v); if(idealval(M, y, P7) == 0, v = thlog(y); my(k = [i | i <- [1..#v], zt[i] != 0][1]); if(v != v[k]/zt[k]*zt, ok = 0)));
print("theta-projections of x+t (t<=20, P-units) all multiples of z_theta: ", ok);
}
\\ ---------- 8. export the independently attached places for comparison with residue_markings.json
{
system("rm -f places_independent.txt");
for(n = 1, 3, my(qq = TB[n][1], B = TB[n][2], Eqq = ellinit(E, qq), Q1 = Mod(B[1], qq), Q2 = Mod(B[2], qq), z = Mod(TB[n][3], qq), PLn = places(qq, Q1, Q2, z));
  for(L = 0, 7, my(g = if(L < 7, elladd(Eqq, Q1, ellmul(Eqq, Q2, L)), Q2), rts = vector(6, j, lift(plc(PLn, L, 3^(j-1)))));
    write("places_independent.txt", qq, " ", L, " ", lift(g[1]), " ", lift(g[2]), " ", rts);
    if(n == 1, for(u = 1, 4, write("places_independent.txt", "R ", u, " ", L, " ", vector(6, j, lift(resid(U[u], rts[j], qq))))))));
}
\\ ---------- 9. Lemma lem:overgroup: eight units and the exponent matrix ---------------------------
{
V = vector(8, k, nfbasistoalg(M, U8[k]~)); okv = 1;
for(k = 1, 8, my(u = V[k]); if(denominator(content(lift(nfalgtobasis(M,u)))) != 1 || norm(u) != 1 || u*act(SIGP[4],u) != 1 || u*act(SIGP[3],u)*act(SIGP[5],u) != 1, okv = 0));
print("eight units: integral, norm 1, relative (u s^3u = 1, u s^2u s^4u = 1): ", okv);
G8 = vector(8, i, if(i % 2, U[(i+1)\2], act(SIGP[2], U[i\2])));
okp = 1; for(i = 1, 8, if(prod(k = 1, 8, V[k]^OLD[i][k]) != G8[i], okp = 0));
print("product identities prod_k v_k^OLD[i,k] = (u1, s u1, u2, s u2, ...)[i] exactly: ", okp);
OM = matrix(8, 8, i, j, OLD[i][j]); print("det of exponent matrix: ", matdet(OM), " = ", factor(abs(matdet(OM))));
}
\\ ---------- 10. |det Omega|^2 from complex embeddings ---------------------------------------------
default(realprecision, 600);
rts = polroots(Mpol); nr = #rts;
idx(zz) = my(d = vector(nr, k, abs(rts[k] - zz))); vecsort(d,,1)[1];
sigplace(k) = my(j = idx(subst(SIG, 'x, rts[k]))); if(imag(rts[j]) < -1e-50, j = idx(conj(rts[j]))); j;
lg(u, k) = log(abs(subst(lift(u), 'x, rts[k])));
shape(u, o) = my(A = lg(u, o[1]), B = lg(u, o[2])); vecmax(abs([lg(u,o[3]) - (B-A), lg(u,o[4]) + A, lg(u,o[5]) + B, lg(u,o[6]) - (A-B)]));
{
my(seen = vector(nr), orbits = List());
pl = [k | k <- [1..nr], imag(rts[k]) >= -1e-50];
for(i = 1, #pl, my(k = pl[i], orb = List()); if(seen[k], next); while(!seen[k], seen[k] = 1; listput(orb, k); k = sigplace(k)); listput(orbits, Vec(orb)));
orbits = Vec(orbits);
print("orbit lengths of sigma on the 27 archimedean places: ", apply(o -> #o, orbits));
fo = [o | o <- orbits, #o == 6]; o3 = [o | o <- orbits, #o == 3][1];
MAT = matrix(8, 8, i, c, lg(G8[i], fo[(c+1)\2][2 - c % 2]));
D2 = abs(matdet(MAT)); print("|det Omega|^2 = covolume of G in (a,b): ", Strprintf("%.40g", D2));
print("shape (a,b,b-a,-a,-b,a-b) on free orbits, max deviation: ", Strprintf("%.3g", vecmax(vector(8, i, vecmax(vector(4, k, shape(G8[i], fo[k])))))));
print("orbit of length three: max |log| = ", Strprintf("%.3g", vecmax(vector(8, i, vecmax(apply(k -> abs(lg(G8[i], k)), o3))))));
print("eight overgroup units independent: regulator-type det = ", Strprintf("%.40g", abs(matdet(matrix(8, 8, i, c, lg(V[i], fo[(c+1)\2][2 - c % 2])))) * 290709), "; relative difference from G: ", Strprintf("%.3g", abs(matdet(matrix(8, 8, i, c, lg(V[i], fo[(c+1)\2][2 - c % 2])))) * 290709 / D2 - 1));
}
