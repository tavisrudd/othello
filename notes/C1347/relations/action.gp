\\ Permute the 807 ideals in PARI 2.17.3's internal (pre-HNF) factor-base order.
default(nbthreads,1);
read("../class48/fields.gp");
{
  my(nf=M48model,pol=nf.pol);
  if(nf.sign!=[6,21] || nf.disc!=-2^64*7^49*11^36,error("field identity"));
  my(autos=nfgaloisconj(nf), gen=0, id=Mod(x,pol));
  if(#autos!=6,error("automorphism count"));
  for(i=1,#autos,
    my(s=Mod(autos[i],pol), v=id, ord=0);
    for(j=1,6,v=subst(lift(v),x,s);if(v==id,ord=j;break));
    if(ord==6,gen=autos[i];break)
  );
  if(!gen,error("cyclic generator missing"));
  my(perm=List(), cut=6177, offset=0);
  forprime(p=2,cut,
    my(f=logint(cut,p), ps=idealprimedec(nf,p,f));
    for(i=1,#ps,
      print("ideal ",offset+i," ",ps[i][1..4]);
      my(img=nfgaloisapply(nf,gen,nfbasistoalg(nf,ps[i][2])));
      my(js=select(j->idealval(nf,img,ps[j])>0,[1..#ps]));
      if(#js!=1,error("prime permutation",p,i,js));
      listput(perm,offset+js[1])
    );
    offset+=#ps
  );
  my(a=Vec(perm));
  if(offset!=807 || vecsort(a)!=[1..807] || permorder(Vecsmall(a))!=6,error("permutation identity"));
  print("generator ",Vec(gen));
  print("permutation ",a);
}
