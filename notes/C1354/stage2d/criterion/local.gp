\\ C1354 Stage 2d task 4: local data and primitive periods of 39a1 for the Sym^3 criterion.
default(realprecision, 60);
E = ellinit([1,1,0,1,0]);
print("disc = ", E.disc, " = ", factor(E.disc), "  j = ", E.j);
print("Tamagawa c_3, c_13 = ", elllocalred(E,3)[4], ", ", elllocalred(E,13)[4], "  Kodaira: ", elllocalred(E,3)[2], ", ", elllocalred(E,13)[2]);
print("a_3, a_13 = ", ellap(E,3), ", ", ellap(E,13), "  torsion = ", elltors(E)[2]);
w = E.omega; print("omega (Neron dx/(2y+a1x+a3)) = ", w);
\\ real period lattice generator and imaginary period lattice generator
up = abs(w[1]); \\ w[1] real for disc < 0 in PARI's convention
print("w1 real? ", imag(w[1]), "  w2 = ", w[2]);
um = 2*abs(imag(w[2]));
print("u+ = ", up);
print("u- = ", um, "   (generator of Lambda cap iR; Lambda = Z w1 + Z w2, Re w2 = w1/2: ", real(w[2])/w[1], ")");
print("Omega3 = u+ u-^3 / (2 Pi) = ", up*um^3/(2*Pi));
print("E.area = ", E.area);
