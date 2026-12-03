\\ For each block, one nonzero maximal minor bounds the possible odd rank drops.
beginProfile(name, profile, target) = {
  rankName=name; rankProfile=profile; rankTarget=target;
  rankSum=0; rankOdd=Map();
};
checkBlock(columns) = {
  my(M=matconcat(apply(x->Col(x),columns)), pivots=matindexrank(Mod(M,65521)));
  my(r=#pivots[1], minor=abs(matdet(vecextract(M,pivots[1],pivots[2]))));
  if(!minor,error("zero pivot minor"));
  if(matrank(M)!=r,error("pivot prime lost rank in ",rankName,rankProfile));
  rankSum+=r;
  minor/=2^valuation(minor,2);
  foreach(factor(minor)[,1],p,
    if(!isprime(p),error("factorization returned a composite"));
    my(drop=r-matrank(Mod(M,p)), previous=0);
    if(drop, mapisdefined(rankOdd,p,&previous); mapput(rankOdd,p,previous+drop)));
};
endProfile() = {
  \\ The source's rational Hodge rank is an upper bound for modular ranks.
  if(rankSum!=rankTarget,error("incorrect generic rank in ",rankName,rankProfile));
  print("{\"model\":\"",rankName,"\",\"profile\":",rankProfile,",\"rank\":",rankSum,
    ",\"odd_rank_losses\":",apply(Vec,Vec(Mat(rankOdd)~)),"}");
};
