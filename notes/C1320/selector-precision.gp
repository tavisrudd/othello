\\ Recursively enumerate every even partition, reusing one per selector.
sel_parts(T) = {
  if(!#T, return([[]]));
  my(out = List(),tail = if(#T==1,[],T[2..#T]));
  forstep(k=1,#tail,2,forsubset([#tail,k],indices,
    my(B = concat([T[1]],vecextract(tail,Vec(indices))));
    foreach(sel_parts(setminus(T,B)),P,listput(out,concat([B],P)))
  ));
  Vec(out)
};
sel_word(P) = {
  my(w = 0);
  foreach(P,B,for(i=1,#B/2-1,w += 2^(B[i]-1)));
  w
};
sel_block(T,B,w) = {
  my(key = [vecextract(T,B),sum(i=1,#B,bittest(w,B[i]-1)*2^(i-1))],v);
  if(mapisdefined(block_cache,key,&v),return(v));
  my(r = #B/2, a = hammingweight(key[2]));
  v = if(a<r-1 || a>r,0,matdet(matrix(2*r,2*r,i,j,
    my(t=T[B[i]],second=bittest(w,B[i]-1));
    t^((j-1)%r)*if(j<=r,1-second,if(second,1,t))
  )));
  mapput(block_cache,key,v); v
};
sel_precision(T) = {
  my(partitions = Map());
  foreach(sel_parts([1..#T]),P,
    my(w = sel_word(P)); if(!mapisdefined(partitions,w),mapput(partitions,w,P)));
  my(entries = Mat(partitions), n = matsize(entries)[1]);
  if(n!=binomial(#T,#T/2)/(#T/2+1),error("selector count"));
  my(M = matrix(n,n,i,j,
    my(P = entries[j,2]);prod(k=1,#P,sel_block(T,P[k],entries[i,1]))));
  my(inv = M^-1);
  for(i=1,n,for(j=1,n,if(inv[i,j],
    for(k=1,#T,if(hammingweight(entries[i,1]>>(k-1))<hammingweight(entries[j,1]>>(k-1)),
      error("inverse escapes suffix order"))))));
  my(den = denominator(inv));
  apply(p->valuation(den,p),[2,3,5,7])
};
sel_profile(order) = {
  local(block_cache = Map());
  my(proper = [0,0,0,0], total);
  forstep(k=2,10,2,forsubset([10,k],q,
    my(e = sel_precision(vecextract(order,Vec(q))));
    if(k==10,total=e,for(i=1,4,proper[i]=max(proper[i],e[i])))
  ));
  [proper,total]
};
sel_run() = {
  print(concat([6],sel_profile(concat([6..9],[0..5]))));
  print(concat([4],sel_profile([0..9])));
  my(groups=[[0..2],[3..5],[6..9]]);
  for(i=1,6,my(sequence=Vec(numtoperm(3,i-1)));
    print(concat([sequence],sel_profile(concat(apply(j->groups[j],sequence)))))
  )
};
iferr(sel_run(),err,print(err);quit(1));
quit;
