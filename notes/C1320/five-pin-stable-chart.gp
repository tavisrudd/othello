\\ Reference-plane cofactor checks in the finite residue fields.
sc_matrix(rows) = Mat(apply(v->Col(v),rows))~;
sc_tensor(v,z) = concat(z[1]*v,z[2]*v);
sc_test(q) = {
  my(P=[1..5], pair=[], triple=[]);
  forsubset([5,2],G,
    my(D=setminus(P,Vec(G)));
    if(matdet(vecextract(q,[1,2],Vec(G))) &&
      prod(i=1,3,matdet(vecextract(q,[1,2],setminus(D,[D[i]])))),
      pair=Vec(G);triple=D;break)
  );
  if(!#pair,error("no stable partition"));
  my(W=matker(q)~, R=matrix(6,6), L=matrix(6,6));
  for(i=1,3,for(b=1,2,
    my(j=triple[i],J=setunion(pair,[j]),idx=2*i+b-2);
    my(Z=vector(5,k,my(bit=if(setsearch(J,k),b,3-b));[bit==1,bit==2]));
    for(k=1,3,for(e=1,2,
      my(l=triple[k],rest=setminus(P,[l]));
      R[idx,2*k+e-2]=(-1)^(l-1)*Z[l][e]*
        matdet(sc_matrix(vector(4,n,sc_tensor(Vec(q[,rest[n]]),Z[rest[n]]))));
      my(last=sc_tensor(Vec(W[,l]),[e==1,e==2]));
      L[idx,2*k+e-2]=matdet(sc_matrix(concat(vector(5,n,sc_tensor(Vec(W[,n]),Z[n])),[last])))
    ))
  ));
  if(!matdet(R) || !matdet(L),error("missing cofactor pivot"));
  1
};
sc_run() = {
 foreach([2,3,5,7],p,
  my(total=0,stable=0);
  for(a=0,p,for(b=0,p,
    my(v=[0,1,p,a,b],coords=vector(5,i,if(v[i]==p,[0,1],[1,v[i]])));
    total++;
    if(vecmax(vector(5,i,sum(j=1,5,v[i]==v[j])))>2,next);
    stable+=sc_test(Mod(sc_matrix(coords)~,p))
  ));
  print([p,total,stable])
 )
};
iferr(sc_run(),err,print(err);quit(1));
quit;
