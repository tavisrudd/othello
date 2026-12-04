read("notes/C1320/ternary-decet-words.gp");
read("notes/C1320/projective-row-pencil.gp");
fm_columns(t,d,R,pins,j,u,power) = {
  my(free=setminus([1..10],pins), rest=setminus(free,[j]), active=setunion([j],rest[1..2]));
  my(q=vector(10,k,if(k==j,[1,u],[1,t[k]^power])));
  matconcat(vector(9,k,my(rows=vector(10,i,my(b=setsearch(active,i));
    if(setsearch(pins,i),[1,t[i],t[i]^2,0,0],concat(vector(3,a,b && (b-1)*3+a==k),q[i]))));
    mp_det(rows,R,t,d)))
};
fm_coupled(t,d,R,pins,values) = {
  my(free=setminus([1..10],pins),active=free[1..3]);
  matconcat(vector(9,k,my(rows=vector(10,i,my(b=setsearch(active,i),f=setsearch(free,i));
    if(f,concat(vector(3,a,b && (b-1)*3+a==k),[1,values[f]]),[1,t[i],t[i]^2,0,0])));
    mp_det(rows,R,t,d)))
};

fm_test() = {
  my(t=[0,1,2,3,4,5,12,7,8,9],d=[8,9,10,8,9,10,3,3,3,3]);
  my(H=mp_basis([1..10],t,d),R=Vec(matindexrank(Mod(H,3))[1]),P=mp_proper(R,t,d));
  my(V=mp_det(mp_rows(t,[],[],[]),R,t,d),dual=matker(matconcat([P,Mod(V/content(V),3)])~)~);
  my(pins=[1,4,7,8,9],free=setminus([1..10],pins));
  foreach(free,j,
     my(A=fm_columns(t,d,R,pins,j,0,2),B=fm_columns(t,d,R,pins,j,1,2)-A);
     my(W=pc_saturate(matconcat([A,B])),res=pc_span(A,B,3));
     my(record=[j,matsize(W)[2],matrank(dual*Mod(W,3)),res[4],res[5],matrank(dual*res[1]),#res[2],#res[3]]);
     if(record[2..6]!=[15,2,9,6,0],error("unexpected projective span",record));
     print(["one moving quotient row",record])
  );
  my(old=apply(x->x^2,vecextract(t,free)),target=apply(x->(14*x-8)/(7-x),vecextract(t,free)));
  if(target!=[1,4,16,31,-59],error("projective transport"));
  my(ranks=vector(4,k,my(values=old);
    for(j=1,2,if(bittest(k-1,j-1),values[3+j]=target[3+j]));
    matrank(dual*Mod(pc_saturate(fm_coupled(t,d,R,pins,values)),3))));
  if(ranks!=[0,0,0,2],error("two moving quotient rows",ranks));
  print(["two-row square",old,target,ranks])
};
iferr(fm_test(),err,print(err);quit(1));
quit;
