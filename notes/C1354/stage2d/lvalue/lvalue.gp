\\ C1354 Stage 2d task 1: L(Sym^3 E, s) at the centre s = 2, E = 39a = [1,1,0,1,0].
default(parisizemax, 2*10^9);
default(threadsizemax, 2*10^9);
default(nbthreads, 8);
default(realprecision, 100);
E = ellinit([1,1,0,1,0]);
print("conductor E = ", ellglobalred(E)[1], "  a_3 = ", ellap(E,3), "  a_13 = ", ellap(E,13));
L = lfunsympow(E, 3);
print("Sym3 conductor = ", L[5], "  Vga = ", L[3], "  weight k = ", L[4], "  root number = ", L[6]);
print("lfunparams: ", lfunparams(L));
\\ local factors at 3 and 13 from the Euler product data
print("L(s) first coefficients: ", lfunan(L, 15));
Li = lfuninit(L, [2, 0, 0], 2);
print("lfuncheckfeq (log2 of error, more negative is better) = ", lfuncheckfeq(Li));
v0 = lfun(Li, 2);
v1 = lfun(Li, 2, 1);
v2 = lfun(Li, 2, 2);
print("L(2)   = ", v0);
print("L'(2)  = ", v1);
print("L''(2) = ", v2);
print("lfunorderzero = ", lfunorderzero(Li));
print("lfuncost (terms, bits) at 100 digits = ", lfuncost(L, [2,0,0], 2));
