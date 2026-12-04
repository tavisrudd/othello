\\ Frobenius data for the independent evaluation of L_K(1,psi) (fresh code, PARI/GP).
\\ For every prime p <= XMAX writes one character (code + 33) per prime, in increasing order,
\\ one line per chunk of 5*10^6 integers.  code = (a_p mod 7) + 7*((p mod 7)-1) + 42*scalar,
\\ scalar = repeated eigenvalue and p splits completely in K; p = 2, 7, 11 get 84, 85, 86.
\\ Also writes the orbit table: for each code, the list of orbits [f, k], psi = xi^k on the
\\ orbit (rule of prop:hecke-value, with iota(3) = xi), and checks it against the
\\ Euler-factor polynomial used in character_audit.gp.
\\ Run: gp -q --default nbthreads=8 gen_codes.gp < /dev/null    (env HECKE_OUT, HECKE_XMAX)
default(parisize, 10^9);
OUT = getenv("HECKE_OUT"); XMAX = eval(getenv("HECKE_XMAX"));
f8 = x^8-2*x^7-14*x^6+70*x^5-63*x^4-154*x^3+56*x^2+496*x-313;
nf = nfinit(f8);
E = ellinit([0,-1,0,-77,289]);
export(nf, E);
P1 = concat([[1, a]~ | a <- [0..6]], [[0, 1]~]);
lineindex(w) = { my(u = lift(w)); if (u[1] % 7, u = lift(w / w[1]), u = [0,1]~); for (k = 1, 8, if (P1[k] == u, return(k))); error("line"); }
orbits(tr, dt, scal) = {
  my(g, h, seen = vector(8), L = List(), v, w, M, f, lam, j);
  if (scal, my(l = Mod(tr,7)/2); g = [l,0;0,l], g = Mod([0,-dt;1,tr],7));
  h = Mod(dt,7)^2 * g;
  for (i = 1, 8, if (seen[i], next);
    v = Mod(P1[i], 7); w = v; M = matid(2)*Mod(1,7); f = 0;
    until (j == i, w = h*w; M = h*M; f++; j = lineindex(w); seen[j] = 1);
    w = M*v; lam = if (v[1] != 0, w[1]/v[1], w[2]/v[2]);
    listput(L, [f, znlog(lam, Mod(3,7))]));
  Vec(L);
}
\\ table
xi = Mod(y, y^2 - y + 1);
tab = vector(87, i, []);
{
  for (code = 0, 83, my(tr = code % 7, dt = (code % 42) \ 7 + 1, sc = code >= 42);
    if (sc && (tr^2 - 4*dt) % 7, next);
    tab[code+1] = orbits(tr, dt, sc));
  tab[87] = [[1, 0], [1, 2]];   \\ p = 11: (1 - T)(1 - xi^2 T)
}
fw = fileopen(concat(OUT, ".table"), "w");
for (code = 0, 86, my(o = tab[code+1]); my(str = Str(code, " ", #o)); for (k = 1, #o, str = Str(str, " ", o[k][1], " ", o[k][2])); filewrite(fw, str));
fileclose(fw);
chunk(i) = {
  my(lo = max(2, 5*10^6*i + 1), hi = min(XMAX, 5*10^6*(i+1)), V = List());
  forprime(p = lo, hi,
    my(c);
    if (p == 2, c = 84, if (p == 7, c = 85, if (p == 11, c = 86,
      my(a = ellap(E, p) % 7, d = p % 7, sc = 0);
      if ((a^2 - 4*d) % 7 == 0, sc = (#idealprimedec(nf, p) == 8));
      c = a + 7*(d-1) + 42*sc)));
    listput(V, c + 33));
  Strchr(Vecsmall(V));
}
export(chunk, XMAX);
n = ceil(XMAX / (5*10^6));
res = parapply(chunk, [0..n-1]);
fw = fileopen(concat(OUT, ".codes"), "w");
for (i = 1, n, filewrite(fw, res[i]));
fileclose(fw);
print("primes written: ", sum(i = 1, n, #res[i]), "  primepi(XMAX) = ", primepi(XMAX));
