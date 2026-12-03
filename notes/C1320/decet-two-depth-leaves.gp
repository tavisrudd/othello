\\ Run from the Othello root with PARI/GP 2.17.3.
ap_library_only=1;
read("notes/C1320/decet-progression.gp");

td_parts(b)={
  if(!b,return([[]]));
  my(low=2^valuation(b,2),s=b,L=List());
  while(s,
    if(bitand(s,low) && hammingweight(s)%2==0,
      foreach(td_parts(bitxor(b,s)),v,listput(L,concat([s],v))));
    s=bitand(s-1,b));
  Vec(L)
};

td_words(block,deep)={
  apply(t->[t[1],2*hammingweight(bitand(t[1],15))+valuation(t[3],2),
    hammingweight(t[1]>>4),hammingweight(bitand(t[1],deep))],block)
};

td_joint(words)={
  my(b=vecmin(apply(t->t[3],words)),d=vecmin(apply(t->t[4],words)),
     joint=select(t->t[3]==b && t[4]==d,words));
  ap_require(#joint>0,"joint minimum");
  vecmin(apply(t->t[2],joint))
};

td_res(words,s,g)={
  my(cost=apply(t->t[2]+s*t[3]+g*t[4],words),m=vecmin(cost));
  sum(i=1,#words,if(cost[i]==m,2^words[i][1],0))
};

\\ Bit j records word j. Multiplication is a Cartesian product on
\\ disjoint supports, so a shift by j inserts the selected word.
td_product(x,y)={
  if(hammingweight(x)<hammingweight(y),my(z=x);x=y;y=z);
  my(z=0);
  while(y,
    my(j=valuation(y,2));
    z=bitor(z,x<<j);y-=2^j);
  z
};

td_rank(parts,cols)={
  my(pivots=vector(1024),r=0,selected=List(),proper=-1);
  foreach(parts,P,
    if(#P==1,proper=r);
    my(x=1);
    foreach(P,b,x=td_product(x,cols[b+1]));
    while(x,
      my(j=exponent(x)+1);
      if(pivots[j],x=bitxor(x,pivots[j]),
        pivots[j]=x;r++;listput(selected,P);break));
    if(r==42,if(proper<0,proper=r);break));
  my(direct=matrix(1024,r,i,j,
    prod(k=1,#selected[j],
      my(b=selected[j][k]);bittest(cols[b+1],bitand(i-1,b)))));
  ap_require(matrank(Mod(direct,2))==r,
    "independent entrywise matrix rank of selected columns");
  [proper,r]
};

td_order(parts,blocks,used,deep)={
  my(words=apply(B->td_words(B,deep),blocks),H=vecmax(apply(td_joint,words)),
     ranks=matrix(H+2,H+2),signatures=Map(),cols=vector(1024));
  for(s=0,H+1,for(g=0,H+1,
    my(key=apply(B->td_res(B,s,g),words),r);
    if(mapisdefined(signatures,key,&r),,
      for(i=1,#used,cols[used[i]+1]=key[i]);
      r=td_rank(parts,cols);mapput(signatures,key,r));
    ap_require(r==[42,42],"proper products span");
    ranks[s+1,g+1]=r[1]));
  [H,#signatures,matsize(ranks),vecmin(concat(apply(Vec,Vec(ranks)))),vecmax(concat(apply(Vec,Vec(ranks))))]
};

td_w3(mask)={
  my(depths=vector(10,i,if(i<=4,2,3)),
     cost=sum(i=0,9,if(bittest(mask,i),depths[i+1],0)));
  for(i=0,9,for(j=i+1,9,
    if(bittest(mask,i)==bittest(mask,j),
      cost+=min(min(depths[i+1],depths[j+1]),valuation(j-i,2)))));
  cost
};

td_main()={
  my(parts=td_parts(1023),used=vecsort(Set(concat(parts))));
  parts=vecsort(parts,P->-#P);
  ap_deltas=vector(1024,i,ap_delta(i-1));
  my(blocks=apply(ap_block,used),
     candidates=select(b->hammingweight(b)==4,[0..1023]),
     costs=apply(td_w3,candidates));
  ap_require(vecmin(costs)==18 && select(b->td_w3(b)==18,candidates)==[15],
    "unique minimizing four-set at depths three");
  ap_require(#parts==6556 && #Set(parts)==#parts && #used==511,
    "partition coverage");
  foreach(parts,P,
    my(s=0);
    foreach(P,b,
      ap_require(b && hammingweight(b)%2==0 && !bitand(s,b),"disjoint even blocks");
      s=bitor(s,b));
    ap_require(s==1023,"partition covers ten slots"));
  my(forward=td_order(parts,blocks,used,896),
     reverse=td_order(parts,blocks,used,112));
  print("{\"partitions\":",#parts,",\"blocks\":",#used,
    ",\"unique_optimal_four_set_at_3_3\":15,\"optimal_cost\":18",
    ",\"order_fields\":[\"intercept_bound\",\"distinct_signatures\",\"tile_dimensions\",\"min_proper_rank\",\"max_proper_rank\"]",
    ",\"shallow_4_6\":",forward,",\"shallow_7_9\":",reverse,"}")
};
iferr(td_main(),err,print(err);quit(1));
quit;
