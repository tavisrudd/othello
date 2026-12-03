read("notes/C1320/six-pin-small-prime-chambers.gp");
rp_basis(T) = {
  local(sp_inequalities=Map());
  my(A=rp_local(T),W=sp_weights(T),r=matsize(A)[2]);
  my(E=sp_eliminate(A,W,vector(r,i,[0,0]),r,[3,rp_depth[1],rp_depth[2],0,0]));
  my(R=apply(z->z[1],E[2]),H=A*vecextract(A,R,[1..r])^-1);
  for(i=1,#W,for(j=1,#R,H[i,j]*=3^((W[i]-W[R[j]])*rp_depth)));
  if(vecextract(H,R,[1..r])!=matid(r) || denominator(H)%3==0,
    error("invalid integral pivot chart",T));
  [H,R,W]
};
rp_masks(H,R,W,j) = {
  my(m=Map(),h=W[R[j]]);
  for(i=1,#W,if(H[i,j],my(k=W[i]-h,v=valuation(H[i,j],3)-k*rp_depth,old);
    if(!mapisdefined(m,k,&old)||v<old,mapput(m,k,v))));
  Mat(m)
};
rp_wit(S)={
  my(C=vector(10,i,
    my(t=rp_t[i]);
    if(!#S,vector(5,j,t^(j-1)),if(i<=6,[1,t,t^2,t^3,0],
      my(s=S[i-6],a=t*s+1,b=t*a+1);[s,a,b,t*b,1]))));
  vector(1024,i,matdet(matrix(10,10,h,j,my(z=bittest(i-1,j-1));C[j][(h-1)%5+1]*if(h<=5,1-z,if(z,1,rp_t[j])))))~
};
rp_check(b,g) = {
  local(rp_depth=[b,g]~);
  my(W=sp_weights([1..10]),F=rp_basis([1..10]),R=F[2],cols=List(),meta=List());
  for(r=1,2,forsubset([10,2*r],q,
    my(Q=Vec(q),T=setminus([1..10],Q),A=rp_basis(Q),B=rp_basis(T));
    my(X=sp_project(Q),Y=sp_project(T),ak=vector(#A[2],i,rp_masks(A[1],A[2],A[3],i)),bk=vector(#B[2],i,rp_masks(B[1],B[2],B[3],i)));
    for(i=1,#ak,for(j=1,#bk,
      listput(cols,vector(42,k,A[1][X[R[k]],i]*B[1][Y[R[k]],j])~);
      listput(meta,[A[3][A[2][i]]+B[3][B[2][j]],ak[i],bk[j]])))));
  foreach([[-1,-1,-1,-1],[0,-1,-1,-1],[]],S,
    my(C=rp_wit(S));for(i=1,#C,C[i]*=3^(W[i]*rp_depth));
    C/=content(C);my(h=0);for(i=1,#C,if(C[i]%3,h=i;break));
    listput(cols,vecextract(C,R));listput(meta,[W[h],rp_masks(Mat(C),[h],W,1)]));
  my(M=Mod(matconcat(Vec(cols)),3),J=Vec(matindexrank(M)[2]));
  if(#J!=42,error("projected columns do not span modulo three"));
  my(q=vector(2,i,0),cons=Map());
  foreach(R,i,q+=W[i]);foreach(J,j,
    my(m=meta[j]);q-=m[1];for(k=2,#m,for(i=1,matsize(m[k])[1],
      my(key=m[k][i,1],v=m[k][i,2],old);
      if(!mapisdefined(cons,key,&old)||v<old,mapput(cons,key,v)))));
  if(q!=[0,0],error("the chosen minor has nonzero depth weight",q));
  my(C=Mat(cons));
  for(i=1,matsize(C)[1],
    my(shift=C[i,1],constant=C[i,2]);
    if(vecmin(shift)<0 || constant+sum(j=1,2,shift[j])<0,
      error("a selected column can be nonintegral",C[i,])));
  print([rp_t,[b,g],#J,q,matsize(C)[1],vecmin(C[,2])]);

};
rp_local(slots) = {
 my(matchings = sp_matchings([1 .. #slots]));
 matrix(2^#slots, #matchings, i, j,
  prod(k = 1, #matchings[j],
   my(edge = matchings[j][k],a = edge[1], b = edge[2]);
   my(x = bittest(i-1, a-1), y = bittest(i-1, b-1));
   if(x,if(y,0,-1),if(y,1,rp_t[slots[b]]-rp_t[slots[a]]))))
};

rp_run() = {
  foreach([[0,1,2,3,4,5,6,7,8,12],
           [0,1,2,3,4,14,6,7,8,9],
           [9,-8,20,3,22,5,-3,34,17,45]],slopes,
    local(rp_t=slopes);
    rp_check(6,12))
};
iferr(rp_run(),err,print(err);quit(1));
quit;
