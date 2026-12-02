\\ Native PARI/GP 2.17.3. Run from the Othello root.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");
require(ok, reason) = if(!ok, error(reason));
slots(mask, n) = select(i -> bittest(mask, i-1), [1..n]);
cross(u,v) = u[1]*v[2] - u[2]*v[1];
noncrossing(n) = {
  my(result=List());
  for(mask=0,2^n-1,
    if(hammingweight(mask)!=n/2,next);
    my(stack=List(), pairs=List(), good=1);
    for(i=1,n, if(bittest(mask,i-1),listput(stack,i),
      if(!#stack,good=0;break);
      listput(pairs,[stack[#stack],i]); listpop(stack)));
    if(good,listput(result,Vec(pairs))));
  Vec(result);
};
selectors(n) = {
  my(full=2^n-1, seen=vector(full+1,k,[]));
  seen[1]=[0];
  for(mask=1,full,
    if(hammingweight(mask)%2,next);
    my(part=mask, possibilities=List(), first=mask-bitand(mask,mask-1));
    while(part,
      if(bitand(part,first) && hammingweight(part)%2==0,
        my(idx=slots(part,n), leading=sum(i=1,#idx/2-1,2^(idx[i]-1)));
        foreach(seen[1+mask-part],smaller,listput(possibilities,bitor(leading,smaller))));
      part=bitand(part-1,mask));
    seen[1+mask]=Set(Vec(possibilities)));
  seen[1+full];
};
smith_trial(p,depths) = {
  my(d=vecsort(depths), n=#d, total=vecsum(d), matchings=noncrossing(n), picks=selectors(n));
  my(x=vector(n,i,if(i==1,[0,1],[1,i-2])), z=vector(n,i,if(i==1,[-1,0],[0,1])));
  require(n<=p+1,"repeat at the central vertex");
  my(A=matrix(2^n,#matchings));
  for(mask=0,2^n-1,
    my(v=vector(n,i,if(bittest(mask,i-1),z[i],x[i])), scale=p^sum(i=1,n,if(bittest(mask,i-1),d[i],0)));
    for(j=1,#matchings,A[1+mask,j]=scale*prod(k=1,n/2,cross(v[matchings[j][k][1]],v[matchings[j][k][2]]))));
  my(smith=select(u->u>0,matsnf(mathnf(A~))), observed=vecsort(apply(u->total-valuation(u,p),smith)));
  my(theory=vecsort(apply(mask->total-sum(i=1,n,if(bittest(mask,i-1),d[i],0)),picks)));
  require(observed==theory && #picks==binomial(n,n/2)/(n/2+1),"Smith factors or selector count");
  print1("{\"p\":",p,",\"depths\":",d,",\"smith_exponents\":",observed,"}");
};
conference() = {
  my(B=matrix(6,6,i,j,if(i==j,0,if(i==1 || j==1,1,if(abs(i-j)==1 || abs(i-j)==4,1,-1)))));
  require(B^2==5*matid(6),"conference square");
  for(mask=0,63,
    if(hammingweight(mask)!=3,next);
    my(I=slots(mask,6), J=slots(63-mask,6), sign=(-1)^sum(k=1,3,I[k]-k));
    my(c=B[I[1],I[2]]*B[I[2],I[3]]*B[I[3],I[1]]);
    require(sign*matdet(vecextract(B,I,J))==4*c,"complementary minor"));
  my(points=concat(concat(vector(121,k,[1,(k-1)\11,(k-1)%11]),vector(11,k,[0,1,k-1])),[[0,0,1]]));
  print1("[");
  forstep(s=-4,4,8,
    my(K=matker(Mod(B-s*matid(6),11))~, R=(K[,1..3])^(-1)*K, holes=List());
    for(i=1,4,for(j=i+1,5,for(k=j+1,6,require(matdet(vecextract(R,[1,2,3],[i,j,k]))!=0,"collinear triple"))));
    foreach(points,P,
      my(hit=0);
      for(i=1,5,for(j=i+1,6,if(matdet(matconcat([R[,i],R[,j],P~]))==0,hit=1;break(2))));
      if(!hit,listput(holes,P)));
    require(#holes==12,"uncovered point count");
    my(H=matrix(12,6,i,j,my(P=holes[i]); [P[1]^2,P[2]^2,P[3]^2,P[1]*P[2],P[1]*P[3],P[2]*P[3]][j]), C=matker(Mod(H,11)));
    require(matsize(C)==[6,1],"conic uniqueness");
    my(c=C[,1]/C[4,1], gram=[2*c[1],c[4],c[5];c[4],2*c[2],c[6];c[5],c[6],2*c[3]]);
    require(matdet(gram)!=0,"singular conic");
    print1(if(s>0,",",""),"{\"eigenvalue_mod_11\":",lift(Mod(s,11)),",\"holes\":",#holes,",\"conic\":",lift(Vec(c)),"}"));
  print1("]");
};
hitchin_axes(t) = [0,0,1,-1,t,-t;t,t,0,0,-1,-1;1,-1,t,t,0,0];
hitchin_fibre() = {
  my(t=Mod('x,'x^2-'x-1), root=2*t-1, A=hitchin_axes(t), Abar=hitchin_axes(1-t));
  my(C=(A~*A-(t+2)*matid(6))/t);
  require(C^2==5*matid(6) && A~*A/(2*(t+2))==(matid(6)+C/root)/2,"marked spectral projector");
  require(A*Abar~==matrix(3,3) && Abar~*Abar/(2*(3-t))==(matid(6)-C/root)/2,"conjugate Gale plane");
  my(H=Mod(hitchin_axes(3),5));
  require(matrank(H)==3 && H*H~==matrix(3,3),"Gale fixed plane at five");
  for(i=1,4,for(j=i+1,5,for(k=j+1,6,require(matdet(vecextract(H,[1,2,3],[i,j,k]))!=0,"arc at five"))));
  for(j=1,6,require((H[,j]~*H[,j])==0,"axis outside the residue conic"));
  my(W=[5,-1,-1,-1,-1,-1], quartic=4*sum(i=1,6,W[i]^4)-sum(i=1,6,W[i]^2)^2);
  require(quartic==324*5,"Coble fibre coordinate");
  print1("{\"coble_quartic\":",quartic,",\"coble_sheet_coordinate_squared\":",quartic/324,",\"self_dual_rank_mod_5\":",matrank(H),"}");
};
quotient_trial(p, depths) = {
  my(n=#depths, lattices=vector(n,i,ray_slope(i-2,p^depths[i])));
  my(proper=proper_blocks(lattices), before=smith_nonzero(proper));
  my(image=image_cycle(lattices,veronese(lattices,n/2)));
  my(after=smith_nonzero(matconcat([proper,image[2]])), rank=binomial(n,n/2)/(n/2+1));
  require(before==concat(vector(rank-1,i,1),[p^vecmin(depths)]) && after==vector(rank,i,1),"proper-product quotient");
  print1("{\"p\":",p,",\"depths\":",depths,",\"proper_smith\":",before,",\"with_image_smith\":",after,"}");
};
branch_audit() = {
  my(cases=[[3,[1,1,1,1]],[3,[0,2,4,5]],[5,[1,2,3,4,2,3]],[5,[2,2,8,10,10,12]],[7,[1,1,1,1,1,1,1,1]],[11,[1,1,2,3,5,5,6,8]],[11,[1,1,1,1,1,1,1,1,1,1]]]);
  print1("{\"smith_trials\":[");
  for(i=1,#cases,if(i>1,print1(","));smith_trial(cases[i][1],cases[i][2]));
  print1("],\"indecomposable_trials\":[");
  quotient_trial(3,[0,2,4,5]);print1(",");
  quotient_trial(5,[2,2,8,10,10,12]);
  print1("],\"conference_signed_minors\":20,\"conference_conics\":");
  conference();
  print1(",\"marked_hitchin_fibre\":");
  hitchin_fibre();
  print("}");
};
iferr(branch_audit(),failure,print(failure);quit(1));
