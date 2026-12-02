\\ Run from the Othello root using PARI/GP 2.17.3.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

power_example()={
  my(slopes=[0,66,37,103,0,174],vertices=vector(6,i,if(i<=4,[1,0;slopes[i],180],[slopes[i],-180;1,0])));
  my(sets=0,exceptional=0,proper,special);
  forvec(ids=vector(6,i,[1,6]),
    my(slots=vector(6,i,vertices[ids[i]]),sm=smith_nonzero(proper_blocks(slots)));
    sets++;
    if(#Set(ids)==6,
      require(sm==[1,1,1,1,30],"Index on the six distinct types");special=sm;exceptional++,
      require(sm==[1,1,1,1,1],"Unexpected index with a repeated type")
    );
  ,1);
  require(sets==462 && exceptional==1,"Incomplete multiplicity coverage");
  proper=proper_blocks(vertices);
  my(image=image_cycle(vertices,veronese(vertices,3)),full=smith_nonzero(matconcat([proper,image[2]])));
  require(full==[1,1,1,1,1] && image[1]==194400,"Global conic image");
  my(both=matconcat([proper,image[2]]));
  my(binary_rows=vector(matsize(both)[2],i,select(j->both[j+1,i]%2,[0..63])));
  return([slopes,sets,sets-exceptional,special,image[1],full,binary_rows]);
};

pair_depth(rays,i,j,p,d)=min(d,valuation(matdet(matconcat([rays[i],rays[j]])),p));
best_bottleneck(rays,ids,p,d)={
  if(#ids==0,return(d));
  my(best=0);
  for(j=2,#ids,
    my(rest=select(t->t!=ids[1] && t!=ids[j],ids));
    best=max(best,min(pair_depth(rays,ids[1],ids[j],p,d),best_bottleneck(rays,rest,p,d)));
  );
  return(best);
};
central_exponent(slots,columns,p)={
  my(best=+oo);
  for(mask=1,63,if(bittest(mask,0) && hammingweight(mask)==3,
    my(row=vector(64,t,prod(i=1,6,slots[i][1+bittest(mask,i-1),1+bittest(t-1,i-1)])));
    best=min(best,valuation(content(row*columns),p));
  ));
  return(best);
};
check_equal(slots,p,depth)={
  my(rays=vector(6,i,slots[i][,1]),expected=4*depth-best_bottleneck(rays,[1..6],p,depth));
  my(lattice=satcols(matching_columns(slots)),raw=matrix(6,3),used=List());
  for(i=1,6,
    my(v=slots[i][,1],j=0);
    while(sum(k=1,#used,matdet(matconcat([used[k],v]))==0),j++;v=slots[i][,1]+j*slots[i][,2]);
    listput(used,v);raw[i,]=[v[1]^2,v[1]*v[2],v[2]^2];
  );
  my(point=primitive(image_cycle(slots,raw)[2]));
  require(central_exponent(slots,lattice,p)==expected && central_exponent(slots,point,p)==expected,"Bottleneck formula or primitive conic failed");
  return(expected);
};
check_sphere(p,d)={
  my(q=p^d,rays=concat(vector(q,i,[1,0;i-1,q]),vector(q/p,i,[p*(i-1),-q;1,0])));
  my(hist=Map(),sets=0);
  forvec(ids=vector(6,i,[1,#rays]),
    my(m=check_equal(vector(6,i,rays[ids[i]]),p,d),count=0);
    mapisdefined(hist,m,&count);mapput(hist,m,count+1);sets++;
  ,1);
  require(sets==binomial(#rays+5,6),"Sphere coverage");
  return([p,d,sets,vector(matsize(Mat(hist))[1],i,Vec(Mat(hist)[i,]))]);
};
check_deep()={
  my(out=List());
  for(p=2,5,if(isprime(p),
    for(t=2,4,
      my(d=2*t+2,q=p^d,slopes=[0,p^t,p,p+p^(t+1),-1,-1]);
      my(s=vector(6,i,if(i<=4,ray_slope(slopes[i],q),[(i-5)*p^(t+1),-q;1,0])));
      listput(out,[p,d,check_equal(s,p,d)]);
    );
  ));
  return(Vec(out));
};
check_weighted()={
  my(examples=[[1,1,1,1,1,1],[1,1,2,2,2,2],[1,1,3,3,3,3],[1,2,7,8,9,10],[2,2,3,3,5,6],[2,3,4,5,5,6],[2,2,4,6,7,8],[2,2,5,6,7,8],[3,4,4,4,6,6]]);
  my(out=List());
  for(k=1,#examples,
    my(ds=examples[k],p=5,slots=vector(6,i,ray_slope(i-2,p^ds[i])),rows=veronese(slots,3));
    if(ds[3]>ds[1]+ds[2],
      rows=matrix(6,3,i,j,if(i<=2,j==3,if(j==3,0,slots[i][j,1]))));
    my(expected=vecsum(ds)-max(ds[3],ds[1]+ds[2]),lattice=satcols(matching_columns(slots)));
    my(point=primitive(image_cycle(slots,rows)[2]));
    require(central_exponent(slots,lattice,p)==expected && central_exponent(slots,point,p)==expected,"Weighted-star formula failed");
    listput(out,[ds,expected]);
  );
  return(Vec(out));
};
run()={
  my(powers=power_example(),binary=check_sphere(2,2),ternary=check_sphere(3,1),deep=check_deep(),weighted=check_weighted());
  print("{\"powers_slopes_patterns_trivial_smith_index_closed_binary_rows\":",powers,",\"spheres_prime_depth_patterns_scale_histogram\":[",binary,",",ternary,"],\"four_plus_two_prime_depth_scale\":",deep,",\"weighted_depths_scale\":",weighted,"}");
};
iferr(run(),failure,print(failure);quit(1));
