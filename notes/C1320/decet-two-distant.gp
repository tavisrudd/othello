\\ The last two slots have marks zero and y=2^c, with depths c+a,c+b.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");
td_standard()={
  my(ms=a_matchings([1..8]),raw=matrix(256,#ms,i,j,
    prod(k=1,4,my(e=ms[j][k]);bittest(i-1,e[2]-1)-bittest(i-1,e[1]-1))),
     ix=select(j->ms[j][4]==[7,8],[1..#ms]),
     rem=vecextract(raw,[1..256],ix),rankdata=matindexrank(rem),
     roots=apply(i->ix[i],Vec(rankdata[2])),rows=Vec(rankdata[1]),
     K=vecextract(raw,[1..256],roots),
     left=raw-K*vecextract(K,rows,[1..5])^(-1)*vecextract(raw,rows,[1..#ms]),
     rest=Vec(matindexrank(left)[2]));
  a_require(#roots==5 && #rest==9,"adapted pair basis");
  Vec(vecextract(raw,[1..256],concat(roots,rest))~)
};
td_frames(R)={
  my(v=List());for(d=1,R,
    for(i=0,2^d-1,listput(v,[1,0;i,2^d]));
    forstep(i=0,2^d-1,2,listput(v,[i,2^d;1,0])));Vec(v)
};
td_shallow(t)={
  my(rows=td_std);
  for(k=1,4,my(m=td_f[t[k]],step=2^(k+1));
    forstep(j=1,256,2*step,for(i=j,j+step-1,
      my(v=rows[i],w=rows[i+step]);
      rows[i]=m[1,1]*v+m[2,1]*w;rows[i+step]=m[1,2]*v+m[2,2]*w)));
  my(raw=Mat(rows)~,blocks=vector(4,k,vecextract(raw,[64*k-63..64*k],[1..14])));
  a_require(vecextract(blocks[1]+blocks[4],[1..64],[1..5])==0 &&
            vecextract(blocks[1],[1..64],[1..5])==0,"pair bracket diagonal");
  blocks
};
td_poly(w,a,b)={
  my(zero=matrix(64,14),two=matrix(64,14),
     u=w[1],v=w[2],x=w[3],z=w[4]);
  \\ Coefficient arrays for each remote word, stacked in word order.
  my(constant=matconcat([u;zero;zero;zero]),
     linear=matconcat([x;2^a*v;2^b*x;zero]),
     square=matconcat([zero;2^a*z;zero;2^(a+b)*z]));
  for(j=1,5,constant[,j]=linear[,j];linear[,j]=square[,j];square[,j]=0*square[,j]);
  [constant,linear,square]
};
td_diag(B)={matrix(192,matsize(B)[2],i,j,
  my(w=(i-1)\3,k=(i-1)%3);if(k==1,B[4*w+2,j]+B[4*w+3,j],B[4*w+1+3*(k==2),j]))};
td_check(w,a,b,t)={
  my(poly=td_poly(w,a,b),C=mathnf(poly[1]~)~,iv=C^(-1),
     cut=valuation(denominator(iv),2),projection=apply(td_diag,poly));
  a_require(matsize(C)==[14,14] && matrank(Mod(projection[1]*iv,2))==9,"boundary saturation");
  for(c=0,cut,
    my(y=2^c,M=poly[1]+y*poly[2]+y^2*poly[3],D=projection[1]+y*projection[2]+y^2*projection[3],
       A=D*(mathnf(M~)~)^(-1));
    a_require(denominator(A)==1 && matrank(Mod(A,2))==9,Str("finite pair at ",[t,a,b,c])));
  cut
};
td_main()={
  my(R=2,nt=0,checks=0,lim=0,independent=0);
  td_f=td_frames(R);td_std=td_standard();
  forvec(t=vector(4,i,[1,#td_f]),
    my(w=td_shallow(t));
    for(a=0,R,for(b=0,R,my(cut=td_check(w,a,b,t));nt++;checks+=cut+1;lim=max(lim,cut);
      if(nt%599==1,
        my(c=cut+2,slots=concat(concat([matid(2),matid(2)],apply(j->td_f[j],Vec(t))),
                                [[1,0;0,2^(c+a)],[1,0;2^c,2^(c+b)]]));
        a_require(matrank(Mod(td_diag(a_invariant_lattice(slots)),2))==9,"independent tail");
        independent++))),1);
  a_require(nt==binomial(#td_f+3,4)*(R+1)^2,"stratum count");
  print("{\"radius\":",R,",\"strata\":",nt,",\"finite_cases\":",checks,
        ",\"largest_cutoff\":",lim,",\"lie_tail_controls\":",independent,",\"rank\":9}")
};
if(td_library_only!=1,iferr(td_main(),err,print(err);quit(1));quit);
