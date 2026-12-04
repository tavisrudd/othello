read("notes/C1320/ternary-decet-words.gp");

oc_tests(slots,mask,t,d) = vector(#slots,i,if(bittest(mask,i-1),[0,3^d[slots[i]]],[1,t[slots[i]]]));
oc_kron(v,w) = concat(w[1]*v,w[2]*v);
oc_matrix(rows) = Mat(apply(v->Col(v),rows))~;

oc_left(pins,h,t,d) = {
  my(v=vector(#pins,k,vector(h,j,t[pins[k]]^(j-1))));
  matrix(2^#pins,2*h,i,k,
    my(z=oc_tests(pins,i-1,t,d),row=(k-1)\2+1,b=(k-1)%2+1);
    my(L=vector(#pins,j,oc_kron(v[j],z[j])));
    matdet(oc_matrix(concat(L,[vector(2*h,j,j==row+h*(b-1))])))
  )
};

oc_right(free,s,power,t,d) = {
  my(q=vector(#free,j,vector(s,k,t[free[j]]^(power*(k-1)))));
  matrix(2^#free,2*(s+1),i,k,
    my(z=oc_tests(free,i-1,t,d),row=(k-1)\2+1,b=(k-1)%2+1);
    my(rest=setminus([1..#free],[row]));
    (-1)^(row-1)*z[row][b]*matdet(oc_matrix(vector(2*s,l,oc_kron(q[rest[l]],z[rest[l]]))))
  )
};

oc_pair(L,B,h,s) = {
  matrix(matsize(L)[1]*matsize(B)[1],h*(s+1),i,k,
    my(n=matsize(B)[1],a=(i-1)\n+1,b=(i-1)%n+1,left=(k-1)%h,right=(k-1)\h);
    sum(l=1,2,L[a,2*left+l]*B[b,2*right+l])
  )
};

oc_case(pins,power,rank_expected,t,d,R,dual) = {
  my(h=(#pins+1)/2,s=5-h,free=setminus([1..10],pins));
  my(L=oc_left(pins,h,t,d),B=oc_right(free,s,power,t,d));
  my(U=mathnf(L~)~,V=mathnf(B~)~,compressed=oc_pair(U,V,h,s));
  my(C=matrix(1024,h*(s+1)));
  for(j=1,h*(s+1),
    my(rows=vector(10,i,my(l=setsearch(free,i));
      if(!l,concat(vector(h,a,t[i]^(a-1)),vector(s)),
        concat(vector(h,a,j==(l-1)*h+a),vector(s,a,t[i]^(power*(a-1)))))));
    C[,j]=mp_det(rows,[1..1024],t,d)
  );
  my(via_messages=mathnf(compressed~),direct=mathnf(C~));
  if(via_messages!=direct,error("integral row lattices disagree",pins,power));
  my(G=vecextract(C,R,[1..h*(s+1)])*(via_messages~)^-1,rank=matrank(dual*Mod(G,3)));
  if(rank!=rank_expected,error("residual rank changed",pins,power));
  print([pins,power,matsize(U)[1],matsize(V)[1],matsize(compressed)[1],rank])
};

oc_run() = {
  my(t=[0,1,2,3,4,5,12,7,8,9],d=[8,9,10,8,9,10,3,3,3,3]);
  my(H=mp_basis([1..10],t,d),R=Vec(matindexrank(Mod(H,3))[1]));
  my(P=mp_proper(R,t,d),V=mp_det(mp_rows(t,[],[],[]),R,t,d));
  my(dual=matker(matconcat([P,Mod(V/content(V),3)])~)~);
  oc_case([1,2,3,5,6,7,10],1,2,t,d,R,dual);
  oc_case([1,4,7,8,9],1,2,t,d,R,dual);
  oc_case([1,4,7,8,9],2,0,t,d,R,dual)
};
iferr(oc_run(),err,print(err);quit(1));
quit;
