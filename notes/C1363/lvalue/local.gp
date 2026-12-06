\\ C1363: import local data of L(Sym^5 E, s), E = [0,0,0,-72,-36] (fibre u = 9/5), from PARI
\\ lfunsympow, in the text format read by ergodis-tools symmetric-power-l (C1621 LocalData).
\\ Adapted from ergodis-private notes/C1621/gate-b/pari_local.gp.  Also prints PARI checks.
\\ Run from notes/C1363/lvalue:  gp -q local.gp  (writes sym5.local, prints pari.txt content)
default(parisizemax, 2^31);
a = [0,0,0,-72,-36];
E = ellinit(a); L = lfunsympow(E, 5); par = lfunparams(L);
\\ the fibre: u = 9/5 gives z = 405; check the family model is isomorphic to E
{
  my(u = 9/5, z = (5*u^2-729)/(u^2-5), d = z-5,
     F = ellinit([-27*d^2*(z+27)*(z+243),54*d^3*(z+27)*(z^2-486*z-19683)]));
  if(z != 405, error("z"));
  if(!ellisisom(F, E), error("fibre model"));
  if(ellminimalmodel(F)[1..5] != a, error("minimal model"));
}
fh = fileopen("sym5.local", "w");
filewrite1(fh, Str("m 5\n"));
filewrite1(fh, Str("conductor ", par[1], "\n"));
filewrite1(fh, Str("root_number ", L[6], "\n"));
filewrite1(fh, Str("gamma ", strjoin(apply(x -> Str(x), par[3]), ","), "\n"));
{
forprime(p = 2, ellglobalred(E)[1],
  if(par[1] % p == 0 || E.disc % p == 0,
    my(f = lfuneuler(L, p), P = 1/f);
    if(type(P) != "t_POL" && type(P) != "t_INT", error("unexpected Euler factor"));
    filewrite1(fh, Str("bad ", p, " ", strjoin(apply(x -> Str(x), Vecrev(Pol(P, x))), ","), "\n"))));
}
filewrite1(fh, Str("provenance PARI/GP ", version(), " lfunsympow(ellinit(", a, "), 5)\n"));
fileclose(fh);
print("conductor ", par[1], " = ", factor(par[1])~, "  root number ", L[6]);
print("elliptic conductor ", ellglobalred(E)[1], "  j = ", E.j);
quit;
