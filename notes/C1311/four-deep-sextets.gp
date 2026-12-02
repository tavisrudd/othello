\\ Run from the Othello root with PARI/GP 2.17.3.
cluster_library_only=1;
read("notes/C1311/clustered-sextets.gp");
deep_stream=getenv("C1311_DEEP_RANKS")=="1";

jet_cost(values,q,p)={
  my(cost=vector(64,i,if(values[i],valuation(values[i],p)+sum(j=1,6,bittest(i-1,j-1)*q[j]),+oo)));
  my(c=vecmin(cost));
  return([c,vecmin(vector(64,i,if(cost[i]==c,valuation(values[i],p),+oo)))]);
};
all_jets(f)={
  my(out=matrix(64,5));
  for(i=1,64,out[i,]=test_row(f,i-1)*central);
  return(out);
};
restricted(jets)=vecextract(jets,[1,2,3,4],[1..5]);
four_test(f,q,p)={
  my(j=all_jets(f),r=restricted(j),smith=smith_nonzero(r),kernel=matkerint(r));
  require(#smith==4 && matsize(kernel)[2]==1,"Four-point restriction rank");
  my(b=valuation(smith[4],p),k=jet_cost(j*kernel[,1],q,p),g=jet_cost(jet_data(f,p)[2],q,p));
  my(slots=weighted_slots(f,q,p),h=satcols(matching_columns(slots)));
  my(actual=vecsum(q)-valuation(content(central_words(slots,h)),p));
  my(d=vecmin(q[3..6])-q[1]-q[2]-b);
  require(d<0 || actual==k[1],"Deep product failed depth test");
  return([b,g[1],k[1],actual,d]);
};
paired_checks()={
  my(out=List());
  forprime(p=2,5,
    my(f=pair_frames(p,[1,1,1]));
    for(q=2,4,for(n=q,2*q+3,
      my(row=four_test(f,[q,q,n,n,n,n],p));
      require(row[1]==1 && row[2]==min(2*q+3,q+n+1) && row[3]==n+2 && row[4]==max(row[2],row[3]),"Paired depth formula");
      listput(out,[p,q,n,row[2],row[3],row[4]]);
    ));
  );
  return(Vec(out));
};
\\ At each threshold, extend a residue basis of evaluation rows.
\\ Equal rational and residue ranks give an integral adapted dual basis.
depth_flag(h,steps,label)={
  my(ids=[],wt=[],r=0,n=#steps,all=[1..matsize(h)[2]]);
  forstep(w=vecsum(steps),0,-1,
    my(rows=select(i->sum(k=1,n,bittest(i-1,k-1)*steps[k])==w,[1..2^n]));
    for(j=1,#rows,
      my(add=concat(ids,[rows[j]]),m=vecextract(h,add,all));
      if(matrank(Mod(m,2))>r,ids=add;wt=concat(wt,[w]);r++);
    );
    my(cumulative=select(i->sum(k=1,n,bittest(i-1,k-1)*steps[k])>=w,[1..2^n]));
    my(m=vecextract(h,cumulative,all));
    require(matrank(m)==r,"Rational and residue flag ranks differ");
    if(deep_stream && #rows && (w==vecsum(steps) || r==#all),rank_job(Str(label,"-",w),m,r));
    if(r==#all,break);
  );
  require(r==#all,"Incomplete flag");
  return([wt,h*vecextract(h,ids,all)^(-1)]);
};
flags(s,steps)={
  my(low=List(),full=[],basis=0);
  for(mask=1,63,if(hammingweight(mask)%2==0,
    my(ids=positions(mask,6),slot=vector(#ids,j,s[ids[j]]),v=vector(#ids,j,steps[ids[j]]));
    my(h=satcols(matching_columns(slot)),a=depth_flag(h,v,Str("support-",mask)));
    if(mask==63,full=a[1];basis=a[2],listput(low,[mask,a[1]]));
  ));
  my(weights=List(),info=Map());
  for(i=1,#low,mapput(info,low[i][1],low[i][2]));
  for(mask=1,62,if(hammingweight(mask)==2,
    my(pair=mapget(info,mask),quartet=mapget(info,63-mask));
    for(j=1,2,listput(weights,pair[1]+quartet[j]));
  ));
  my(counts=vector(3,i,sum(j=1,#weights,weights[j]==i+7)));
  require(full==[10,9,9,8,8] && counts==[1,14,15],"Unexpected proper-product weights");
  my(forms=central_words(s,basis));
  for(i=1,10,require(valuation(content(forms[i,4..5]),2)==valuation(content(forms[i,]),2),"Hyperplane normalization shifts"));
  return([full,counts]);
};
skew(n)={
  my(f=pair_frames(2,[1,1,2]),q=[n,n,2*n,2*n,2*n+1,2*n+1],s=weighted_slots(f,q,2));
  my(r=veronese(f,3),raw=image_cycle(s,r),z=image_cycle(s,matdiagonal([4,4,2,2,1,1])*r));
  my(h=satcols(matching_columns(s)),proper=proper_blocks(s),forms=central_words(s,h));
  my(sm=smith_nonzero(proper),hyper=hyperplane_index(forms,h,proper),weighted=matconcat([proper,z[2]]));
  my(raw_index=vecprod(smith_nonzero(matconcat([proper,raw[2]]))),combined=vecprod(smith_nonzero(weighted)));
  my(g=jet_cost(jet_data(f,2)[2],q,2),actual=vecsum(q)-valuation(content(forms),2));
  require(sm==[1,1,1,1,2^n] && hyper==2 && raw_index==4 && combined==1,"Skew indices");
  require(actual==g[1] && actual==2*n+4 && (n==2 || g[2]==4),"Skew conic weight");
  require(valuation(raw[1],2)==2*n+2 && valuation(z[1],2)==2*n+10,"Image normalization");
  if(deep_stream,rank_job(Str("proper-",n),proper,4);rank_job(Str("balanced-",n),weighted,5));
  return([n,sm[5],hyper,raw_index,combined,g[1],g[2],valuation(raw[1],2),valuation(z[1],2)]);
};
ray_frame(v)={my(u=v/content(v),z=bezout(u[1],u[2]));return([u[1],-z[2];u[2],z[1]]);};
\\ Each center in the hull lies on a specified root-to-leaf path.
center_check(n)={
  my(f=pair_frames(2,[1,1,2]),q=[n,n,2*n,2*n,2*n+1,2*n+1],seen=Map(),success=0);
  for(i=1,6,for(d=0,q[i],
    my(x=f[i][,1],key=[d,if(d==0,0,if(x[1]%2,1,2)),if(d==0,0,if(x[1]%2,x[2],x[1])%2^d)]);
    if(mapisdefined(seen,key),next);mapput(seen,key,1);
    my(base=f[i]*matdiagonal([1,2^d]),v=vector(6,j,base^(-1)*f[j][,1]));
    my(qc=vector(6,j,q[j]-d-2*valuation(content(v[j]),2)),frames=vector(6,j,ray_frame(v[j])));
    my(j=jet_data(frames,2),cost=jet_cost(j[2],qc,2));
    success+=(cost[1]-vecmax(qc)>=j[3]+cost[2]);
  ));
  return([n,#Vec(seen),success]);
};
run_deep()={
  my(f=pair_frames(2,[1,1,2]),s=weighted_slots(f,[2,2,4,4,5,5],2));
  my(flag=flags(s,[1,1,2,2,2,2]),ns=[2,3,4,6,10],sk=vector(#ns,i,skew(ns[i])));
  if(deep_stream,return());
  my(hull=[center_check(3),center_check(4)]);
  require(hull==[[3,29,0],[4,39,0]],"Hull first-jet counts");
  my(paired=paired_checks());
  my(f2=vector(6,i,[1,0;4*(i-1),1]),test=four_test(f2,[2,3,14,15,16,17],2));
  require(test[5]>=0,"Collision control should pass four-deep test");
  print("{\"skew_fields\":[\"N\",\"proper_index\",\"hyperplanes_plus_proper_index\",\"raw_plus_proper_index\",\"balanced_plus_proper_index\",\"optimal_weight\",\"minimizing_jet_valuation\",\"raw_image_valuation\",\"balanced_image_valuation\"],\"skew\":",sk,",\"full_weights_and_product_counts_8_9_10\":",flag,",\"hull_N_centers_first_jet_successes\":",hull,",\"contact_one_fields\":[\"p\",\"q\",\"n\",\"conic_weight\",\"product_weight\",\"optimal_weight\"],\"contact_one\":",paired,",\"collision_control_b_conic_product_optimum_margin\":",test,"}");
};
iferr(run_deep(),failure,print(failure);quit(1));
