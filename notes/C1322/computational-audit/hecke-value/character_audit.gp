\\ Independent audit of the octic Hecke character (fresh code, PARI/GP only).
\\ psi is identified among ray class characters by matching the Frobenius rule of the
\\ manuscript (Euler factors from a_p mod 7, p mod 7, complete splitting), without using
\\ the fields M2, M3 of the archive.  Then: conductor, ray class group, values at the
\\ primes above 11, root number, and an Euler-factor comparison on all primes < 10^4.
\\ Run: gp -q character_audit.gp < /dev/null
default(parisize, 2*10^9);
xi = Mod(y, y^2 - y + 1);   \\ xi = exp(pi i/3); exp(2 pi i k/6) = xi^k
E = ellinit([0,-1,0,-77,289]);
f8 = x^8-2*x^7-14*x^6+70*x^5-63*x^4-154*x^3+56*x^2+496*x-313;
bnf = bnfinit(f8, 1);
print("K: signature ", bnf.sign, ", disc ", factor(abs(bnf.disc)), ", class number ", bnf.no);

\\ ---- the rule of the manuscript ----
\\ each orbit of length f of g on the eight lines gives 1 - iota(lambda) T^f,
\\ lambda the scalar of (det(g)^2 g)^f on a line of the orbit; iota(3) = xi.
iota(l) = xi^znlog(Mod(l,7), Mod(3,7));
P1 = concat([[1, a]~ | a <- [0..6]], [[0, 1]~]);
lineindex(w) = { my(u = lift(w)); if (u[1] % 7, u = lift(w / w[1]), u = [0,1]~); for (k = 1, 8, if (P1[k] == u, return(k))); error("line"); }
rulefactor(tr, dt, scal) = {
  my(g, h, seen = vector(8), F = 1, v, w, M, f, lam, j);
  if (scal, my(l = Mod(tr,7)/2); g = [l,0;0,l], g = Mod([0,-dt;1,tr],7));
  h = Mod(dt,7)^2 * g;
  for (i = 1, 8, if (seen[i], next);
    v = Mod(P1[i], 7); w = v; M = matid(2)*Mod(1,7); f = 0;
    until (j == i, w = h*w; M = h*M; f++; j = lineindex(w); seen[j] = 1);
    w = M*v; lam = if (v[1] != 0, w[1]/v[1], w[2]/v[2]);
    F *= (1 - iota(lift(lam))*T^f));
  F;
}
frobclass(p) = { my(a = ellap(E, p) % 7, d = p % 7, sc = 0);
  if ((a^2 - 4*d) % 7 == 0, sc = (#idealprimedec(bnf, p) == 8)); [a, d, sc]; }
rule(p) = { if (p == 2 || p == 7, return(1)); if (p == 11, return((1-T)*(1-xi^2*T)));
  my(c = frobclass(p)); rulefactor(c[1], c[2], c[3]); }

\\ factor from a ray class character
charfactor(bnr, chi, p) = {
  my(F = 1, P = idealprimedec(bnf, p), v);
  for (i = 1, #P, if (idealval(bnf, bnr.mod[1], P[i]) > 0, next);
    v = chareval(bnr, chi, P[i]); if (denominator(6*v) != 1, return(0));
    F *= (1 - xi^(6*v) * T^(P[i].f)));
  F;
}

\\ ---- step 1: search all characters of exponent 6 on a generous modulus ----
modbig = [idealhnf(bnf, 2^4*7^2), [1,1]];
bnrbig = bnrinit(bnf, modbig, 1);
cyc = bnrbig.cyc;
print("modulus (16*49, both real places): ray group cyc ", cyc);
train = select(p -> p != 2 && p != 7 && p != 11, primes(40));
\\ precompute discrete logs of the prime ideals
dl = vector(#train, i, my(P = idealprimedec(bnf, train[i])); vector(#P, k, [bnrisprincipal(bnrbig, P[k], 0), P[k].f]));
want = vector(#train, i, rule(train[i]));
g6 = vector(#cyc, i, gcd(cyc[i], 6));
cands = [];
{
  forvec(e = vector(#cyc, i, [0, g6[i]-1]),
    my(chi = vector(#cyc, i, e[i]*cyc[i]/g6[i]), ok = 1);
    for (i = 1, #train,
      my(F = 1);
      for (k = 1, #dl[i], my(v = sum(r = 1, #cyc, chi[r]*dl[i][k][1][r]/cyc[r])); F *= (1 - xi^(6*v)*T^dl[i][k][2]));
      if (F != want[i], ok = 0; break));
    if (ok, cands = concat(cands, [chi])));
}
print("exponent-6 characters matching the rule at the ", #train, " primes < 40 (not 2,7,11): ", #cands);
if (#cands != 2, error("expected psi and psi' (same Euler factors)"));
\\ psi and psi' have identical Euler factors; separate them by the primes above 11
P11 = idealprimedec(bnf, 11);
{
  for (i = 1, #cands, my(cc = bnrconductor(bnrbig, cands[i]));
    print("candidate ", i, ": order ", charorder(bnrbig, cands[i]), ", conductor norm ", idealnorm(bnf, cc[1]),
          ", infinite part ", cc[2], ", values at primes above 11 (e, f, exponent k of xi^k): ",
          [[P.e, P.f, 6*chareval(bnrbig, cands[i], P)] | P <- P11]));
}
\\ conv:psi: psi(q_1) = 1 at the prime with e = 1, psi(q_7) = xi^2 at the prime with e = 7
sel = select(c -> vector(#P11, k, 6*chareval(bnrbig, c, P11[k]) % 6) == vector(#P11, k, if (P11[k].e == 1, 0, 2)), cands);
if (#sel != 1, error("conv:psi selection"));
chibig = sel[1];
print("selected psi per conv:psi; the other candidate is psi'");
cond = bnrconductor(bnrbig, chibig);
bnr = bnrinit(bnf, cond, 1);
\\ transport chibig to the conductor: the unique character of bnr agreeing on all prime ideals of norm < 500
testP = concat([select(P -> idealval(bnf, cond[1], P) == 0, idealprimedec(bnf, p)) | p <- primes([3, 500])]);
trans = [];
forvec(e = vector(#bnr.cyc, i, [0, bnr.cyc[i]-1]), if (vector(#testP, k, chareval(bnr, e, testP[k]) - chareval(bnrbig, chibig, testP[k])) == vector(#testP, k, round(chareval(bnr, e, testP[k]) - chareval(bnrbig, chibig, testP[k]))), trans = concat(trans, [e])));
if (#trans != 1, error("transport"));
chi = trans[1];
print("conductor: finite norm ", idealnorm(bnf, cond[1]), " = ", factor(idealnorm(bnf, cond[1])), ", infinite part ", cond[2]);
print("ray class group of the conductor (with its infinite part): cyc ", bnr.cyc, "; chi = ", chi, ", order ", charorder(bnr, chi));
for (k = 1, #P11, print("prime above 11: e=", P11[k].e, " f=", P11[k].f, "  psi = xi^", 6*chareval(bnr, chi, P11[k])));
print("primes above 2 [e, f, v_P(f)]: ", [[P.e, P.f, idealval(bnf, cond[1], P)] | P <- idealprimedec(bnf, 2)]);
print("primes above 7 [e, f, v_P(f)]: ", [[P.e, P.f, idealval(bnf, cond[1], P)] | P <- idealprimedec(bnf, 7)]);
q = abs(bnf.disc) * idealnorm(bnf, cond[1]);
print("analytic conductor |d_K| N f = ", factor(q), "  equals 2^16 7^9 11^6: ", q == 2^16*7^9*11^6);

\\ ---- step 3: root number by PARI ----
default(realprecision, 60);
W = bnrrootnumber(bnr, chi, 1);
print("bnrrootnumber = ", W);
arch = [0,-1,0,-4,0,-5,0,0,0,1,0,3,0,1,0,-4,0,3,0,3,0,2,0,-2];
z84 = exp(2*Pi*I/84);
Warch = sum(k = 1, #arch, arch[k]*z84^(k-1)) / 7;
print("archive root number (from hecke_ray_character.json) = ", Warch);
print("|difference| = ", abs(W - Warch), ";  |diff with conj| = ", abs(W - conj(Warch)));
\\ minimal polynomial check of the archive's exact value
print("algdep(archive W, 12) = ", algdep(Warch, 12));

\\ ---- step 4: Euler factors on all primes < 10^4 (not 2, 7, 11) ----
sample = select(p -> p != 2 && p != 7 && p != 11, primes([3, 10^4]));
bad = 0; nsc = 0; nrep = 0;
{
  for (i = 1, #sample, my(p = sample[i], c = frobclass(p));
    if ((c[1]^2 - 4*c[2]) % 7 == 0, nrep++; if (c[3], nsc++));
    if (charfactor(bnr, chi, p) != rulefactor(c[1], c[2], c[3]), bad++; print("MISMATCH at p=", p)));
}
print("Euler factors compared at ", #sample, " primes in [3,10^4] minus 7, 11: mismatches ", bad, "; repeated-eigenvalue classes ", nrep, " of which scalar ", nsc);
print("p=11 factor via character: ", charfactor(bnr, chi, 11), "  rule: ", rule(11));
\\ complex conjugate check: does the conjugate character also fit? (it must not)
chic = -chi;
nb = 0; for (i = 1, 200, my(p = sample[i]); if (charfactor(bnr, chic, p) != rule(p), nb++));
print("conjugate character: mismatches in first 200 sample primes: ", nb);
\\ export the primitive data for the value computation
\\ export the conductor and the character (text) for value.gp and small_check.gp
charfile = getenv("HECKE_CHAR");
if (charfile, fw = fileopen(charfile, "w"); filewrite(fw, Str([cond, chi])); fileclose(fw));
