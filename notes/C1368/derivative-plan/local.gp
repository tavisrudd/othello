a=[0,0,0,26136,20555964]; E=ellinit(a); L=lfunsympow(E,5); g=lfunparams(L);
print("m 5"); print("conductor ",g[1]); print("root_number ",L[6]); print("gamma ",strjoin(apply(s->Str(s),g[3]),","));
{
  my(primes=factor(E.disc)[,1]);
  for(i=1,#primes,my(p=primes[i]);if(p>1,
    my(poly=Pol(1/lfuneuler(L,p),x));
    print("bad ",p," ",strjoin(apply(s->Str(s),Vecrev(poly)),","))));
}
print("provenance PARI/GP ",version()," lfunsympow(ellinit(",a,"), 5)");
quit;
