read("notes/C1320/six-pin-small-prime-chambers.gp");
sp_weights(slots) = vector(2^#slots, i, [sum(j=1,#slots,bittest(i-1,j-1)),sum(j=1,#slots,if(fc_reverse,slots[j]>6,slots[j]<=6)*bittest(i-1,j-1))]);
\\ Returns normalized sample basis in word coordinates and sample pivot rows.
fc_basis(T) = {
  my(A=sp_local(T),W=sp_weights(T));
  for(i=1,#W,A[i,]*=fc_prime^(W[i]*fc_depth));
  my(H=A*(mathnf(A~)~)^-1);
  my(R=Vec(matindexrank(Mod(H,fc_prime))[1]));
  [H*vecextract(H,R,[1..#R])^-1,R,W]
};
fc_masks(H,R,W,j) = {
  my(m=Map(),h=W[R[j]]);
  for(i=1,#W,if(H[i,j],my(k=W[i]-h,v=valuation(H[i,j],fc_prime)-k*fc_depth,old);
    if(!mapisdefined(m,k,&old)||v<old,mapput(m,k,v))));
  Mat(m)
};
fc_wit(S)={
  my(C=vector(10,i,
    my(t=i-1);
    if(!#S,vector(5,j,t^(j-1)),if(i<=6,[1,t,t^2,t^3,0],
      my(s=S[i-6],a=t*s+1,b=t*a+1);[s,a,b,t*b,1]))));
  vector(1024,i,matdet(matrix(10,10,h,j,my(z=bittest(i-1,j-1));C[j][(h-1)%5+1]*if(h<=5,1-z,if(z,1,j-1)))))~
};
fc_check(b,g,kind,lo) = {
  local(fc_depth=[b,g]~);
  my(W=sp_weights([1..10]),F=fc_basis([1..10]),R=F[2],cols=List(),meta=List());
  for(r=1,2,forsubset([10,2*r],q,
    my(Q=Vec(q),T=setminus([1..10],Q),A=fc_basis(Q),B=fc_basis(T));
    my(X=sp_project(Q),Y=sp_project(T),ak=vector(#A[2],i,fc_masks(A[1],A[2],A[3],i)),bk=vector(#B[2],i,fc_masks(B[1],B[2],B[3],i)));
    for(i=1,#ak,for(j=1,#bk,
      listput(cols,vector(42,k,A[1][X[R[k]],i]*B[1][Y[R[k]],j])~);
      listput(meta,[A[3][A[2][i]]+B[3][B[2][j]],ak[i],bk[j]])))));
  my(nproper=#cols, names=if(fc_common,[[]],[[-1,-1,-1,-1],[0,-1,-1,-1],[]]));
  foreach(names,S,
    my(C=fc_wit(S));for(i=1,#C,C[i]*=fc_prime^(W[i]*fc_depth));
    C/=content(C);my(h=0);for(i=1,#C,if(C[i]%fc_prime,h=i;break));
    listput(cols,vecextract(C,R));listput(meta,[W[h],fc_masks(Mat(C),[h],W,1)]));
  my(M=Mod(matconcat(Vec(cols)),fc_prime),J=Vec(matindexrank(M)[2]));
  if(#J<42,error("rank below 42",[fc_prime,b,g,#J]));
  my(q=vector(2,i,0),cons=Map());
  foreach(R,i,q+=W[i]);foreach(J,j,
    my(m=meta[j]);q-=m[1];for(k=2,#m,for(i=1,matsize(m[k])[1],
      my(key=m[k][i,1],v=m[k][i,2],old);
      if(!mapisdefined(cons,key,&old)||v<old,mapput(cons,key,v)))));
  my(C=Mat(cons), failures=0);
  if(kind==1 || kind==2, 
    if(q[2]!=0 || (kind==2 && q[1]!=0),error("determinant weight changes on region"));
    for(i=1,matsize(C)[1], my(a=C[i,1][1],z=C[i,1][2],v=C[i,2]);
      if(z<0 || (kind==2 && a<0) || v+a*(if(kind==2,2,b))+z*lo<0, failures++));
    if(failures,error("chart does not cover requested region",[b,g,failures])));
  my(pivots=List(),mina=100,ming=100);
  foreach(J,j,my(m=meta[j]);if(j>nproper,listput(pivots,[j-nproper,m[1]]),
    for(k=2,3,for(i=1,matsize(m[k])[1],mina=min(mina,m[k][i,1][1]);ming=min(ming,m[k][i,1][2])))));
  if(kind==3,
    if(q[1]!=0 || mina<0,error("common-depth total weight fails"));
    for(i=1,matsize(C)[1],my(a=C[i,1][1],v=C[i,2]);
      if(a<0 || v+6*a<0,error("common-depth inequality fails"))));
  foreach(Vec(pivots),t,
    if(fc_common,if(t[1]!=1 || t[2][1]<4,error("quartic pivot")),
      if(t[1]==3 && (t[2][1]<4 || t[2][2]<0),error("quartic pivot"));
      if(t[1]<3 && (t[2][1]<3 || (!fc_reverse && t[2][2]<1)),error("cubic pivot"))));
  print([fc_prime,fc_reverse,b,g,#J,q,kind,lo,matsize(C)[1],mina,ming,Vec(pivots)]);
};

iferr({
fc_reverse=0;fc_common=1;forprime(p=2,7,fc_prime=p;fc_check(6,0,3,0));
fc_common=0;fc_prime=2;fc_check(0,8,1,3);fc_check(1,8,1,1);fc_check(4,8,2,1);

fc_reverse=1;fc_check(0,1,1,1);fc_check(1,8,1,1);fc_check(4,8,2,1);
},E,print(E);quit(1));
quit;
