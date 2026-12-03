\\ Exact quotient by all lower-degree Hodge products for the ten-direction family.
ap_library_only=1;
read("notes/C1320/decet-progression.gp");
ao_parts(b)={
  if(!b,return([[]]));
  my(i=valuation(b,2),t=b,L=List());
  while(t,
    if(bittest(t,i) && hammingweight(t)%2==0,
      foreach(ao_parts(bitxor(b,t)),rest,listput(L,concat([t],rest))));
    t=bitand(b,t-1));
  Vec(L)
};
ao_matrix(parts,words,cols)={matrix(#words,#parts,i,j,
  prod(k=1,#parts[j],my(b=parts[j][k]);cols[b][bitand(b,words[i])+1]))};
ao_words(b)={my(t=b,L=List());while(1,listput(L,t);if(!t,break);t=bitand(t-1,b));Vec(L)};
ao_exact(B,p,d)={
  my(e=vecmin(apply(t->t[2]*d+valuation(t[3],p),B)),v=vector(1024));
  foreach(B,t,v[t[1]+1]=p^(t[2]*d-e)*t[3]);v
};
ao_prime(p,small)={
  my(cut=ap_cutoff(ao_blocks,p),pool=concat([[1023]],select(P->#P>1,small)),
     proper=select(P->#P>1,small),low=List(),words=[0..1023],subcount=0);
  for(d=0,cut-1,
    my(c=vector(1023,b,if(ao_idx[b],ap_residues(ao_blocks[ao_idx[b]],p,d))),
       r=matrank(Mod(ao_matrix(proper,words,c),p)));
    ap_require(r==42,"early proper-product rank");listput(low,r));
  my(cols=vector(1023,b,if(ao_idx[b],ao_exact(ao_blocks[ao_idx[b]],p,cut))),
     res=vector(1023,b,if(ao_idx[b],lift(Mod(cols[b],p)))));
  foreach(ao_masks,b,if(b!=1023,
    my(r=hammingweight(b)/2,rank=matrank(Mod(ao_matrix(ao_parts(b),ao_words(b),res),p)));
    ap_require(rank==binomial(2*r,r)/(r+1),"proper support basis");subcount++));
  my(A=Mod(ao_matrix(pool,words,res),p),u=A[,1],row=select(i->u[i]!=0,[1..1024])[1],
     J=concat([1],Vec(matindexrank(A-u*(A[row,]/u[row]))[2])),
     basis=apply(j->pool[j],J),I=Vec(matindexrank(vecextract(A,[1..1024],J))[1]),
     tests=apply(i->i-1,I),D=ao_matrix(basis,tests,cols));
  ap_require(#basis==42 && valuation(matdet(D),p)==0,"basis containing full block");
  my(other=select(P->#P>1,ao_parts(1023)),coef=(D^-1)[1,]*ao_matrix(other,tests,cols),
     mins=vector(4,k,vecmin(apply(j->valuation(coef[j],p),select(j->#other[j]==k+1,[1..#other])))));
  ap_require(mins[1]==1 && vecmin(mins)==1,"terminal order");
  [p,cut,Vec(low),subcount,mins]
};
ao_main()={
  ap_deltas=vector(1024,i,ap_delta(i-1));ao_masks=select(b->hammingweight(b)%2==0,[1..1023]);
  ao_blocks=apply(ap_block,ao_masks);ao_idx=vector(1023);for(i=1,#ao_masks,ao_idx[ao_masks[i]]=i);
  my(small=read("notes/C1320/decet-progression-witnesses.json"),out=List());
  forprime(p=2,7,listput(out,ao_prime(p,small)));
  print("{\"prime_cutoff_early_ranks_proper_supports_minima\":",Vec(out),"}")
};
iferr(ao_main(),err,print(err);quit(1));quit;
