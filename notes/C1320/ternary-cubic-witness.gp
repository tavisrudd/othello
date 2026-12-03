\\ Cubic-pin and quartic associations on three ternary inputs.
read("notes/C1320/six-pin-small-prime-chambers.gp");

tw_integral_basis(A) = A * (mathnf(A~)~)^(-1);

tw_local(T,d) = {
  my(A=sp_local(T));
  for(i=1,matsize(A)[1],
    A[i,]*=3^sum(j=1,#T,d[T[j]]*bittest(i-1,j-1)));
  tw_integral_basis(A)
};

tw_proper(d,R) = {
  my(columns=List());
  for(r=1,2,forsubset([10,2*r],q,
    my(Q=Vec(q),T=setminus([1..10],Q));
    my(A=tw_local(Q,d),B=tw_local(T,d));
    my(qr=sp_project(Q),tr=sp_project(T));
    for(i=1,matsize(A)[2],for(j=1,matsize(B)[2],
      listput(columns,vector(#R,k,A[qr[R[k]],i]*B[tr[R[k]],j])~)))));
  Mod(matconcat(Vec(columns)),3)
};

tw_witness(d,S) = {
  my(M=matrix(10,5,i,j,if(j<5 || !#S,(i-1)^(j-1),0)));
  if(#S,for(i=7,10,
    my(t=i-1,s=S[i-6]);
    M[i,]=[s,t*s+1,t*(t*s+1)+1,t*(t*(t*s+1)+1),1]));
  my(C=vector(1024,i,matdet(matrix(10,10,h,j,
    my(second=bittest(i-1,j-1));
    M[j,(h-1)%5+1]*if(h<=5,1-second,if(second,3^d[j],j-1)))))~);
  my(divisor=content(C));
  [valuation(divisor,3),C/divisor]
};

tw_check(b,g,tests) = {
  my(d=concat(vector(6,i,b+g),vector(4,i,b)));
  my(H=tw_local([1..10],d),R=Vec(matindexrank(Mod(H,3))[1]));
  if(#R!=42,error("unexpected Hodge rank"));
  my(P=tw_proper(d,R),initial=matrank(P),values=List());
  foreach(tests,test,
    if(!#test[1] && (matrank(P)!=41 || P[setsearch(R,961),]!=0),
      error("word 961 must annihilate the rank-41 lattice before adding the quartic"));
    my(result=tw_witness(d,test[1]),C=result[2],coords=vecextract(C,R));
    if(H*vecextract(H,R,[1..42])^(-1)*coords!=C,
      error("determinant lies outside the Hodge space"));
    P=matconcat([P,Mod(coords,3)]);
    my(observed=[result[1],matrank(P),lift(Mod(C[195],3)),lift(Mod(C[961],3))]);
    if(observed[1..#test[2]]!=test[2],error("unexpected valuation, rank or word at ",[b,g],": ",observed));
    listput(values,concat([test[1]],observed)));
  print([b,g,initial,Vec(values)])
};

tw_two_parameters() = {
  my(d=concat(vector(6,i,8),vector(4,i,3)));
  my(H=tw_local([1..10],d),R=Vec(matindexrank(Mod(H,3))[1]));
  my(P=tw_proper(d,R),ranks=List(),contents=List());
  listput(ranks,matrank(P));
  foreach([[],[0,0,-1,-1],[0,0,-1,0]],parameters,
    my(witness=tw_witness(d,parameters),C=witness[2],coords=vecextract(C,R));
    if(H*vecextract(H,R,[1..42])^(-1)*coords!=C,error("failed word reconstruction"));
    P=matconcat([P,Mod(coords,3)]);
    listput(ranks,matrank(P));listput(contents,witness[1]));
  if(Vec(ranks)!=[39,40,41,42],error("two-parameter completion failed"));
  print(["last two free parameters",Vec(ranks),Vec(contents)])
};

iferr({
  tw_check(2,5,[[[-1,-1,-1,-1],[13,42,2]]]);
  tw_check(3,2,[[[0,-1,-1,-1],[13,41]],[[],[16,42,0,2]]]);
  tw_check(3,5,[[[-1,-1,-1,-1],[16,40]],[[0,-1,-1,-1],[16,41]],[[],[16,42,0,2]]]);
  tw_two_parameters();
},err,print(err);quit(1));
quit;
