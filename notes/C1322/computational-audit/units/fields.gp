\\ Independent check of the field models of Section 4.3 (subsec:kummer).
\\ Input: witnesses.gp (archive witnesses, data only).  Variables: K = Q[y]/Kpol, relative polys in x.
default(parisizemax, 4*10^9);
read("witnesses.gp");
E = ellinit([0,-1,0,-77,289]);
K = bnfinit(Kpol, 1);
print("K signature ", K.sign, " disc ", factor(abs(K.disc)), " h ", K.no);
print("K bnfcertify ", bnfcertify(K));
dp = elldivpol(E,7);
fa = nffactor(K, dp);
print("degrees of factors of psi_7 over K: ", vecsort(apply(poldegree, fa[,1]~)));
cub = [f | f <- fa[,1]~, poldegree(f) == 3];
hlK = Pol(apply(c->Mod(c,Kpol), Vec(hl)), 'x);
print("archive h_l is a monic cubic factor of psi_7 over K: ", #[f | f <- cub, f == hlK]);
dd = polresultant(hlK, 'x^3-'x^2-77*'x+289, 'x);
print("d recomputed as resultant equals archive d: ", dd == Mod(dK,Kpol));
a = Mod(img_a, Mpol); b = Mod(img_b, Mpol); c = Mod(img_c, Mpol);
toM(f) = subst(lift(f), 'y, a);
print("Kpol(a)=0: ", subst(Kpol,'y,a) == 0);
print("c^2 = d(a): ", c^2 == toM(Mod(dK,Kpol)));
dkv = Vec(dualker);
print("dual kernel(b)=0: ", sum(i=1,#dkv, toM(dkv[i]) * b^(#dkv-i)) == 0);
gen = a + 3*b + 7*c;
print("a+3b+7c generates M (minpoly degree): ", poldegree(minpoly(gen)));
\\ Velu over K: E' = E/l, then the 7-division polynomial of E' has a cubic factor; compare its field with K(b)
iso = ellisogeny(E, hlK, 1);
E2 = ellinit(iso, K);
fa2 = nffactor(K, elldivpol(E2, 7));
c2 = [f | f <- fa2[,1]~, poldegree(f) == 3];
print("cubic factors of psi_7(E/l) over K: ", #c2);
M3arch = rnfequation(K, Pol(apply(c->Mod(c,Kpol), Vec(dualker)),'x));
print("archive M3 cyclic cubic over K (poly degree): ", poldegree(M3arch));
print("isomorphic to K(x) for a cubic factor of psi_7(E/l): ", [ nfisisom(polredbest(rnfequation(K, f)), polredbest(M3arch)) != 0 | f <- c2]);
M = nfinit(Mpol);
print("M degree ", poldegree(Mpol), " signature ", M.sign, " disc ", factor(abs(M.disc)));
zk = M.zk;
fn = "zk.txt"; system("rm -f zk.txt");
for(i=1,#zk, write1(fn, Str(zk[i]), if(i<#zk,"\n","")));
print("archive basis sha256 ", basis_sha_archive);
