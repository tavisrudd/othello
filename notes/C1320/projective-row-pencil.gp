\\ Projective row pencil over Q_p. Arguments are integer matrices in integral word coordinates.
pc_primitive(F) = F / content(apply(f->if(f,content(Vec(f)),0),F));

pc_saturate(A) = {
  my(J=Vec(matindexrank(A)[2]));
  if(!#J,return(matrix(matsize(A)[1],0)));
  my(B=vecextract(A,[1..matsize(A)[1]],J));
  B*(mathnf(B~)~)^-1
};

pc_mod_values(F, at) = apply(f->subst(f,'x,at),F);
pc_poly_degree(F) = vecmax(apply(f->if(f,poldegree(f),-1),F));

\\ Compute a Bezout identity with integer coefficients and a nonzero constant.
pc_bezout_depth(F,p) = {
  my(g=0, coefficients=[]);
  foreach(F,f,if(f,
    my(E=gcdext(g,f));
    coefficients=concat(coefficients*E[1],[E[2]]);
    g=E[3];
    if(poldegree(g)==0,break)
  ));
  if(!g || poldegree(g)!=0,error("nonconstant Plucker base locus"));
  vecmax(apply(c->valuation(denominator(Vec(c)),p),coefficients/g))
};

\\ Record an ordinary specialization in this residue class. At most r
\\ exceptional roots of a chosen nonzero minor can need skipping.
pc_lift(offset,step,reverse) = {
  for(j=0,pc_rank,
    my(a=offset+j*step, pair=if(reverse,[a,1],[1,a]));
    my(M=pair[1]*pc_A+pair[2]*pc_B);
    if(matrank(M)==pc_rank,
      listput(pc_samples,pair);
      return()
    )
  );
  error("generic specialization not found")
};

pc_disc(F,offset,step,reverse,depth) = {
  if(depth>pc_depth,error("Bezout depth exceeded",depth,pc_depth));
  listput(pc_levels,depth);
  my(red=Mod(pc_primitive(F),pc_p),degree=pc_poly_degree(red));
  if(degree<0,error("zero reduction"));
  for(a=0,min(pc_p-1,degree),
    if(pc_mod_values(red,a)!=vector(#red),pc_lift(offset+step*a,step*pc_p,reverse)));
  my(common=0);foreach(red,f,common=gcd(common,f));
  if(poldegree(common)>0,
    foreach(Vec(polrootsmod(lift(common),pc_p)),res,
      my(a=lift(res));
      pc_disc(pc_mod_values(F,a+pc_p*'x),offset+step*a,step*pc_p,reverse,depth+1)
    )
  )
};

pc_span(A,B,p) = {
  local(pc_p=p,pc_samples=List(),pc_levels=List(),pc_depth);
  if(A==0 && B==0,return([matrix(matsize(A)[1],0),[],[],0,0,[0,0]]));
  my(space=pc_saturate(matconcat([A,B])));
  my(rows=Vec(matindexrank(Mod(space,p))[1]),lift_space=space*vecextract(space,rows,[1..#rows])^-1);
  local(pc_A=vecextract(A,rows,[1..matsize(A)[2]]),pc_B=vecextract(B,rows,[1..matsize(B)[2]]));
  my(M=pc_A+'x*pc_B,J=Vec(matindexrank(M)[2]));
  local(pc_rank=#J);
  my(minors=List());forsubset([#rows,pc_rank],I,listput(minors,matdet(vecextract(M,Vec(I),J))));
  my(F=Vec(minors),divisor=0);
  foreach(F,f,divisor=gcd(divisor,f));
  F=pc_primitive(apply(f->divrem(f,divisor)[1],F));
  my(d=pc_poly_degree(F),red=Mod(F,p),leading=apply(f->polcoef(f,d),red));
  my(rev=apply(f->sum(k=0,d,polcoef(f,d-k)*'x^k),F));
  my(budgets=[pc_bezout_depth(F,p),pc_bezout_depth(rev,p)]);
  pc_depth=budgets[1];
  pc_disc(F,0,1,0,0);
  if(leading!=vector(#F),pc_lift(0,p,1),
    pc_depth=budgets[2];
    pc_disc(pc_mod_values(rev,p*'x),0,p,1,1)
  );
  my(cols=List());foreach(pc_samples,pair,listput(cols,Mod(pc_saturate(pair[1]*pc_A+pair[2]*pc_B),p)));
  my(total=matconcat(Vec(cols)),ind=Vec(matindexrank(total)[2]));
  [Mod(lift_space,p)*vecextract(total,[1..#rows],ind),Vec(pc_samples),Vec(pc_levels),pc_rank,d,budgets]
};
