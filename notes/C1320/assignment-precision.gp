read("notes/C1320/ternary-decet-words.gp");

ap_cost(t,d,i,j) = min(d[i],min(d[j],valuation(t[i]-t[j],3)));

ap_min_pair(t,d,S) = {
  if(!#S,return(0));
  vecmin(vector(#S-1,k,ap_cost(t,d,S[1],S[k+1])+
    ap_min_pair(t,d,setminus(S,[S[1],S[k+1]]))))
};

ap_smith(t,d) = {
  my(B=sp_local(t), A=B*(mathnf(B~)~)^-1);
  for(i=1,matsize(A)[1],A[i,]*=3^sum(j=1,10,d[j]*bittest(i-1,j-1)));
  vecsort(apply(x->valuation(x,3),matsnf(mathnf(A~))))
};

ap_witness(rows,t,d,expected) = {
  my(words=mp_det(rows,[1..1024],t,d),c=valuation(content(words),3));
  my(M=Mat(apply(x->Col(x),rows))~, min_gap=+oo, max_gap=-oo, count=0);
  forsubset([10,5], subset,
    my(I=Vec(subset),J=setminus([1..10],I));
    my(L=vecextract(M,I,[1..5]),R=vecextract(M,J,[1..5]),detL=matdet(L));
    if(!detL || !matdet(R),next);
    my(U=R*L^-1, cost=+oo, optimum_count=0);
    forperm(5,sig,
      if(!prod(a=1,5,U[a,sig[a]]),next);
      my(val=sum(a=1,5,valuation(U[a,sig[a]],3)+ap_cost(t,d,J[a],I[sig[a]])));
      if(val<cost,cost=val; optimum_count=1,val==cost,optimum_count++)
    );
    my(gap=c-cost-2*valuation(detL,3));
    if(count==0,
      my(check=vector(1024,k,my(y=vector(10,i,if(bittest(k-1,i-1),[0,3^d[i]],[1,t[i]])));
        detL^2*matdet(matrix(5,5,a,b,U[a,b]*
          (y[I[b]][1]*y[J[a]][2]-y[I[b]][2]*y[J[a]][1]))))~);
      if(check!=words && check!=-words,error("bipartite determinant disagrees"))
    );
    if(gap<0 || (gap && optimum_count<2),error("invalid assignment bound"));
    min_gap=min(min_gap,gap); max_gap=max(max_gap,gap); count++
  );
  my(result=[c,count,min_gap,max_gap]);
  if(result!=expected,error("changed witness",result));
  print(["witness",result])
};

ap_run() = {
  my(t=[0,1,2,3,4,5,12,7,8,9], d=[8,9,10,8,9,10,3,3,3,3]);
  my(S=ap_smith(t,d), lower=ap_min_pair(t,d,[1..10]));
  if(#S!=42 || lower!=S[1] || [S[1],S[42]]!=[0,21],error("unexpected Smith bounds"));
  print(["matching minimum",lower,"Smith exponents",S,"digits",S[42]-S[1]+1]);
  my(flat=ap_smith(vector(10,i,0),vector(10,i,6)));
  if(flat!=vector(42,i,30),error("common-depth homothety"));
  print(["common lattice at depth six",flat[1],flat[42],"digits",1]);
  my(pins=[1,2,3,5,6,7,10],free=setminus([1..10],pins));
  my(vectors=[[25,-16200,-342900,-5451300,33,-276804,-5816448,-92250576],
              [0,275,-9625,-278025,1,-6313,-132681,98934903]]);
  my(checks=[[20,180,13,23],[17,210,12,29]]);
  for(k=1,2,my(v=vectors[k],rows=vector(10,i,
    my(j=setsearch(free,i));if(!j,[1,t[i],t[i]^2,t[i]^3,0],
      j==3,[0,0,0,0,1],concat(v[4*j-3..4*j],[1]))));
    ap_witness(rows,t,d,checks[k])
  )
};
iferr(ap_run(),err,print(err);quit(1));
quit;
