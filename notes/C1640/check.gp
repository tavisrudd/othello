\\ E' is the -1 twist of 176c2. PARI uses a discriminant for twisting.
E=ellinit([0,1,0,-77,-289]);
T=ellminimalmodel(elltwist(E,12));
L=lfunsympow(T,5);
print(T[1..5]);
print(lfunparams(L));
print(L[6]);
forprime(p=2,11,if(66%p==0,print(p," ",lfuneuler(L,p))));
