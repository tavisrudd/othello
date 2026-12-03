\\ Run from the Othello root with PARI/GP 2.17.3.
ap_library_only=1;
read("notes/C1320/decet-progression.gp");

\\ Each nonzero support entry has valuation intercept + n * slope.
fl_cost(t)=2*hammingweight(bitand(t,15));
fl_slope(t)=hammingweight(t>>4);
fl_cut(B)={
  my(m=vecmin(apply(t->fl_slope(t[1]),B)),
     a=vecmin(apply(t->fl_cost(t[1])+valuation(t[3],2),
                    select(t->fl_slope(t[1])==m,B))),z=0);
  foreach(B,t,
    my(s=fl_slope(t[1]),v=fl_cost(t[1])+valuation(t[3],2));
    if(s>m,z=max(z,1+(a-v)\(s-m))));
  z
};
fl_res(B,n)={
  my(w=apply(t->fl_cost(t[1])+n*fl_slope(t[1])+valuation(t[3],2),B),
     m=vecmin(w),v=vector(1024));
  for(j=1,#B,if(w[j]==m,v[1+B[j][1]]=1));
  v
};
\\ Enumerate every unordered partition into nonempty even supports.
fl_parts(b)={
  if(!b,return([[]]));
  my(q=bitxor(b,bitand(b,b-1)),s=b,L=List());
  while(s,
    if(bitand(s,q) && hammingweight(s)%2==0,
      foreach(fl_parts(bitxor(b,s)),v,listput(L,concat([s],v))));
    s=bitand(s-1,b));
  Vec(L)
};
fl_rank(parts,ids,cols)={
  my(piv=vector(1024),r=0,chosen=List());
  foreach(parts,P,
    my(x=0);
    for(i=0,1023,
      my(ok=1);
      foreach(P,b,if(!cols[ids[b+1]][1+bitand(b,i)],ok=0;break));
      if(ok,x+=2^i));
    my(original=x);
    while(x,
      my(j=exponent(x)+1);
      if(piv[j],x=bitxor(x,piv[j]),
        piv[j]=x;r++;listput(chosen,original);break)));
  ap_require(matrank(Mod(matrix(1024,r,i,j,bittest(chosen[j],i-1)),2))==r,
             "independent modular matrix rank");
  r
};
fl_w(mask,n)={
  my(ds=vector(10,i,if(i<=4,2,n)),
     ans=sum(i=0,9,if(bittest(mask,i),ds[i+1],0)));
  for(i=0,9,for(j=i+1,9,
    if(bittest(mask,i)==bittest(mask,j),
      ans+=min(min(ds[i+1],ds[j+1]),valuation(j-i,2)))));
  ans
};
fl_main()={
  my(parts=fl_parts(1023),used=vecsort(Set(concat(parts))),ids=vector(1024));
  ap_deltas=vector(1024,i,ap_delta(i-1));
  for(i=1,#used,ids[used[i]+1]=i);
  my(blocks=apply(ap_block,used),cut=vecmax(apply(fl_cut,blocks)),
     ranks=vector(cut+1),
     w2=vector(1024,i,if(hammingweight(i-1)==4,fl_w(i-1,2),10^9)),
     w3=vector(1024,i,if(hammingweight(i-1)==4,fl_w(i-1,3),10^9)));
  ap_require(vecmin(w2)==18 && sum(i=1,1024,w2[i]==18)==36 &&
             vecmin(w3)==18 && sum(i=1,1024,w3[i]==18)==1 && w3[16]==18,
             "optimal four-set");
  ap_require(#parts==6556 && #used==511,"partition coverage");
  foreach(blocks,B,
    my(ms=vecmin(apply(t->fl_slope(t[1]),B)),
       a=vecmin(apply(t->fl_cost(t[1])+valuation(t[3],2),
                      select(t->fl_slope(t[1])==ms,B))));
    foreach(B,t,
      if(fl_slope(t[1])>ms,
        ap_require(fl_cost(t[1])+valuation(t[3],2)+cut*fl_slope(t[1])>
                   a+cut*ms,"strict stable tail"))));
  for(n=0,cut,
    my(cols=apply(B->fl_res(B,n),blocks));
    ranks[n+1]=fl_rank(parts,ids,cols));
  print("{\"depths\":[2,2,2,2,\"n\",\"n\",\"n\",\"n\",\"n\",\"n\"],\"partitions\":",
        #parts,",\"blocks\":",#used,",\"terminal_depth\":",cut,",\"ranks\":",ranks,"}")
};
iferr(fl_main(),err,print(err);quit(1));
quit;
