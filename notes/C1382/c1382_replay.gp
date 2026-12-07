\\ C1382 independent replay in PARI/GP of the load-bearing finite facts.
\\ Replay (repository root):
\\   nix develop ./papers/sym5-griffiths-density#detector --command \
\\     gp -q -f notes/C1382/c1382_replay.gp > notes/C1382/c1382_replay.txt
\\ Uses PARI's own polynomial algebra, ellap/ellcard and factor; shares no code
\\ with c1382_checks.py.

J3(t) = (t+27)*(t+3)^3/t;
J1(t) = (t+27)*(t+243)^3/t^3;
R(t) = my(d = t-5); ellinit([0,0,0,-27*d^2*(t+3)*(t+27), 54*d^3*(t+27)*(t^2+18*t-27)]);
QJ(J) = (x+27)*(x+243)^3 - J*x^3;
dl(y) = -2*(y-5)*(y^2-486*y-19683)/(y+243);

print("identity_J3: ", J3(t) - 1728 == (t^2+18*t-27)^2/t);
print("identity_J1: ", J1(t) - 1728 == (t^2-486*t-19683)^2/t^3);
print("identity_v: ", subst((1728 - J3(t))/3, t, -3*c^2) == ((9*c^4-54*c^2-27)/(3*c))^2);

c0 = 21; t0 = -3*c0^2; v0 = (t0^2+18*t0-27)/(3*c0);
print("t0: ", t0, "  t0 mod 47: ", t0 % 47, "  v0: ", v0);
print("J3(t0): ", J3(t0), "  = 1728-3v0^2: ", J3(t0) == 1728 - 3*v0^2);
print("factor J3(t0): ", factor(numerator(J3(t0))), " / ", factor(denominator(J3(t0))));
J = J1(t0); J15 = J1(5);
print("J1(t0): ", J, "  J1(5): ", J15);
print("factor num(J1(t0)-J1(5)): ", factor(numerator(J - J15)));
E = R(t0);
print("bad primes of R_t0 (minimal model): ", factor(ellglobalred(E)[1])[,1]~, "  conductor: ", ellglobalred(E)[1]);

\\ facts at 47
p = 47;
E40 = R(Mod(40,p));
print("a_47(R_40): ", ellap(R(40), p), "  47 mod 4: ", p % 4);
Jb = Mod(J1(40), p);
print("J1(40) mod 47: ", lift(Jb), "  J1(5) mod 47: ", lift(Mod(J15,p)), "  1728 mod 47: ", 1728 % p);
rts = polrootsmod(QJ(lift(Jb)), p);
print("roots of Q_J mod 47: ", lift(rts));
y0b = Mod(729,p)/23;
s1 = kronecker(lift(5*Jb*(Jb - Mod(J15,p))), p);
s2 = kronecker(lift(Mod(dl(40),p)*Mod(dl(lift(y0b)),p)), p);
print("legendre factors: ", [s1, s2], "  varsigma: ", s1*s2);
g = ffgen([p,2], 'a);
cub = divrem(Mod(1,p)*QJ(lift(Jb)), Mod(1,p)*(x-40)*(x-lift(y0b)));
if(cub[2] != 0, error("Q_J not divisible"));
cub = cub[1];
ii = sqrt(-1 + 0*g);
cubl = lift(cub) * (1 + 0*g);
rr = [];
for(u0 = 0, p-1, for(u1 = 1, p-1, my(u = u0 + u1*ii); if(subst(cubl, x, u) == 0, rr = concat(rr, [[u0, u1]]))));
print("sibling roots u0+u1*i in F_47[i]: ", rr);
sib = rr[1][1] + rr[1][2]*ii;
Es = ellinit([0,0,0,-27*(sib-5)^2*(sib+3)*(sib+27), 54*(sib-5)^3*(sib+27)*(sib^2+18*sib-27)], g);
print("#R_sibling(F_47^2): ", ellcard(Es), "  expected p^2+1+(a^2-2p): ", p^2+1+(36-2*p));
print("v residues mod 47 with 1728-3v^2 = J3(40): ", select(v -> (1728-3*v^2-J3(Mod(40,p))) == 0, vector(p, i, i-1)));
print("v0 mod 47: ", lift(Mod(numerator(v0),p)/denominator(v0)));

\\ CM members of the family j = 1728 - 3 v^2
cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000, 16581375, -884736000, -147197952000, -262537412640768000];
print("CM j = 1728-3v^2 with v rational: ", select(j -> issquare((1728-j)/3), cm));
quit;
