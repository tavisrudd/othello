\\ For each block, one nonzero maximal minor bounds the possible odd rank drops.
beginProfile(name, profile, target) = {
  rankName=name; rankProfile=profile; rankTarget=target;
  rankSum=0; rankOdd=Map();
};
checkBlock(grade, columns) = {
  my(M=matconcat(apply(x->Col(x),columns)), pivots=matindexrank(Mod(M,65521)));
  my(r=#pivots[1], det=matdet(vecextract(M,pivots[1],pivots[2])));
  if(!det,error("zero pivot minor"));
  if(matrank(M)!=r,error("pivot prime lost rank in ",rankName,rankProfile));
  rankSum+=r;
  my(minor=abs(det), twos=valuation(minor,2), factors=factor(minor/2^twos), odd=List());
  if(twos, factors=matconcat([[2,twos];factors]));
  foreach(factors[,1],p,
    if(!isprime(p),error("factorization returned a composite"));
    if(p==2,next);
    my(pRank=matrank(Mod(M,p)), drop=r-pRank, previous=0);
    listput(odd,[p,pRank]);
    if(drop, mapisdefined(rankOdd,p,&previous); mapput(rankOdd,p,previous+drop)));
  print("{\"model\":\"",rankName,"\",\"profile\":",rankProfile,",\"grade\":",grade,
    ",\"dimensions\":",matsize(M),",\"rank\":",r,",\"minor_rows\":",Vec(pivots[1]),
    ",\"minor_columns\":",Vec(pivots[2]),",\"minor_det\":",det,
    ",\"factorization\":",apply(Vec,Vec(factors~)),",\"odd_ranks\":",Vec(odd),"}");
};
endProfile() = {
  \\ The source's rational Hodge rank is an upper bound for modular ranks.
  if(rankSum!=rankTarget,error("incorrect generic rank in ",rankName,rankProfile));
  print("{\"model\":\"",rankName,"\",\"profile\":",rankProfile,",\"rank\":",rankSum,
    ",\"odd_rank_losses\":",apply(Vec,Vec(Mat(rankOdd)~)),"}");
};
