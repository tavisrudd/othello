\\ Three distant exterior slots following a common stem with bounded tails.
td_library_only=1;
read("notes/C1320/decet-two-distant.gp");
tc_standard()={
  my(ms=a_matchings([1..8]),raw=matrix(256,#ms,i,j,
    prod(k=1,4,my(e=ms[j][k]);bittest(i-1,e[2]-1)-bittest(i-1,e[1]-1))),
     ix=select(j->ms[j][4][1]>=6,[1..#ms]),block=vecextract(raw,[1..256],ix),
     piv=matindexrank(block),ker=apply(i->ix[i],Vec(piv[2])),rows=Vec(piv[1]),
     K=vecextract(raw,[1..256],ker),
     rest=raw-K*vecextract(K,rows,[1..10])^(-1)*vecextract(raw,rows,[1..#ms]),
     cols=concat(ker,Vec(matindexrank(rest)[2])));
  a_require(#ker==10 && #cols==14,"triple diagonal kernel");
  Vec(vecextract(raw,[1..256],cols)~)
};
tc_shallow(t)={
  my(rows=tc_std);for(k=1,3,my(m=tc_frames[t[k]],step=2^(k+1));
    forstep(j=1,256,2*step,for(i=j,j+step-1,my(v=rows[i],w=rows[i+step]);
      rows[i]=m[1,1]*v+m[2,1]*w;rows[i+step]=m[1,2]*v+m[2,2]*w)));
  my(raw=Mat(rows)~);
  vector(8,i,vecextract(raw,[32*i-31..32*i],[1..14]))
};
tc_masks(f)={
  my(data=matrix(8,8,t,j,if(bitand(t-1,j-1)==t-1,
    prod(k=1,3,if(bittest(t-1,k-1),2^f[k][1],if(bittest(j-1,k-1),f[k][2],1))))));
  data
};
tc_poly(w,coeff)={
  my(zero=0*w[1],blocks=matrix(8,4,t,k,zero));
  for(t=1,8,for(j=1,8,if(coeff[t,j],my(k=hammingweight(j-1)+1);
    blocks[t,k]+=coeff[t,j]*w[j])));
  my(C=vector(4,k,matconcat(vector(8,t,blocks[t,k])~)));
  a_require(vecextract(C[1],[1..256],[1..10])==0,"common diagonal");
  for(j=1,10,for(k=1,3,C[k][,j]=C[k+1][,j]);C[4][,j]=0*C[4][,j]);C
};
tc_case(w,coeff)={
  my(C=tc_poly(w,coeff),H=mathnf(C[1]~)~,iv=H^-1,cut=valuation(denominator(iv),2),
     D=apply(td_diag,C));
  a_require(matsize(H)==[14,14] && matrank(Mod(D[1]*iv,2))==9,"triple boundary");
  for(c=0,cut,my(y=2^c,B=C[1]+y*(C[2]+y*(C[3]+y*C[4])),
    A=(D[1]+y*(D[2]+y*(D[3]+y*D[4])))*(mathnf(B~)~)^(-1));
    a_require(denominator(A)==1 && matrank(Mod(A,2))==9,"triple finite depth"));
  cut
};
tc_main()={
  tc_frames=td_frames(2);tc_std=tc_standard();
  my(tails=List(),shapes=List(),cs=List(),n=0,checks=0,maxcut=0,controls=0);
  for(d=0,2,for(i=0,2^d-1,listput(tails,[d,i])));
  forvec(t=vector(3,k,[1,#tails]),my(f=apply(j->tails[j],Vec(t)));
    listput(shapes,f);listput(cs,tc_masks(f)),1);
  forvec(t=vector(3,k,[1,#tc_frames]),
    my(w=tc_shallow(t));for(j=1,#cs,my(cut=tc_case(w,cs[j]));n++;
      checks+=cut+1;maxcut=max(maxcut,cut);
      if(n%2003==1,my(y=2^(cut+2),s=apply(f->[1,0;y*f[2],y*2^f[1]],shapes[j]),
          slots=concat(concat([matid(2),matid(2)],apply(i->tc_frames[i],Vec(t))),s));
        a_require(matrank(Mod(td_diag(a_invariant_lattice(slots)),2))==9,"direct triple tail");controls++)),1);
  a_require(n==binomial(#tc_frames+2,3)*binomial(#tails+2,3),"triple coverage");
  print("{\"near_radius\":2,\"forward_radius\":2,\"strata\":",n,",\"finite_cases\":",checks,
        ",\"largest_cutoff\":",maxcut,",\"lie_tail_controls\":",controls,",\"rank\":9}")
};
iferr(tc_main(),err,print(err);quit(1));quit;
