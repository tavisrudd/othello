\\ Independent small-footprint control at the registered fibre.
default(realprecision,33);
default(parisizemax,3000000000);
default(nbthreads,1);
E=ellinit([0,1,0,-3232,57620]); L=lfunsympow(E,3);
print("PARI version = ",version(),"; requested decimal precision = 33");
print("cost = ",lfuncost(L,[2,0,0],2));
iferr(v=lfun(L,2,2),failure,print("ERROR ",errname(failure));quit(1));
print("Lsecond_at_2 = ",v);
quit;
