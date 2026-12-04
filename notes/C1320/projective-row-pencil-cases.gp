read("notes/C1320/decet-unit-chart.gp");
read("notes/C1320/projective-row-pencil.gp");
pp_proper(R) = {
  my(columns=List());
  for(r=1,2,forsubset([10,2*r],subset,
    my(S=Vec(subset),T=setminus([1..10],S),A=chart_basis(S)[1],B=chart_basis(T)[1]);
    my(q=sp_project(S),t=sp_project(T));
    for(i=1,matsize(A)[2],for(j=1,matsize(B)[2],
      listput(columns,vector(#R,k,A[q[R[k]],i]*B[t[R[k]],j])~)
    ))
  ));
  matconcat(Vec(columns))
};
pp_a(t)=[1,t,t^2,t^3,0];
pp_b(t)=[0,1,t+1,t*(t+1),1];
pp_column(M,R) = { vector(#R,i,
    my(w=R[i]-1);
    chart_prime^sum(j=1,10,bittest(w,j-1)*slot_weights[j][1]) *
      matdet(matrix(10,10,j,k,my(z=bittest(w,j-1));M[j][(k-1)%5+1]*if(k<=5,1-z,if(z,1,j-1))))
  )~ };
pp_pencil(R,u,v,full) = {
  my(C=vector(10,i,if(i<=6,pp_a(i-1),pp_b(i-1))));
  my(options=if(full,vector(5,i,vector(5,j,i==j)),[pp_b(v-1),pp_a(v-1)]));
  my(pair=vector(2,k,
    C[u]=if(k==1,pp_b(u-1),pp_a(u-1));
    matconcat(vector(#options,j,C[v]=options[j];pp_column(C,R)))
  ));
  pc_span(pair[1],pair[2],chart_prime)
};
pp_run(p,d) = {
  local(chart_prime=p,slot_weights=apply(x->[x],d),sample=[1]~);
  my(R=chart_basis([1..10])[2],P=Mod(pp_proper(R),p));
  my(V=pp_column(vector(10,i,vector(5,j,(i-1)^(j-1))),R));V/=content(V);
  my(base=matconcat([P,Mod(V,p)])); print(["base",matrank(P),matrank(base)]);
  for(u=7,9,for(v=u+1,10,for(full=0,1,
    my(result=pp_pencil(R,u,v,full),G=result[1]);
    print([u-1,v-1,full,result[4],result[5],matrank(G),matrank(matconcat([base,G])),result[3],result[6]])
  )))
};

pp_synthetic(p) = {
  my(A=[1,0;0,0;0,0],B=[0,0;0,1;0,0],result=pc_span(A,B,p));
  my(endpoints=[matrank(A),matrank(B)]);
  if(endpoints!=[1,1] || result[4]!=2 || matrank(result[1])!=2 ||
    result[1][3,]!=[0,0],error("diagonal rank-drop test failed",p));
  foreach(result[2],v,
    if(matrank(v[1]*A+v[2]*B)!=2,error("selected exceptional specialization",v))
  );
  print(["diagonal",p,endpoints,result[4],result[5],matrank(result[1])]);

  foreach([1,7],h,
    A=[1,0;0,0;0,0;0,p^h];
    B=[0,0;0,1;p^h,0;0,0];
    result=pc_span(A,B,p);
    my(left=Mod(pc_saturate(A),p),right=Mod(pc_saturate(B),p));
    if(matrank(left)!=2 || matrank(right)!=2 ||
      matrank(matconcat([left,right]))!=4 ||
      result[4]!=2 || result[5]!=2 || matrank(result[1])!=4,
      error("opposite endpoint test failed",p,h)
    );
    print(["opposite",p,h,matrank(left),matrank(right),matrank(result[1]),vecmax(result[3]),result[6]])
  )
};

pp_cases() = {
  foreach([2,3],p,pp_synthetic(p));
  pp_run(3,[8,8,8,8,8,8,3,3,3,3])
};
iferr(pp_cases(),err,print(err);quit(1));
quit;
