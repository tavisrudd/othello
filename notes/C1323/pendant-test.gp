\\ Six slots: compare word-test lattice bases from minor descent with Lie kernels.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

matchingValues(slots)={
  my(n=#slots, ms=a_matchings([1..n]));
  matrix(2^n,#ms,w,j,prod(k=1,n/2,
    my(i=ms[j][k][1],l=ms[j][k][2]);
    matdet(matconcat([slots[i][,1+bittest(w-1,i-1)],slots[l][,1+bittest(w-1,l-1)]]))))
};

localBasis(slots,p)={
  my(A=matchingValues(slots),choice=matindexrank(A),rows=choice[1],r=#rows);
  A=vecextract(A,choice[2]);
  while(1,
    my(B=matrix(r,r,i,j,A[rows[i],j]),C=A*B^(-1),replaced=0);
    for(i=1,matsize(C)[1],for(j=1,r,if(valuation(C[i,j],p)<0,
      rows[j]=i;replaced=1;break(2))));
    if(!replaced,return([C,rows])));
};

properFactors(slots,p)={
  my(n=#slots,total=2^n-1,base=localBasis(slots,p),rows=base[2],columns=List());
  for(mask=1,total-1,if(bittest(mask,0)&&hammingweight(mask)%2==0,
    my(left=a_positions(mask,n),right=a_positions(total-mask,n),
       B=localBasis(vector(#left,i,slots[left[i]]),p)[1],
       C=localBasis(vector(#right,i,slots[right[i]]),p)[1]);
    for(i=1,matsize(B)[2],for(j=1,matsize(C)[2],
      listput(columns,vector(#rows,k,B[1+a_subword(rows[k]-1,left),i]*C[1+a_subword(rows[k]-1,right),j])~)))));
  my(M=matconcat(Vec(columns)),den=denominator(M));
  a_require(den%p!=0 && matrank(M)==#rows,"nonintegral or deficient product span");
  vecsort(select(t->t>1,apply(x->p^valuation(x,p),matsnf(mathnf(den*M)))))
};

treeDistance(A,B,p)={
  my(C=A^(-1)*B);
  valuation(matdet(C),p)-2*valuation(content(C),p)
};
pendants(slots,p)={
  my(n=#slots,D=matrix(n,n,i,j,treeDistance(slots[i],slots[j],p)));
  vector(n,i,my(length=+oo);
    for(j=1,n,for(k=j+1,n,if(i!=j && i!=k,length=min(length,(D[i,j]+D[i,k]-D[j,k])/2))));
    length)
};

check(slots,p)={
  my(factors=properFactors(slots,p),reference=vecsort(a_setup(slots)[5][1]));
  a_require(factors==reference,"minor descent disagrees with Lie-equation saturation");
  [pendants(slots,p),factors]
};
frame(r,d,p)=[1,0;r,p^d];

run()={
  my(r=[0,3,1,2,4,5],gap=check(vector(6,i,frame(r[i],4*i,3)),3));
  my(inside=check([[1,0;9,27],[1,0;18,27],[1,0;22,81],[21,-27;1,0],[1,0;6,3],[1,0;11,9]],3));
  a_require(gap[2]==[81] && vecmin(gap[1])==3 && inside[2]==[3] && vecmin(inside[1])==0,"marked examples");
  my(stats=List());
  foreach([2,3,5],p,
    setrand(132300+p);
    my(leaf=0,interior=0,failLeaf=0,failInterior=0);
    for(trial=1,36,
      my(slots=vector(6,i,my(t=random(p^3),d=random(6));
        if(random(2),frame(t,d,p),[t,-p^d;1,0])));
      my(out=check(slots,p),s=vecmin(out[1]),pred=if(s,[p^s],[]));
      if(s,leaf++;failLeaf+=(out[2]!=pred),interior++;failInterior+=(out[2]!=pred)));
    listput(stats,[p,leaf,failLeaf,interior,failInterior]));
  print("{\"gap\":",gap,",\"interior\":",inside,",\"trials_by_prime\":",Vec(stats),"}")
};
iferr(run(),failure,print(failure);quit(1));
