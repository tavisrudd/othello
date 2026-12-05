\\ Run from the card's factor-base directory with PARI/GP 2.17.3.
default(nbthreads,1);
{
  my(cut=6177, pol=Pol(eval(readstr("../census/field_coefficients.txt")[1])));
  my(d=poldisc(pol), nf=nfinit(pol), counts=vector(cut));
  if(nf.disc!=-2^64*7^49*11^36 || nf.sign!=[6,21],error("wrong model"));
  forprime(p=2,cut,
    my(degrees);
    if(d%p,
      degrees=apply(poldegree,factormod(pol,p)[,1]),
      degrees=apply(v->v[4],idealprimedec(nf,p))
    );
    foreach(degrees,f, if(p^f<=cut, counts[p^f]++))
  );
  for(q=2,cut, if(counts[q],print(q," ",counts[q])));
}
