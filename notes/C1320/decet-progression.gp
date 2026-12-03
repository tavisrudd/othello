\\ Run from the Othello root with PARI/GP 2.17.3.
ap_require(ok,msg)=if(!ok,error(msg));
ap_indices(b)=select(i->bittest(b,i),[0..9]);
ap_delta(b)={my(u=ap_indices(b));prod(i=1,#u,prod(j=i+1,#u,u[j]-u[i]))};

\\ The basis at slot i is (1,i) and (0,1) before depth weighting.
ap_value(b,t)={
  my(r=hammingweight(b)/2,j=hammingweight(t),c=bitxor(b,t));
  if(j!=r && j!=r-1,return(0));
  my(sign=sum(i=0,9,bittest(t,i)*hammingweight(c>>(i+1))));
  if(j==r-1,sign+=r-1);
  (-1)^sign*ap_deltas[t+1]*ap_deltas[c+1]
};
ap_direct(b,t)={
  my(u=ap_indices(b),r=#u/2);
  matdet(matrix(2*r,2*r,i,j,
    my(a=u[i],v=bittest(t,a));
    a^((j-1)%r)*if(j<=r,1-v,if(v,1,a))))
};
ap_block(b)={
  my(t=b,L=List());
  while(1,
    my(v=ap_value(b,t));
    ap_require(v==ap_direct(b,t),"block determinant expansion");
    if(v,listput(L,[t,hammingweight(t),v]));
    if(!t,break);t=bitand(t-1,b));
  Vec(L)
};
ap_cutoff(blocks,p)={
  my(cut=0);
  foreach(blocks,B,
    my(a=vecmin(apply(t->t[2],B)),
       low=select(t->t[2]==a,B),high=select(t->t[2]==a+1,B));
    cut=max(cut,1+vecmin(apply(t->valuation(t[3],p),low))
                 -vecmin(apply(t->valuation(t[3],p),high))));
  cut
};
ap_residues(B,p,d)={
  my(w=apply(t->d*t[2]+valuation(t[3],p),B),k=vecmin(w),v=vector(1024));
  for(j=1,#B,if(w[j]==k,
    my(a=B[j][3]);v[1+B[j][1]]=lift(Mod(a/p^valuation(a,p),p))));
  v
};
ap_rank(parts,ids,blocks,p,d)={
  my(col=apply(B->ap_residues(B,p,d),blocks));
  matrank(Mod(matrix(1024,#parts,i,j,
    prod(k=1,#parts[j],my(b=parts[j][k]);col[ids[b+1]][1+bitand(b,i-1)])),p))
};
ap_main()={
  my(parts=read("notes/C1320/decet-progression-witnesses.json"),
     used=vecsort(Set(concat(parts))),ids=vector(1024),log=List());
  foreach(parts,P,
    my(s=0);foreach(P,b,
      ap_require(b>0 && b<=1023 && hammingweight(b)%2==0 && !bitand(s,b),"partition");
      s=bitor(s,b));ap_require(s==1023,"partition coverage"));
  ap_deltas=vector(1024,i,ap_delta(i-1));for(i=1,#used,ids[used[i]+1]=i);
  my(blocks=apply(ap_block,used));
  forprime(p=2,7,
    my(cut=ap_cutoff(blocks,p),ranks=vector(cut+1,i,ap_rank(parts,ids,blocks,p,i-1)));
    ap_require(vecmin(ranks)==42 && vecmax(ranks)==42,"separation rank");
    listput(log,[p,cut,ranks]));
  print("{\"partitions\":",#parts,",\"distinct_blocks\":",#used,",\"prime_cutoff_ranks\":",Vec(log),"}")
};
if(ap_library_only!=1,iferr(ap_main(),err,print(err);quit(1));quit);
