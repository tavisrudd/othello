\\ Run from the Othello root with gp -fq notes/C1320/decet-middle-stem.gp
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

ms_words(slots,matchings)={
  my(n=#slots);
  matrix(2^n,#matchings,i,j,
    prod(k=1,#matchings[j],
      my(a=matchings[j][k][1],b=matchings[j][k][2],
         u=slots[a][,1+bittest(i-1,a-1)],v=slots[b][,1+bittest(i-1,b-1)]);
      u[1]*v[2]-u[2]*v[1]))
};
ms_diag(H)={
  matrix(192,matsize(H)[2],i,j,
    my(w=(i-1)\3,k=(i-1)%3);
    if(k==1,H[4*w+2,j]+H[4*w+3,j],H[4*w+1+if(k==2,3,0),j]))
};
ms_min_slope(B,w)={
  my(r=matsize(B)[2],last=0,total=0);
  for(k=vecmin(w),vecmax(w),
    my(ids=select(i->w[i]<=k,[1..#w]),now=matrank(vecextract(B,ids,[1..r])));
    total+=k*(now-last);last=now);
  a_require(last==r,"minimum-weight rank");
  total
};
ms_g(B,w)={
  my(C=matrix(#w,matsize(B)[2],i,j,2^w[i]*B[i,j]));
  valuation(matdet(mathnf(C~)),2)
};

\\ A minimum-slope basis for one direction, keeping the actual row indices.
ms_basis(B,w)={
  my(order=vecsort(vector(#w,i,[w[i],i])),ix=List(),r=matsize(B)[2],s=0);
  for(j=1,#order,
    my(i=order[j][2],cand=concat(Vec(ix),[i]));
    if(matrank(vecextract(B,cand,[1..r]))>#ix,listput(ix,i);s+=w[i]);
    if(#ix==r,break));
  [s,Vec(ix)]
};
ms_fan()={
  my(fr=vecsort(Set(concat(vector(6,k,vector(k+1,j,(j-1)/k))))),rays=List());
  foreach(fr,x,listput(rays,[numerator(x),denominator(x)]));
  forstep(i=#fr-1,1,-1,listput(rays,[denominator(fr[i]),numerator(fr[i])]));
  Vec(rays)
};
ms_g2(point)={
  if(mapisdefined(ms_cache,point),return(mapget(ms_cache,point)));
  my(weights=vector(3,i,point[1]*ms_u[i]+point[2]*ms_v[i]),
     vals=vector(3,i,ms_g(ms_B[i],weights[i])));
  mapput(ms_cache,point,vals);
  vals
};
ms_grid(s,t) = ms_g2(s*ms_a+t*ms_b)-s*ms_sa-t*ms_sb;
ms_box(s0,t0,s1,t1)={
  my(lo=ms_grid(s0,t0),hi=ms_grid(s1,t1));
  for(i=1,3,a_require(hi[i]>=lo[i],"nonmonotone normalized valuation"));
  if(lo==hi,
    my(gap=lo[2]+lo[3]-lo[1]);
    a_require(gap>=0,"negative diagonal index");
    if(gap>0,if(#ms_fail<8,listput(ms_fail,[s0*ms_a+t0*ms_b,gap])));
    ms_maxgap=max(ms_maxgap,gap);ms_boxes++;return());
  if(s1-s0>=t1-t0,
    my(mid=(s0+s1)\2);ms_box(s0,t0,mid,t1);ms_box(mid+1,t0,s1,t1),
    my(mid=(t0+t1)\2);ms_box(s0,t0,s1,mid);ms_box(s0,mid+1,s1,t1))
};
ms_control(h,k)={
  my(slots=concat([matid(2),matid(2)],
                  vector(6,i,[1,0;(i-1)*2^h,2^(h+k)])),
     smith=select(x->x!=0,matsnf(ms_diag(a_invariant_lattice(slots)))));
  a_require(smith==vector(9,i,1),"direct invariant-kernel control");
  [h,k,smith]
};
ms_main()={
  my(slots=concat([matid(2),matid(2)],vector(6,i,[1,0;i-1,1])),
     m=a_matchings([1..8]),raw=ms_words(slots,m),sym=ms_diag(raw),
     qi=matindexrank(sym)[2],q=vecextract(sym,[1..192],qi),
     paired=select(j->m[j][1]==[1,2],[1..#m]),
     kr=vecextract(raw,[1..256],paired),ki=matindexrank(kr)[2],
     k=vecextract(kr,[1..256],ki),
     full=matconcat([vecextract(raw,[1..256],qi),k]),
     uf=vector(256,i,4-hammingweight((i-1)%4)),
     vf=vector(256,i,hammingweight((i-1)\4)),
     uq=vector(192,i,4-(i-1)%3),vq=vector(192,i,hammingweight((i-1)\3)),
     rays=ms_fan(),records=List());
  ms_B=[full,q,k];ms_u=[uf,uq,uf];ms_v=[vf,vq,vf];
  a_require(apply(matrank,ms_B)==[14,9,5] && ms_diag(k)==0,"incompatible adapted bases");
  a_require(rays[1]==[0,1] && rays[#rays]==[1,0],"fan endpoints");
  ms_cache=Map();ms_fail=List();ms_maxgap=0;
  for(j=1,#rays-1,
    ms_a=rays[j];ms_b=rays[j+1];ms_boxes=0;
    a_require(ms_a[2]*ms_b[1]-ms_a[1]*ms_b[2]==1,"nonunimodular cone");
    my(wa=vector(3,i,ms_a[1]*ms_u[i]+ms_a[2]*ms_v[i]),
       wb=vector(3,i,ms_b[1]*ms_u[i]+ms_b[2]*ms_v[i]),caps=vector(3));
    ms_sa=vector(3,i,ms_min_slope(ms_B[i],wa[i]));
    ms_sb=vector(3,i,ms_min_slope(ms_B[i],wb[i]));
    for(i=1,3,
      my(B=ms_B[i],r=matsize(B)[2],best=ms_basis(B,wa[i]+wb[i]),ix=best[2]);
      a_require(best[1]==ms_sa[i]+ms_sb[i],"no simultaneous slope basis");
      caps[i]=valuation(matdet(vecextract(B,ix,[1..r])),2));
    my(cap=vecmax(caps));
    a_require(ms_sa[2]+ms_sa[3]==ms_sa[1] && ms_sb[2]+ms_sb[3]==ms_sb[1],"nonzero index slope");
    ms_box(0,0,cap,cap);
    listput(records,[ms_a,ms_b,caps,ms_boxes]));
  a_require(ms_maxgap==0,"quadratic diagonal index exceeds one");
  my(controls=apply(z->ms_control(z[1],z[2]),[[0,0],[4,7],[8,19]]));
  print("{\"ranks\":[14,9,5],\"cones\":",Vec(records),",\"evaluations\":",#ms_cache,",\"max_gap\":",ms_maxgap,",\"positive_examples\":",Vec(ms_fail),",\"direct_smith_controls\":",controls,"}")
};
iferr(ms_main(),err,print(err);quit(1));
quit;
