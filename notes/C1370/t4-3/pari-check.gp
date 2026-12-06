\\ Replay: nix shell nixpkgs#pari --command gp -q notes/C1370/t4-3/pari-check.gp
\\ Numerical 100-digit cross-check only. No regulator or ratio is evaluated.
default(parisizemax, 1600000000);
default(threadsizemax, 32000000);
default(nbthreads, 1);
default(realprecision, 100);
print("PARI version = ",version());
E=ellinit([0,1,0,8,-448]);
print("case = t4-3; minimal_model = ",E[1..5]);
print("conductor_E = ",ellglobalred(E)[1]);
print("discriminant = ",E.disc);
for(i=1,3,p=[2,3,13][i];print("local p = ",p,"; elllocalred = ",elllocalred(E,p),"; ap = ",ellap(E,p)));
w=E.omega;
print("Neron_lattice = ",w);
print("u_plus = ",abs(w[1]));
print("u_minus = ",2*abs(imag(w[2])));
print("Re_w2_over_w1 = ",real(w[2])/w[1]);
print("Omega_DW_n3 = ",abs(w[1])*(2*abs(imag(w[2])))^3/(2*Pi));
L=lfunsympow(E,3);
print("Sym3 conductor = ",L[5],"; weight = ",L[4],"; sign = ",L[6]);
print("cost_terms_bits = ",lfuncost(L,[2,0,0],2));
\\ FE check alone uses 50 digits to stay inside the fixed 1.6 GB cap.
default(realprecision,50);
print("FE_log2_error = ",lfuncheckfeq(L));
default(realprecision,100);
Li=lfuninit(L,[2,0,0],2);
print("L_at_2 = ",lfun(Li,2));
print("Lprime_at_2 = ",lfun(Li,2,1));
print("Lsecond_at_2 = ",lfun(Li,2,2));
quit;
