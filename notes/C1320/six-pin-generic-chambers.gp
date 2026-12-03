\\ Exact monomial Smith certificates; run from the Othello repository root.
\\ Row words use least significant bits for the earliest slots.
sp_match(T)={
  if(!#T,return([[]]));
  my(out=List());
  forstep(i=2,#T,2,
    foreach(sp_match(if(i>2,T[2..i-1],[])),inside,
      foreach(sp_match(if(i<#T,T[i+1..#T],[])),outside,
        listput(out,concat([[[T[1],T[i]]],inside,outside])))));
  Vec(out)
};
sp_match_matrix(T)={
  my(M=sp_match([1..#T]));
  matrix(2^#T,#M,i,j,prod(k=1,#M[j],
    my(a=M[j][k][1],b=M[j][k][2],x=bittest(i-1,a-1),y=bittest(i-1,b-1));
    if(x,if(y,0,-1),if(y,1,T[b]-T[a]))))
};
sp_select(T)=vector(1024,i,1+sum(j=1,#T,bittest(i-1,T[j]-1)*2^(j-1)));
sp_words(T)={vector(2^#T,w,
  [sum(j=1,#T,(T[j]<=6)*bittest(w-1,j-1)),
   sum(j=1,#T,(T[j]>6)*bittest(w-1,j-1))])};
\\ Intersect the currently valid ratio interval with x + y*(b/a) >= 0.
sp_bound(x,y)={
  if(y>0,sp_low=max(sp_low,-x/y),
    if(y<0,sp_high=min(sp_high,-x/y),if(x<0,error("inconsistent inequality"))))
};
sp_record(x)={
  sp_bad=lcm(sp_bad,abs(numerator(x)));sp_bad=lcm(sp_bad,denominator(x))
};
\\ Pick an invertible minimum-weight row basis, with an optional unit test at 7.
sp_min_basis(A,weights)={
  my(keys=vector(#weights,i,weights[i]*[1,sp_point]~),
     idx=vecsort(keys,,1),rows=List(),B=matrix(0,matsize(A)[2]));
  foreach(Vec(idx),i,
    my(V=matconcat([B;matrix(1,matsize(A)[2],j,k,A[i,k])]),
       rank=if(sp_avoid7,matrank(Mod(V,7)),matrank(V)));
    if(rank>#rows,B=V;listput(rows,i);if(#rows==matsize(A)[2],break)));
  if(#rows!=matsize(A)[2],error("support basis failed"));
  my(N=A*B^(-1));sp_record(matdet(B));
  for(i=1,#weights,for(j=1,#rows,
    if(N[i,j],my(v=weights[i]-weights[rows[j]]);sp_bound(v[1],v[2]))));
  [N,apply(j->weights[j],Vec(rows))]
};
\\ The degree-three Veronese association on the six pin positions.
sp_six_pin()={
  my(v=vector(64,i,matdet(matrix(6,6,h,j,
    my(t=j-1,b=bittest(i-1,j-1));
    t^((h-1)%3)*if(h<=3,1-b,if(b,1,t)))))~);
  Mat(v)
};
sp_data(add_sextet)={
  my(cols=List(),weights=List());
  forsubset([6,4],Q,
    my(T=setminus([1..10],Vec(Q)),A=sp_match_matrix(Q),B=sp_match_matrix(T),
       v=A*[A[1,2],-A[1,1]]~,qs=sp_min_basis(Mat(v),sp_words(Q)),
       ss=sp_min_basis(B,sp_words(T)),qr=sp_select(Q),tr=sp_select(T));
    for(j=1,5,
      listput(cols,vector(1024,i,qs[1][qr[i],1]*ss[1][tr[i],j])~);
      listput(weights,qs[2][1]+ss[2][j])));
  if(add_sextet,
    my(Q=[1..6],T=[7..10],qs=sp_min_basis(sp_six_pin(),sp_words(Q)),
       ss=sp_min_basis(sp_match_matrix(T),sp_words(T)),
       qr=sp_select(Q),tr=sp_select(T));
    for(j=1,2,
      listput(cols,vector(1024,i,qs[1][qr[i],1]*ss[1][tr[i],j])~);
      listput(weights,qs[2][1]+ss[2][j])));
  [matconcat(Vec(cols)),Vec(weights)]
};
\\ Schur elimination on rational coefficients; monomial weights stay separate.
sp_smith(M,rowweights,colweights)={
  my(out=List());
  for(k=1,26,
    my(n=matsize(M)[1],m=matsize(M)[2],
       rw=vector(n,i,rowweights[i]*[1,sp_point]~),
       cw=vector(m,j,colweights[j]*[1,sp_point]~),
       best=oo,height=oo,ri=0,cj=0);
    for(j=1,m,for(i=1,n,if(M[i,j],
      my(cost=rw[i]-cw[j],h=max(abs(numerator(M[i,j])),denominator(M[i,j])));
      if(sp_avoid7 && valuation(M[i,j],7)!=0,h+=10^30);
      if(cost<best || (cost==best && h<height),best=cost;height=h;ri=i;cj=j))));
    if(!ri,error("rank below 26"));
    my(val=rowweights[ri]-colweights[cj],pivot=M[ri,cj],
       R=setminus([1..n],[ri]),C=setminus([1..m],[cj]));
    for(j=1,m,for(i=1,n,if(M[i,j],
      my(v=rowweights[i]-colweights[j]-val);sp_bound(v[1],v[2]))));
    sp_record(pivot);listput(out,val);
    M=vecextract(M,R,C)-vecextract(M,R,[cj])*vecextract(M,[ri],C)/pivot;
    rowweights=vecextract(rowweights,R);colweights=vecextract(colweights,C));
  if(M!=0,error("rank exceeds 26"));
  Vec(out)
};
sp_case(avoid7,extra)={
  sp_avoid7=avoid7;sp_point=2/5;sp_low=0;sp_high=1;sp_bad=1;
  my(A=sp_data(extra),v=sp_smith(A[1],sp_words([1..10]),A[2]),
     exceptional=Vec(factor(sp_bad)[,1]));
  if(sp_low!=0||sp_high!=1,error("chamber does not cover [0,1]"));
  if(extra,if(v!=vector(26,i,[0,0]),error("augmented valuations")),
    if(v!=concat(vector(24,i,[0,0]),[[1,-1],[1,-1]]),error("Smith valuations")));
  if(avoid7 && setsearch(exceptional,7),error("avoid-7 strategy failed"));
  [avoid7,extra,sp_low,sp_high,exceptional,v]
};
sp_weighted(T,p,d)={
  my(M=sp_match([1..#T]));
  matrix(2^#T,#M,i,j,prod(k=1,#M[j],
    my(a=M[j][k][1],b=M[j][k][2],x=bittest(i-1,a-1),y=bittest(i-1,b-1));
    if(x,if(y,0,-p^d[T[a]]),if(y,p^d[T[b]],T[b]-T[a]))))
};
sp_numeric_data(p,a,b,extra)={
  my(d=concat(vector(6,i,a),vector(4,i,b)),cols=List());
  forsubset([6,4],Q,
    my(T=setminus([1..10],Vec(Q)),A=sp_weighted(Q,p,d),B=sp_weighted(T,p,d),
       v=A*[A[1,2],-A[1,1]]~,qr=sp_select(Q),tr=sp_select(T));
    v=v/content(v);B=B*(mathnf(B~)~)^(-1);
    for(j=1,5,listput(cols,vector(1024,i,v[qr[i]]*B[tr[i],j])~)));
  if(extra,
    my(Q=[1..6],T=[7..10],v=sp_six_pin(),B=sp_weighted(T,p,d),
       qr=sp_select(Q),tr=sp_select(T));
    for(i=1,64,v[i,1]*=p^(a*hammingweight(i-1)));
    v=v/content(v);B=B*(mathnf(B~)~)^(-1);
    for(j=1,2,listput(cols,vector(1024,i,v[qr[i],1]*B[tr[i],j])~)));
  matconcat(Vec(cols))
};
sp_numeric_smith(M,p)={
  my(out=List(),precision=8);
  for(h=0,precision-1,
    my(modulus=p^(precision-h),X=matindexrank(Mod(M,p)),r=#X[1],
       R=setminus([1..matsize(M)[1]],Vec(vecsort(X[1]))),
       C=setminus([1..matsize(M)[2]],Vec(vecsort(X[2]))));
    for(j=1,r,listput(out,h));if(#out==26,return(Vec(out)));
    if(r,M=lift(Mod(vecextract(M,R,C),modulus)-
      Mod(vecextract(M,R,X[2]),modulus)*
      matinvmod(vecextract(M,X[1],X[2]),modulus)*vecextract(M,X[1],C)));
    M=(M%modulus)/p);
  error("numeric precision insufficient")
};
sp_controls()={
  my(out=List());
  foreach([7,11],p,foreach([[0,0],[1,0],[1,1],[3,1]],ab,
    for(extra=0,1,
      my(v=sp_numeric_smith(sp_numeric_data(p,ab[1],ab[2],extra),p),
         expected=if(extra,vector(26),concat(vector(24),[ab[1]-ab[2],ab[1]-ab[2]])));
      if(v!=expected,error("numeric Smith check"));
      listput(out,[p,ab[1],ab[2],extra]))));
  Vec(out)
};
sp_main()={
  my(v=vector(4));
  v[1]=sp_case(0,0);v[2]=sp_case(1,0);
  v[3]=sp_case(0,1);v[4]=sp_case(1,1);
  my(controls=sp_controls());
  print("{\"schema\":1,\"cases\":",v,",\"controls\":",controls,"}")
};
iferr(sp_main(),err,print(err);quit(1));
quit;
