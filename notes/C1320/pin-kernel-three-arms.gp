\\ Polynomial certificate for all odd primes outside the divisors of one integer.
\\ Driven by pin-kernel-replay.py, using the prime-seven selection, not its coefficients.
pk_match(S)={
  if(!#S,return([[]]));
  my(out=List());
  forstep(i=2,#S,2,foreach(pk_match(if(i>2,S[2..i-1],[])),l,
    foreach(pk_match(if(i<#S,S[i+1..#S],[])),r,
      listput(out,concat([[[S[1],S[i]]],l,r])))));
  Vec(out)
};
pk_matrix(S)={
  my(pairings=pk_match([1..#S]));
  matrix(2^#S,#pairings,w,j,prod(h=1,#pairings[j],
    my(a=pairings[j][h][1],b=pairings[j][h][2],
       x=bittest(w-1,a-1),y=bittest(w-1,b-1));
    if(x,if(y,0,-1),if(y,1,pk_t[S[b]+1]-pk_t[S[a]+1]))))
};
pk_kernel(S)={
  my(M=pk_matrix(S));
  if(M[1,1]==0,error("first matching vanishes at pins"));
  matrix(2^#S,matsize(M)[2]-1,w,j,
    M[1,1]*M[w,j+1]-M[1,j+1]*M[w,1])
};
pk_project(S,w)=1+sum(i=1,#S,bittest(w,S[i])*2^(i-1));
pk_sign(S)=(-1)^sum(i=1,#S,sum(j=1,i-1,S[j]>S[i]));
pk_slice(M,rows)={
  my(k=#rows+1);
  if(k==1,return(M[,1]));
  my(Q=vecextract(M,vector(k-1,i,1+rows[i]),[1..k]));
  my(c=vector(k,j,(-1)^j*matdet(vecextract(Q,[1..k-1],setminus([1..k],[j]))))~);
  if(c==0,error("dependent symbolic slice"));
  \\ Divide only coefficients of the linear combination by their polynomial gcd.
  c=c/content(c);
  vecextract(M,[1..matsize(M)[1]],[1..k])*c
};
pk_det_words(S,V)={
  my(n=#S,m=matsize(V)[2]);
  vector(2^n,w,matdet(matrix(n,n,i,j,
    my(b=bittest(w-1,i-1));
    V[i,(j-1)%m+1]*if(j<=m,1-b,if(b,1,pk_t[S[i]+1])))))~
};
pk_conic(last)={
  my(triple=setminus([6..9],[last]),rest=concat([0..5],[last]),
     active=rest[4..7],columns=List(),B=[1,0;0,1;1,1]);
  foreach(active,j,
    my(Q=concat(triple,[j]),T=select(i->i!=j,rest),
       C=matrix(6,3,i,k,pk_t[T[i]+1]^(k-1)),u=pk_det_words(T,C));
    for(l=1,2,
      my(v=pk_det_words(Q,matconcat([B;matrix(1,2,i,k,k==l)])));
      listput(columns,vector(1024,i,pk_sign(concat(Q,T))*v[pk_project(Q,i-1)]*u[pk_project(T,i-1)])~)));
  matconcat(Vec(columns))
};
pk_column(recipe)={
  if(recipe[1]==1,return(pk_slice(pk_conic(recipe[2]),recipe[3])));
  my(S=recipe[2],T=setminus([0..9],S),
     v=pk_slice(pk_kernel(S),recipe[3]),u=pk_slice(pk_matrix(T),recipe[4]));
  vector(1024,i,v[pk_project(S,i-1)]*u[pk_project(T,i-1)])~
};
pk_certificate(recipes,anchors,rows,b,g)={
  my(n=#recipes,
     H=vector(1024,i,hammingweight(i-1)),J=vector(1024,i,hammingweight(bitand(i-1,63))),
     red=matrix(n,n),mins=Map(),ds=[0,0],maxdegree=0,
     supports=List());
  if(n!=26,error("expected 26 columns"));
  for(j=1,n,
    my(col=pk_column(recipes[j]),a=anchors[j]+1,shift=valuation(col[a],'t));
    if(col[a]==0,error("zero anchor"));
    my(divisor=0,nonzero=List());
    for(i=1,1024,if(col[i],divisor=gcd(divisor,content(col[i]))));
    col=col/divisor;
    for(i=1,1024,if(col[i],
      if(denominator(Vec(col[i]))!=1,error("nonintegral polynomial coefficient"));
      listput(nonzero,i-1);
      my(v=valuation(col[i],'t),s=[H[i]-H[a],J[i]-J[a]],c=v-shift,old);
      if(c+s*[1,(g>0)]~<0 || s[1]<0 || (g>0 && s[2]<0),error("integrality on quadrant ",j," ",i," ",s," ",c));
      if(!mapisdefined(mins,s,&old)||c<old,mapput(mins,s,c));
      maxdegree=max(maxdegree,poldegree(col[i],'t))));
    my(words=Vec(nonzero),minimal=List());
    foreach(words,word,if(!#select(x->bitand(x,word)==x,Vec(minimal)),listput(minimal,word)));
    listput(supports,Vec(minimal));
    for(i=1,n,
      my(u=rows[i]+1);
      if(col[u],
        my(v=valuation(col[u],'t),cost=v-shift+b*(H[u]-H[a])+g*(J[u]-J[a]));
        if(cost<0,error("negative sample valuation"));
        if(cost==0,red[i,j]=polcoef(col[u],v,'t))));
    ds+=[H[rows[j]+1]-H[a],J[rows[j]+1]-J[a]]);
  my(d=matdet(red));
  if(!d || denominator(d)!=1 || (ds[1]!=0 || (g>0 && ds[2]!=0)),error("nonunit symbolic minor or moving exponent"));
  my(rays=List());
  for(mask=0,1023,
    my(load=sum(i=1,n,hammingweight(bitand(rows[i],mask))),
       allowed=sum(j=1,n,vecmin(apply(w->hammingweight(bitand(w,mask)),supports[j]))));
    if(load==allowed,listput(rays,mask)));
  my(bounds=Mat(mins));
  print([abs(d),Vec(factor(abs(d))[,1]),ds,
         vector(matsize(bounds)[1],i,concat(bounds[i,2],bounds[i,1])),maxdegree,Vec(rays)])
};
pk_t=vector(10,i,(i-1)%3+'t*((i-1)\3));
pk_direct(recipe,p,{output=1})={
  my(last=recipe[2],rows=recipe[3],triple=setminus([6..9],[last]),
     T=concat([0..5],[last]),S=pk_conic(last),k=#rows+1);
  S=subst(S,'t,p);
  my(P=vecextract(S,vector(k-1,i,1+rows[i]),[1..k]),
     c=vector(k,j,(-1)^j*matdet(vecextract(P,[1..k-1],setminus([1..k],[j]))))~);
  c=c/content(c);
  my(C=vector(8,j,if(j<=k,c[j],0)),V=matrix(10,5),ys=subst(pk_t,'t,p));
  for(i=1,3,V[triple[i]+1,1]=(i!=2);V[triple[i]+1,2]=(i!=1));
  for(i=1,7,
    my(j=T[i]+1);
    if(i>3,V[j,1]=C[2*(i-3)-1];V[j,2]=C[2*(i-3)]);
    for(h=0,2,V[j,3+h]=ys[j]^h));
  my(raw=vector(1024,w,matdet(matrix(10,10,i,j,
    my(b=bittest(w-1,i-1));
    V[i,(j-1)%5+1]*if(j<=5,1-b,if(b,1,ys[i])))))~);
  my(split=S*C~);
  if(raw!=split && raw!=-split,error("direct ten-row determinant mismatch"));
  if(#select(w->raw[w+1]!=0,vector(16,i,64*(i-1))),error("evaluation is nonzero"));
  if(output,print([p,last,C]));
  raw
};

pk_weighted(S,p,b,g)={
  my(M=subst(pk_matrix(S),'t,p));
  matrix(2^#S,matsize(M)[2],i,j,M[i,j]*p^sum(k=1,#S,
    bittest(i-1,k-1)*(b+(S[k]<6)*g)))
};
pk_sat(M)={
  M=denominator(M)*M;
  M*(mathnf(M~)~)^(-1)
};
pk_check_proper(p,b,g,rows,conics)={
  my(all=List(),n=#rows,mask,pivots);
  for(size=2,4,forsubset([10,2*size],one,
    my(S=Vec(one)-vector(2*size,i,1),T=setminus([0..9],S));
    if(#select(i->i<6,S)<4,next);
    my(A=pk_weighted(S,p,b,g),cols=[1..matsize(A)[2]]);
    mask=sum(i=1,#S,(S[i]<6)*2^(i-1));
    my(tests=select(i->!bitand(i-1,mask),[1..2^#S]),
       N=matker(vecextract(A,tests,cols)));
    if(!#N,next);
    my(F=pk_sat(A*N),G=pk_sat(pk_weighted(T,p,b,g)));
    for(i=1,matsize(F)[2],for(j=1,matsize(G)[2],
      listput(all,vector(n,r,F[pk_project(S,rows[r]),i]*G[pk_project(T,rows[r]),j])~)))));
  my(X=Mod(matconcat(Vec(all)),p),B=matindexrank(X),r=#B[2]);
  if(r!=24,error("expected proper rank 24 on the selected word rows"));
  my(U=vecextract(X,[1..n],Vec(B[2])),extra=List());
  foreach(conics,recipe,
    my(v=pk_direct(recipe,p,0));
    for(i=1,1024,v[i]*=p^(b*hammingweight(i-1)+g*hammingweight(bitand(i-1,63))));
    v=v/content(v);
    listput(extra,vector(n,j,v[1+rows[j]])~));
  my(Y=Mod(matconcat(Vec(extra)),p),M=matconcat([U,Y]));
  if(matrank(M)!=26,error("HNF plus two direct determinants fails"));
  my(dual=vecextract(M^(-1),[25,26],[1..n]));
  if(dual*X!=0 || dual*Y!=matid(2),error("dual proper-product obstruction failed"));
  my(indexval=valuation(matdet(mathnf(matconcat(Vec(all)))),p));
  if(indexval!=2,error("unexpected intrinsic proper-product index"));
  print([p,#all,r,indexval,vector(2,i,Vec(lift(dual[i,])) )])
};
