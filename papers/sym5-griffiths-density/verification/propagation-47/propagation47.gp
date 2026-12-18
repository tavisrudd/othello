\\ Second route, in PARI/GP, for the finite facts of propagation47.py.
\\ Uses PARI's polynomial algebra, factor, ellglobalred, ellap, ellcard, polrootsmod
\\ and kronecker; shares no code with propagation47.py. From the paper root:
\\   nix develop "path:$PWD#detector" -c sh -c \
\\     'gp -q -f verification/propagation-47/propagation47.gp </dev/null'
\\ prints the text of propagation47-gp.txt.

J3(t) = (t+27)*(t+3)^3/t;
J1(t) = (t+27)*(t+243)^3/t^3;
R(t) = my(d = t-5); ellinit([0,0,0,-27*d^2*(t+3)*(t+27), 54*d^3*(t+27)*(t^2+18*t-27)]);
QJ(J) = (x+27)*(x+243)^3 - J*x^3;
dl(y) = -2*(y-5)*(y^2-486*y-19683)/(y+243);

print("identity J3: ", J3(t) - 1728 == (t^2+18*t-27)^2/t);
print("identity J1: ", J1(t) - 1728 == (t^2-486*t-19683)^2/t^3);
print("identity v: ", subst((1728 - J3(t))/3, t, -3*c^2) == ((9*c^4-54*c^2-27)/(3*c))^2);

c0 = 21; t0 = -3*c0^2; v0 = (t0^2+18*t0-27)/(3*c0);
print("t0: ", t0, "  t0 mod 47: ", t0 % 47, "  v0: ", v0);
print("J3(t0): ", J3(t0), "  equals 1728-3v0^2: ", J3(t0) == 1728 - 3*v0^2);
print("factor J3(t0): ", factor(numerator(J3(t0))), " / ", factor(denominator(J3(t0))));
print("factor t0, t0+27, t0-5, t0+3: ", factor(t0), factor(t0+27), factor(t0-5), factor(t0+3));
J = J1(t0); J15 = J1(5);
print("J1(t0): ", J, "  J1(5): ", J15);
print("factor num(J1(t0)-J1(5)): ", factor(numerator(J - J15)));
E = R(t0);
print("bad primes of R_t0: ", factor(ellglobalred(E)[1])[,1]~, "  conductor: ", ellglobalred(E)[1]);
print("squarefree part of disc R_t0: ", core(E.disc), "  of t0: ", core(t0));

p = 47;
print("a_47(R_40): ", ellap(R(40), p), "  47 mod 4: ", p % 4);
print("roots of the cubic of R_40 mod 47: ", #polrootsmod(x^3 + R(40).a4*x + R(40).a6, p));
Jb = Mod(J1(40), p);
print("J1(40), J1(5), 1728 mod 47: ", [lift(Jb), lift(Mod(J15,p)), 1728 % p]);
print("roots of Q_J mod 47: ", lift(polrootsmod(QJ(lift(Jb)), p)), "  729/23 mod 47: ", lift(Mod(729,p)/23));
print("kronecker(40,47), kronecker(-3,47): ", [kronecker(40,p), kronecker(-3,p)]);
y0b = lift(Mod(729,p)/23);
s1 = kronecker(lift(5*Jb*(Jb - Mod(J15,p))), p);
s2 = kronecker(lift(Mod(dl(40),p)*Mod(dl(y0b),p)), p);
print("sibling sign factors at 47: ", [s1, s2]);
g = ffgen([p,2], 'a);
cub = divrem(Mod(1,p)*QJ(lift(Jb)), Mod(1,p)*(x-40)*(x-y0b));
if(cub[2] != 0, error("Q_J not divisible"));
ii = sqrt(-1 + 0*g);
cubl = lift(cub[1]) * (1 + 0*g);
rr = [];
for(u0 = 0, p-1, for(u1 = 1, p-1, my(u = u0 + u1*ii); if(subst(cubl, x, u) == 0, rr = concat(rr, [[u0, u1]]))));
print("sibling roots u0+u1*i: ", rr);
sib = rr[1][1] + rr[1][2]*ii;
Es = ellinit([0,0,0,-27*(sib-5)^2*(sib+3)*(sib+27), 54*(sib-5)^3*(sib+27)*(sib^2+18*sib-27)], g);
print("#R_sibling(F_47^2): ", ellcard(Es), "  p^2+1+(a^2-2p): ", p^2+1+(36-2*p));
print("v mod 47 with 1728-3v^2 = J3(40): ", select(v -> (1728-3*v^2-J3(Mod(40,p))) == 0, vector(p, i, i-1)));
print("v0 mod 47: ", lift(Mod(numerator(v0),p)/denominator(v0)));

q = 23;
print("at 23: J1(9), J1(5), J3(9), a_23(R_9), 23 mod 4: ", [lift(Mod(J1(9),q)), lift(Mod(J15,q)), lift(Mod(J3(9),q)), ellap(R(9), q), q % 4]);
q = 53; a53 = ellap(R(2), q);
print("at 53: J1(2), J1(5), J3(2), a_53(R_2), 53 mod 4, (a^2-4p) mod 7: ", [lift(Mod(J1(2),q)), lift(Mod(J15,q)), lift(Mod(J3(2),q)), a53, q % 4, (a53^2 - 4*q) % 7]);

\\ For each unit d mod p: does 1728 - d v^2 = J3(w) have a simple root mod p?
crit(p, w, sgn) = {
  my(T = J3(Mod(w,p)), ok = 1, good = []);
  for(d = 1, p-1,
    my(simple = 0);
    for(v = 0, p-1, if(1728 - d*v^2 - T == 0 && Mod(2*d*v, p) != 0, simple = 1));
    if(simple != (kronecker(-d, p) == sgn), ok = 0);
    if(simple, good = concat(good, d)));
  [lift(1728 - T), kronecker(lift(1728 - T), p), ok, good];
}
print("criterion at 23 (-d square): ", crit(23, 9, 1));
print("criterion at 47 (-d non-square): ", crit(47, 40, -1));
print("criterion at 53 (-d non-square, i.e. 2d square): ", crit(53, 2, -1));

cm = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000, 16581375, -884736000, -147197952000, -262537412640768000];
print("CM j of the form 1728-3v^2, v rational: ", select(j -> issquare((1728-j)/3), cm));
E0 = ellinit([0,-1,0,-77,289]);
print("E_0 = 176c2: conductor ", ellglobalred(E0)[1], "  squarefree part of disc: ", core(E0.disc));
quit;
