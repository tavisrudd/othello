\\ Fresh Gram matrix of T2 on the PARI integral basis of M (independent of archive code).
read("pol.gp");
default(parisizemax, 4*10^9);
\p 800
nf = nfinit(pol);
print("deg ", poldegree(nf.pol), " sig ", nf.sign, " pol unchanged ", nf.pol==pol);
zk = nf.zk;
\\ embeddings: all 48 complex roots
rts = polroots(pol);
print("nroots ", #rts);
E = matrix(48,48,i,j, subst(zk[j], variable(pol), rts[i]));
T = real(conj(E~)*E);
S = 2^20*T;
R = round(S);
D = S - R;
md = vecmax(apply(abs, concat(Vec(D))));
printf("max rounding delta %.9f\n", md);
G = R - 25*matid(48);
print("G symmetric ", G==G~);

s = ""; for(i=1,48, for(j=1,48, s = concat(s, Str(G[i,j], if(i==48&&j==48,""," "))))); write("G.txt", s);
\\ Gershgorin: E=S-R, lambda_min(S-G) >= 25 - max row sum |E|
mr = vecmax(vector(48,i, sum(j=1,48, abs(D[i,j]))));
printf("max row sum |E| %.6f  (< 25: %d)\n", mr, mr<25);
printf("min eigenvalue of 2^20 T2 - G (float) %.6f\n", vecmin(real(qfjacobi(S-G)[1])));
