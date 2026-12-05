\\ Reconstruct the compositum from the two primitive units of the marked descent.
f16=Polrev([1,68,2276,12012,93380,4238948,-99217636,374399596,334140022,374399596,-99217636,4238948,93380,12012,2276,68,1]);
f24=Polrev([1,90,2978,39458,57414,-1686433,9014572,-24289065,42458419,-49741064,45080927,-35818636,25826388,-15509998,6667377,-1269047,-409911,355289,-80311,-15379,8246,-274,-97,11,1]);
{
  my(p=polredbest(f16), q=polredbest(f24));
  print("sub16 ",Vec(p)); print("sub24 ",Vec(q));
  my(K=nfinit(subst(q,x,y)), factors=nffactor(K,p)[,1]);
  print("relative_degrees ",apply(poldegree,factors)~);
  my(h=select(v->poldegree(v)==2,Vec(factors)));
  if(#h!=1,error("expected a unique compatible quadratic factor"));
  my(rel=rnfinit(K,h[1]),D=2^64*7^49*11^36);
  my(M=nfinit(rel));
  if(M.disc!=-D || M.sign!=[6,21],error("compositum invariants", M.disc,M.sign));
  M48model=nfinit(M,2); my(red=M48model.pol);
  print("M ",Vec(red)); print("disc ",M.disc); print("sig ",M.sign);
}
