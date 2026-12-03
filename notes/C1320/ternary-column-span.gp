\\ Ternary word tests for a varying final interpolation column.
read("notes/C1320/six-pin-small-prime-chambers.gp");
tc_saturate(A) = A*(mathnf(A~)~)^(-1);
tc_local(T,d) = {
  my(A=sp_local(T));
  for(i=1,matsize(A)[1], A[i,]*=3^sum(j=1,#T,d[T[j]]*bittest(i-1,j-1)));
  A
};

tc_proper(d,R) = {
  my(columns=List());
  for(r=1,2,forsubset([10,2*r],q,
    my(Q=Vec(q),T=setminus([1..10],Q));
    my(A=tc_saturate(tc_local(Q,d)),B=tc_saturate(tc_local(T,d)));
    my(qr=sp_project(Q),tr=sp_project(T));
    for(i=1,matsize(A)[2],for(j=1,matsize(B)[2],
      listput(columns,vector(42,k,A[qr[R[k]],i]*B[tr[R[k]],j])~)))));
  Mod(matconcat(Vec(columns)),3)
};

tc_coefficients(d,R) = {
  my(columns=List());
  for(i=5,9,for(j=i+1,10,
    my(T=setminus([1..10],[i,j]));
    my(v=vector(42,k,my(w=R[k]-1,x=bittest(w,i-1),y=bittest(w,j-1));
      my(bracket=if(x,if(y,0,-3^d[i]),if(y,3^d[j],j-i)));
      my(minor=matdet(matrix(8,8,h,l,
        my(t=T[l]-1,z=bittest(w,t));
        t^((h-1)%4)*if(h<=4,1-z,if(z,3^d[t+1],t)))));
      (-1)^(i+j)*bracket*minor)~);
    listput(columns,v)));
  matconcat(Vec(columns))
};

tc_check(b,g,expected) = {
  my(d=concat(vector(6,i,b+g),vector(4,i,b)));
  my(A=tc_local([1..10],d), H=tc_saturate(A));
  my(R=Vec(matindexrank(Mod(H,3))[1]),ev=vector(16,j,64*(j-1)+1));
  my(K=A*matker(vecextract(A,ev,[1..42])));
  K=Mod(tc_saturate(vecextract(K,R,[1..26])),3);
  my(P=tc_proper(d,R),C=tc_coefficients(d,R));
  my(J=Vec(matindexrank(C)[2]));
  if(#R!=42 || #J!=11,error("unexpected rational or saturated rank"));
  my(U=Mod(tc_saturate(vecextract(C,[1..42],J)),3));
  my(result=[matrank(P),matrank(matconcat([P,U])),matrank(matconcat([P,K])),matrank(matconcat([P,U,K]))]);
  if(result!=expected,error("unexpected ranks at ",[b,g],": ",result));
  print([b,g,result]);
  \\ All formal offsets at the six original pins. The coefficient rows at
  \\ nonempty pin words detect whether an element evaluates constantly.
  my(normalized=Mod(H,3)*vecextract(Mod(H,3),R,[1..42])^(-1));
  my(test=vector(16,i,64*(i-1)+1),other=setminus([1..1024],test));
  my(base=vecextract(normalized,test,[1..42]),jet=vecextract(normalized,other,[1..42]));
  my(indices=Vec(matindexrank(P)[2]),proper=vecextract(P,[1..42],indices));
  my(fixed=matker(jet),fixedP=matker(jet*proper),image=base*proper*fixedP);
  if(matrank(base*fixed)!=16 || matrank(image)!=if(b==2,16,15),error("constant evaluation ranks"));
  my(residual=matker(image~));
  if(#residual,
    my(phi=residual[,1]~);
    if(phi*base*proper!=0,error("value functional fails to kill the proper products"));
    for(w=1,63,if(phi*vecextract(normalized,apply(i->i+w,test),[1..42])!=0,
      error("value functional varies on a pin continuation"))));
  print(["constant evaluations",b,g,16,matrank(image),#residual]);
};
iferr(tc_check(2,5,[41,41,42,42]);tc_check(3,2,[40,41,41,42]);tc_check(3,5,[39,40,41,42]),err,print(err);quit(1));
quit;
