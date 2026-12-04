\\ Fresh recomputation (manuscript formulas only) of Table tab:transport,
\\ the detector dot products of Table tab:raw, the Lefschetz counts of
\\ Section 7 ("Fixed lines"), and the three minors of prop:independence.
\\ Run: gp -q transport.gp
default(parisize, 10^8);
\\ ---- curves of Section 2 ----
Rz(z) = my(d = z - 5); [-27*d^2*(z+3)*(z+27), 54*d^3*(z+27)*(z^2+18*z-27)];
Ez(z) = my(d = z - 5); [-27*d^2*(z+27)*(z+243), 54*d^3*(z+27)*(z^2-486*z-19683)];
EQ = ellinit([0,-1,0,-77,289]);
\\ lexicographic order of affine points (x,y) with 0<=x,y<p
lexpts(e, p) = my(L = List()); for(x = 0, p-1, for(y = 0, p-1, if(Mod(y,p)^2 == Mod(x,p)^3*Mod(1,p) + e.a2*x^2 + e.a4*x + e.a6, listput(L, [Mod(x,p), Mod(y,p)])))); Vec(L);
firstorder(e, p, n) = my(P = lexpts(e, p)); for(i = 1, #P, if(ellorder(e, P[i]) == n, return(P[i]))); error("none");
\\ discrete log of Q to base G in cyclic group of order 7
dlog7(e, G, Q) = for(k = 0, 6, if(ellmul(e, G, k) == Q, return(k))); error("not in <G>");
\\ hand-written Velu 3-isogeny on y^2=x^3+Ax+B with kernel x-coordinate x0
velu3(A, B, x0) = my(gx = 3*x0^2 + A, u = 4*(x0^3 + A*x0 + B), v = 2*gx, w = u + x0*v); [A - 5*v, B - 7*w, v, u];
velumap(V, x0, P) = my(X = P[1], Y = P[2], t = X - x0); [X + V[3]/t + V[4]/t^2, Y*(1 - V[3]/t^2 - 2*V[4]/t^3)];
\\ ---- symbolic identities (Lemma lem:models and phi_z codomain) ----
{
  my(z = 'z, d = z - 5, R = Rz(z), V = velu3(R[1], R[2], 3*d*(z+27)), E = Ez(z));
  print("velu codomain of R_z == E_z (A,B): ", [V[1] - E[1], V[2] - E[2]] == [0,0]);
  print("kernel x0 is 3-division root: ", subst(elldivpol(ellinit([0,0,0,R[1],R[2]]), 3), 'x, 3*d*(z+27)) == 0);
  my(e11 = ellinit(concat([0,0,0], Ez(-11))), k0 = ellchangecurve(e11, [24, -192, 0, 0]));
  print("kappa_0: E_{-11} -> E is (x,y)->((x+192)/576,y/13824): ", k0[1..5] == EQ[1..5]);
  my(del = 9*(5*z - 729)/(z^2*(z-5)), Rw = Rz(729/z));
  print("R_{729/z} = twist of E_z by delta: ", [Rw[1] - del^2*E[1], Rw[2] - del^3*E[2]] == [0,0]);
  my(c = -21/11); print("delta(-11) = c^2: ", subst(del, z, -11) == c^2);
}
\\ ---- Table tab:transport ----
logs = Map();
{
  my(c = -21/11, rawlast = [[23,"z",0],[23,"w",4],[97,"z",5],[97,"w",0],[653,"z",1],[653,"w",2]]);
  for(k = 1, #rawlast, my(p = rawlast[k][1], src = rawlast[k][2], lR = rawlast[k][3]);
    my(z = Mod(-11, p), zz = if(src == "z", z, 729/z), C = Rz(zz), eR = ellinit([0,0,0,C[1],C[2]]*Mod(1,p)));
    my(n = ellcard(eR), G = firstorder(eR, p, n), ee = chinese(Mod(1,7), Mod(0, n/7)), T1 = ellmul(eR, G, lift(ee)));
    my(img);
    if(src == "z", my(d = z - 5, V = velu3(C[1], C[2], 3*d*(z+27)), P = velumap(V, 3*d*(z+27), T1)); img = [(P[1]+192)/576, P[2]/13824],
                   my(cc = Mod(c, p), P = [T1[1]/cc^2, T1[2]/cc^3]); img = [(P[1]+192)/576, P[2]/13824]);
    my(eE = ellinit(EQ, p), Gp = firstorder(eE, p, 7), mu = dlog7(eE, Gp, img));
    my(val = if(src == "z", 9*mu*lR, mu*lR) % 7);
    print(p, " ", src, " R: y^2=x^3+", lift(C[1]), "x+", lift(C[2]), " n=", n, " cyc=", #ellgroup(eR) == 1,
          " G_R=", lift(G), " T1=", lift(T1), " tau(T1)=", lift(img), " onE=", ellisoncurve(eE, img), " mu=", mu,
          " l_R=", lR, "->", val, " G_p=", lift(Gp), " #E=", ellcard(eE), " point=", lift(ellmul(eE, Gp, val)));
    mapput(logs, [p, src], val));
}
\\ ---- minors ----
{
  my(M = [mapget(logs,[23,"z"]), mapget(logs,[23,"w"]); mapget(logs,[97,"z"]), mapget(logs,[97,"w"]); mapget(logs,[653,"z"]), mapget(logs,[653,"w"])]);
  print("log matrix rows (A,B): ", M);
  print("minors (23,97),(23,653),(97,653) mod 7: ", [(M[1,1]*M[2,2]-M[1,2]*M[2,1]) % 7, (M[1,1]*M[3,2]-M[1,2]*M[3,1]) % 7, (M[2,1]*M[3,2]-M[2,2]*M[3,1]) % 7]);
}
\\ ---- detector dot products of Table tab:raw ----
{
  my(h2 = [5,5,2,0,1], h6 = [0,2,2,5,3]);
  my(rows = [[23,9,[3,4,5,4,4],0],[23,-9,[1,4,3,2,4],0],[23,3,[3,3,5,5,6],4],[23,-3,[0,3,2,2,6],4],
             [97,38,[0,0,5,4,1],5],[97,-38,[0,0,3,2,1],5],[97,39,[0,0,5,1,2],0],[97,-39,[0,0,6,2,2],0],
             [653,51,[6,0,0,5,6],1],[653,-51,[1,0,2,0,6],1],[653,231,[6,0,1,4,5],2],[653,-231,[1,0,3,6,5],2]]);
  for(k = 1, #rows, my(R = rows[k], h = if(R[1] % 7 == 2, h2, h6), v = (8*h*R[3]~) % 7, rel = R[3][1] + 3*R[3][2] + 3*R[3][3] + 3*R[3][4]);
    print("tab:raw p=", R[1], " s=", R[2], " 8h.r=", v, " table=", R[4], " ok=", v == R[4], if(R[1] % 7 == 2, Str(" r1+3r2+3r3+3r4 mod 7=", rel % 7), "")));
}
\\ ---- Lefschetz counts, Section 7 ----
chi(n) = n - 1;   \\ character of W from number of fixed points on P^1(F_5)
lef(p, a, f1, f2) = 1 + p^2 - (1+p)*a*chi(f1) + (a^2*chi(f1)^2 - (a^2 - 2*p)*chi(f2))/2;
{
  \\ fixed points of h and h^2 for classes 1, involution, 5-cycle, 5-cycle', 3-cycle on six points
  my(cls = [["1",6,6],["h2",2,6],["h5",1,1],["h5'",1,1],["h3",0,0]]);
  foreach([23,97,653], p, foreach(["z","w"], src,
    my(z = Mod(-11,p), C = Rz(if(src == "z", z, 729/z)), a = ellap(ellinit([0,0,0,C[1],C[2]]*Mod(1,p))));
    print("Lefschetz p=", p, " src=", src, " a_p(R)=", a, " counts [1,h2,h5,h5',h3]=", vector(5, j, lef(p, a, cls[j][2], cls[j][3])))));
}
