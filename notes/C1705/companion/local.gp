\\ Only the local input. Good prime counts and ball bounds use native Ergodis.
base=ellinit([0,-1,0,-77,289]);
{
forstep(d=-165,5,170,
  my(a=Vec(ellminimalmodel(ellinit(elltwist(base,coredisc(d)))))[1..5],
     E=ellinit(a),L=lfunsympow(E,5),v=Vec(L),primes=factor(abs(E.disc))[,1]);
  print(d," ",a," ",v[3..6]);
  for(i=1,#primes, my(p=primes[i]); print(p," ",Vecrev(Pol(1/lfuneuler(L,p),x))));
)
}
