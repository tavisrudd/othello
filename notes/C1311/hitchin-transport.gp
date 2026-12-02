\\ Run under PARI/GP 2.17.3 from the Othello root.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

conference_coefficient(indices)={
  my(i=indices[1],j=indices[2],k=indices[3]);
  if(i==1,return(kronecker(j-k,5)));
  kronecker((i-j)*(j-k)*(k-i),5);
};
hodge_trial(depths, shifts)={
  my(base=[-1,0,1,2,3,4], curves=vector(6,i,ray_slope(base[i],5^depths[i])));
  for(i=1,6,curves[i][,1]+=5*shifts[i]*if(i==1,[-1,0]~,[0,1]~));
  my(central=vector(64,i,my(e=positions(63-(i-1),6));if(#e==3,conference_coefficient(e),0))~);
  my(inverse=vector(6,i,curves[i]^-1));
  my(column=vector(64,i,sum(j=1,64,central[j]*prod(k=1,6,inverse[k][1+bittest(i-1,k-1),1+bittest(j-1,k-1)])))~);
  my(scale=valuation(denominator(column),5));
  require(scale==vecsum(depths)-1,"central tensor multiplier");
  my(proper=proper_blocks(curves), before=smith_nonzero(proper));
  my(after=smith_nonzero(matconcat([proper,5^scale*column])));
  my(veronese_image=image_cycle(curves,veronese(curves,3))[2]);
  require(before==[1,1,1,1,5^vecmin(depths)] && after==before,"conference product membership");
  require(smith_nonzero(matconcat([proper,veronese_image]))==[1,1,1,1,1],"Veronese generation");
  print1("{\"depths\":",depths,",\"lifts\":",shifts,",\"conference_exponent\":",scale,",\"index_before_and_after_conference\":",before[5],",\"index_with_veronese\":1");
  if(vecsort(depths)[2]==1,
    my(matching=vector(64,i,prod(k=1,3,[0,1;-1,0][1+bittest(i-1,2*k-2),1+bittest(i-1,2*k-1)]))~);
    my(fixed=central-5*matching);
    my(local=vector(64,i,sum(j=1,64,fixed[j]*prod(k=1,6,inverse[k][1+bittest(i-1,k-1),1+bittest(j-1,k-1)])))~);
    local*=5^(vecsum(depths)-2);
    require(denominator(local)==1 && smith_nonzero(matconcat([proper,local]))==[1,1,1,1,1],"one-matching correction");
    print1(",\"index_with_repaired_conference\":1"));
  print1("}");
};
richelot_trial()={
  my(loops=0,splits=0,stable=0);
  for(i=0,4,
    my(rest=select(j->j!=i,[0..4]), half=Set([(i+2)%5,(i+3)%5]));
    for(k=2,4,
      my(pair=[rest[1],rest[k]],other=setminus(rest,pair));
      my(coef=[0,1,-i;1,-vecsum(pair),prod(j=1,2,pair[j]);1,-vecsum(other),prod(j=1,2,other[j])]);
      my(nonsingular=matdet(Mod(coef,5))!=0, preserved=(half==pair || half==other));
      require(nonsingular==preserved,"Richelot determinant and half-Frobenius disagree");
      stable+=preserved;
      if(nonsingular,loops++,splits++)));
  require(loops==5 && splits==10,"matching census");
  print1("{\"stable\":",stable,",\"nonsingular\":",loops,",\"split\":",splits,"}");
};
sheet_trial()={
  my(t=Mod('s,'s^2-'s-1),A=[0,0,1,-1,t,-t;t,t,0,0,-1,-1;1,-1,t,t,0,0]);
  my(H=A);
  H[3,]=(t^2*A[1,]+A[2,]+t*A[3,])/2;
  my(pairs=[[1,1],[2,2],[3,3],[1,2],[2,3],[1,3]]);
  my(square=matrix(6,6,i,j,H[pairs[i][1],j]*H[pairs[i][2],j]));
  my(det=matdet(square));
  require(abs(norm(det))==5,"primitive Schur index");
  my(ratios=[[1,2,3],[1,4,5],[1,2,4],[1,3,5]]);
  my(minors=apply(v->matdet(vecextract(A,[1,2,3],v)),ratios));
  require(minors[1]*minors[2]/(minors[3]*minors[4])==-t,"marked Plucker ratio");
  print1("{\"absolute_norm_schur_determinant\":",abs(norm(det)),",\"plucker_ratio\":\"-t\"}");
};
audit()={
  my(depth=[[1,1,1,1,1,1],[2,2,2,2,2,2],[2,2,8,10,10,12],[1,1,8,10,10,12]], shifts=[[0,0,0,0,0,0],[1,-1,3,2,0,1],[0,0,0,0,0,0],[1,-1,3,2,0,1]]);
  print1("{\"hodge\":[");
  for(i=1,#depth,if(i>1,print1(","));hodge_trial(depth[i],shifts[i]));
  print1("],\"richelot\":");
  richelot_trial();
  print1(",\"sheets\":");
  sheet_trial();
  print("}");
};
iferr(audit(),failure,print(failure);quit(1));
