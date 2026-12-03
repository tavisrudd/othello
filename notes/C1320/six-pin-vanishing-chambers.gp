\\ Run from the repository root, with a two-gigabyte PARI stack.
read("notes/C1320/six-pin-small-prime-chambers.gp");

vc_products(Q,T,region) = {
  my(A=sp_local(Q),mask=sum(i=1,#Q,if(Q[i]<=6,2^(i-1),0)));
  my(test=select(w->!bitand(w-1,mask),[1..2^#Q]));
  my(kernel=matker(vecextract(A,test,[1..matsize(A)[2]])));
  if(!#kernel,return());
  my(F=sp_saturate(A*kernel,sp_weights(Q),region));
  my(G=sp_saturate(sp_local(T),sp_weights(T),region));
  my(qr=sp_project(Q),tr=sp_project(T));
  for(i=1,#F[2],for(j=1,#G[2],
    listput(vc_columns,vector(1024,k,F[1][qr[k],i]*G[1][tr[k],j])~);
    listput(vc_weights,F[2][i]+G[2][j])));
};

\\ The sample chooses rational pivots; only the independent base/ray checks
\\ determine the certified domain. Every one of the 26 exponents is checked.
vc_check(p, cap, sample, tie, base, rays, ones) = {
  local(sp_inequalities=Map(),vc_columns=List(),vc_weights=List());
  my(region=concat([[p],sample,tie]));
  for(r=2,cap,forsubset([10,2*r],q,
    my(Q=Vec(q));if(#select(i->i<=6,Q)>=4,vc_products(Q,setminus([1..10],Q),region))));
  my(S=matconcat(Vec(vc_columns)));
  my(result=sp_eliminate(S,sp_weights([1..10]),Vec(vc_weights),26,region));
  my(inequalities=Mat(sp_inequalities));
  for(i=1,matsize(inequalities)[1],
    my(slope=inequalities[i,1],constant=inequalities[i,2]);
    if(slope*base~+constant<0,error("pivot comparison fails at the base ",base));
    foreach(rays,ray,if(slope*ray~<0,error("pivot comparison fails on ray ",ray))));
  for(i=1,26,
    my(term=result[1][i],slope=term[2..3],allowed=(i>26-ones));
    if(term[1]+slope*base~!=allowed,error("wrong valuation at the base"));
    foreach(rays,ray,if(slope*ray~!=0,error("valuation varies along ray"))));
  print([p,2*cap,base,rays,#vc_columns,ones]);
};

vc_all() = {
  vc_check(2,3,[2,8],[0,1],[2,1],[[0,1]],0);
  vc_check(2,3,[8,1],[1,0],[3,1],[[1,0]],0);
  vc_check(2,3,[3,2],[1,1],[3,2],[[1,0],[0,1]],0);
  vc_check(3,3,[2,2],[1,1],[2,2],[[1,0],[0,1]],2);
  vc_check(3,4,[2,1],[0,0],[2,1],[],1);
  vc_check(3,4,[2,8],[0,1],[2,2],[[0,1]],1);
  vc_check(3,4,[8,1],[1,0],[3,1],[[1,0]],2);
  vc_check(3,4,[3,2],[1,1],[3,2],[[1,0],[1,1]],2);
  vc_check(3,4,[5,11],[1,1],[3,3],[[0,1],[1,1]],2);
};
iferr(vc_all(), err, print(err);quit(1));
quit;
