\\ Run from the Othello root with PARI/GP 2.17.3.
cluster_library_only=1;
read("notes/C1311/clustered-sextets.gp");
rank_mode=getenv("C1311_RESONANCE_RANKS")=="1";
cheap=[1,2,3]; shallow=[1,2,3,4]; deep=[5,9,17,33];
critical=concat(shallow,deep);
word_cost(q,id)=sum(i=1,6,bittest(id-1,i-1)*q[i]);
weighted_rows(rows,q,p,ids)=matdiagonal(vector(#ids,i,p^word_cost(q,ids[i])))*vecextract(rows,ids,[1..5]);
last_exponent(m,p)=valuation(vecmax(smith_nonzero(m~)),p);
min_cost(z,q,p)=vecmin(vector(64,i,if(z[i],word_cost(q,i)+valuation(z[i],p),+oo)));
chart(f,p)={
  my(j=matrix(64,5),v=jet_data(f,p),r,k,t=0);
  for(i=1,64,j[i,]=test_row(f,i-1)*central);
  r=vecextract(j,shallow,[1..5]); k=primitive(matkerint(r)[,1]);
  for(i=1,5,for(l=i+1,6,t=max(t,valuation(matdet(matconcat([f[i][,1],f[l][,1]])),p))));
  my(b=last_exponent(vecextract(j,cheap,[1..5]),p),g=valuation(v[2][4],p));
  my(kj=vector(4,i,valuation(j[deep[i],]*k,p)));
  require(b<=8*t && g<=7*t && vecmax(kj)<=4*t,"Bracket bounds");
  return([j,v[2],j*k,b,g,kj,t]);
};
prove_case(info,q,p)={
  my(j=info[1],u=q[1],v=q[2],s=u+v,delta=q[3..6]-vector(4,i,s));
  my(t=max(info[5],vecmin(delta+info[6])),d=vecmin(delta));
  if(u<max(info[4]+max(0,-d),t-d),return(0));
  my(c=last_exponent(weighted_rows(j,q,p,[1..64]),p));
  my(cg=min_cost(info[2],q,p),ck=min_cost(info[3],q,p));
  require(c==s+t && max(cg,ck)==c,"Two-direction optimum");
  return(1);
};
binary_examples()={
  my(f=pair_frames(2,[1,1,2]),a=chart(f,2),q0=[2,2,4,4,5,5]);
  my(m=weighted_rows(a[1],q0,2,critical),smith=smith_nonzero(m~));
  require(smith==[1,4,8,32,8448] && a[2][4]==528 && min_cost(a[2],q0,2)==8,"Binary base certificate");
  my(plane=matdiagonal([4,4,2,2,1,1])*veronese(f,3),cases=[[2,2],[2,7],[3,8],[4,10],[6,6],[7,12]],out=List());
  for(i=1,#cases,
    my(u=cases[i][1],v=cases[i][2],s=u+v,q=[u,v,s,s,s+1,s+1],slots=weighted_slots(f,q,2));
    my(z=image_cycle(slots,plane),proper=proper_blocks(slots),both=matconcat([proper,z[2]]));
    my(indices=[vecprod(smith_nonzero(proper)),vecprod(smith_nonzero(both))]);
    require(valuation(z[1],2)==s+10 && content(z[2])==1 && indices==[2^u,1],"Balanced conic");
    require(last_exponent(weighted_rows(a[1],q,2,critical),2)==s+4 && min_cost(a[2],q,2)==s+4,"Binary weighted jets");
    if(rank_mode,rank_job(Str("proper-",u,"-",v),proper,4);rank_job(Str("balanced-",u,"-",v),both,5));
    listput(out,concat(cases[i],indices));
  );
  return([smith,a[2][4],min_cost(a[2],q0,2),valuation(image_cycle(weighted_slots(f,q0,2),plane)[1],2),Vec(out)]);
};
general()={
  my(out=List());
  forprime(p=2,5,
    my(families=[pair_frames(p,[1,1,2]),pair_frames(p,[2,2,1]),vector(6,i,[1,0;p*(i-1),1])],n=0);
    for(h=1,3,
      my(a=chart(families[h],p));
      for(u=2,12,forstep(v=u,u+4,2,forstep(d=-5,5,2,
        my(s=u+v,q=[u,v,s+d,s+d+1,s+d+3,s+d+5]);
        if(q[3]>=v,n+=prove_case(a,q,p));
      )));
    );listput(out,[p,n]);
  );return(Vec(out));
};
\\ Five bracket matchings from the integral basis of the four-deep calculation.
matching_basis=[[1,2,3,4,5,6],[1,2,3,5,4,6],[1,3,2,4,5,6],[1,5,2,6,3,4],[1,3,2,5,4,6]];
collision_sample(p,d)={
  my(l=p^d,frames=concat(vector(l,i,[1,0;i-1,1]),vector(l/p,i,[p*(i-1),-1;1,0])));
  my(count=0,ratio=0,hist=Map());
  forsubset([#frames,6],ids,
    if(#ids!=6,next);
    my(f=vector(6,i,frames[ids[i]]),j=matrix(7,5),excess=0);
    for(i=2,6,excess+=vecmax(vector(i-1,k,valuation(matdet(matconcat([f[i][,1],f[k][,1]])),p))));
    for(i=1,7,
      my(x=vector(6,k,f[k][,1+(k==i-1)]));
      for(k=1,5,my(h=matching_basis[k]);j[i,k]=prod(t=1,3,matdet(matconcat([x[h[2*t-1]],x[h[2*t]]]))));
    );
    my(a=last_exponent(j,p));
    require(4*a<=3*excess,"Collision tree bound failed");
    if(excess,ratio=max(ratio,a/excess));
    my(n=0);mapisdefined(hist,a,&n);mapput(hist,a,n+1);count++;
  );
  return([p,d,count,Vec(hist),vector(#Vec(hist),i,mapget(hist,Vec(hist)[i])),numerator(ratio),denominator(ratio)]);
};
five_ray_example()={
  my(p=2,slopes=[70,81,83,14,15,62],f=vector(6,i,[1,0;slopes[i],1]),u=2,e=[0,0,0,1,5]);
  my(a=chart(f,p),j=a[1],cheap0=vecextract(j,[1,2],[1..5]),w=matkerint(cheap0));
  my(ids=concat(vector(5,i,1+2^i),vector(5,i,2+2^i)),jj=vecextract(j,ids,[1..5]));
  my(mul=matdiagonal(vector(10,i,p^(e[1+(i-1)%5]+u*(i>5)))));
  my(sm=smith_nonzero((mul*jj*w)~),scores=vector(6));
  scores[1]=valuation(content(mul*vecextract(a[2]~,ids)),p);
  for(i=1,5,
    my(k=primitive(matkerint(vecextract(j,[1,2,1+2^i,2+2^i],[1..5]))[,1]));
    scores[i+1]=valuation(content(mul*jj*k),p);
  );
  my(z=veronese(f,3));z[1,]=[0,1,0];
  my(v=primitive(vector(64,m,matdet(matrix(6,6,i,k,z[i,(k+1)\2]*f[i][1+(k-1)%2,1+bittest(m-1,i-1)]))))~);
  my(score=valuation(content(mul*vecextract(v,ids)),p),b=last_exponent(cheap0,p));
  require(sm==[2,12,48] && b==1 && scores==[3,2,1,2,1,2] && score==4,"Five-ray plane");
  for(n=4,12,my(q=concat([u],e+vector(5,i,n)));require(min_cost(v,q,p)==n+4 && last_exponent(weighted_rows(j,q,p,[1..64]),p)==n+4,"Five-ray exact optimum"));
  return([sm,b,scores,score]);
};
run()={
  my(b=binary_examples());if(rank_mode,return());
  print("{\"binary_base_smith\":",b[1],",\"primitive_conic_shallow_evaluation\":",b[2],",\"base_weight\":",b[3],",\"balanced_base_image_exponent\":",b[4],",\"binary_samples_u_v_lower_index_augmented_index\":",b[5],",\"eligible_profiles_checked_by_prime\":",general(),",\"five_ray_smith_cheap_exponent_six_line_scores_free_row_score\":",five_ray_example(),",\"collision_sphere_checks_p_depth_count_exponents_counts_max_ratio\":",[collision_sample(2,3),collision_sample(3,2),collision_sample(5,1)],"}");
};
iferr(run(),failure,print(failure);quit(1));
