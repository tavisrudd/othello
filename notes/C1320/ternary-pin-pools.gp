\\ Saturated six-pin kernels; slots in output are zero-based.
read("notes/C1320/six-pin-small-prime-chambers.gp");
pp_sat(A)=A*(mathnf(A~)~)^(-1);
pp_local(T,d)={my(A=sp_local(T));for(i=1,matsize(A)[1],A[i,]*=3^sum(j=1,#T,d[T[j]]*bittest(i-1,j-1)));A};
pp_proper(d,R)={my(columns=List());for(r=1,2,forsubset([10,2*r],q,my(Q=Vec(q),T=setminus([1..10],Q),A=pp_sat(pp_local(Q,d)),B=pp_sat(pp_local(T,d)),qr=sp_project(Q),tr=sp_project(T));for(i=1,matsize(A)[2],for(j=1,matsize(B)[2],listput(columns,vector(42,k,A[qr[R[k]],i]*B[tr[R[k]],j])~)))));Mod(matconcat(Vec(columns)),3)};
pp_test(b,g,expectedP,expectedFirst)={
  my(d=concat(vector(6,i,b+g),vector(4,i,b)),A=pp_local([1..10],d),H=pp_sat(A),R=Vec(matindexrank(Mod(H,3))[1]));
  if(#R!=42,error("ambient rank"));
  my(P=pp_proper(d,R), e=H[1,]*vecextract(H,R,[1..42])^(-1));
  if(valuation(content(H[1,]),3)!=0 || Mod(e,3)*P==0,error("total evaluation ideal"));
  my(sets=[[1,2,3,4,5,6],[1,2,3,4,5,7],[1,2,3,4,5,8],[1,2,3,4,5,9],[1,2,3,4,5,10],[1,2,3,4,7,8]],pure=Mod(matrix(42,0),3), ranks=vector(6), withP=vector(6), first, pair);
  for(j=1,6,my(Q=sets[j],mask=sum(i=1,6,2^(Q[i]-1)),ev=select(w->!bitand(w-1,mask),[1..1024]),K=A*matker(vecextract(A,ev,[1..42])));
    if(matsize(K)[2]!=26 || K[1,]!=0,error("kernel rank or total evaluation"));
    K=Mod(pp_sat(vecextract(K,R,[1..26])),3);if(j==1,first=K);if(j==6,pair=matrank(matconcat([P,first,K])));pure=matconcat([pure,K]);ranks[j]=matrank(pure);withP[j]=matrank(matconcat([P,pure]))
  );
  if(matrank(P)!=expectedP || ranks!=[26,33,37,39,40,41] || withP[1]!=expectedFirst || withP[6]!=42 || pair!=42,error("unexpected result",[b,g,ranks,withP]));
  print([b,g,matrank(P),ranks,withP,pair]);
};
iferr(pp_test(2,5,41,42);pp_test(3,2,40,41);pp_test(3,5,39,41),err,print(err);quit(1));
quit;
