\\ Run from the Othello root; slot 1 is the low bit in a tensor word.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");
nonunits(a)=select(v->v>1,smith_nonzero(a));
word_ranks=getenv("C1311_CUT_RANKS")=="1";
rank_job(label,cols)={
  my(support=vector(matsize(cols)[2],j,select(i->cols[i+1,j]%2,[0..matsize(cols)[1]-1])));
  print("{\"label\":\"",label,"\",\"coordinate_count\":",matsize(cols)[1],",\"generators\":",support,"}");
};
cut_test(slots,p,depth)={
  my(n=#slots,proper=proper_blocks(slots),h=satcols(proper),rank=matsize(h)[2]);
  my(pivot=matindexrank(h)[1],coord=vecextract(h,pivot,[1..rank])^-1);
  my(pc=coord*vecextract(proper,pivot,[1..rank]),change=matid(1));
  require(h*pc==proper && denominator(pc)==1,"Proper-support coordinates");
  for(i=1,n,change=matconcat(matrix(2,2,j,k,slots[i][j,k]*change)));
  my(central=change*h,odd=pc,boundary=pc,tree=pc,normals=List(),edges=Set([]));
  my(depths=vector(n,i,valuation(matdet(slots[i]),p)),all=2^n-1);
  for(k=1,vecmax(depths),for(i=1,n,if(depths[i]>=k,
    my(cl=sum(j=1,n,if(depths[j]>=k && (slots[i][2,1]-slots[j][2,1])%p^k==0,2^(j-1),0)));
    edges=setunion(edges,Set([cl,all-cl])))));
  for(mask=1,2^n-2,
    my(k=hammingweight(mask));
    if(k!=3 && (k!=4 || !bittest(mask,0)),next);
    my(rows=select(w->hammingweight(w)==4 && !bitand(w,mask),[0..2^n-1]));
    my(a=vecextract(central,apply(w->w+1,rows),[1..rank]),ker=matkerint(a));
    require(matsize(ker)[2]==if(k==3,10,13),"Rational cut dimension");
    if(setsearch(edges,mask),tree=mathnf(matconcat([tree,ker])));
    if(k==3,odd=mathnf(matconcat([odd,ker])),boundary=mathnf(matconcat([boundary,ker]));listput(normals,primitive(a)~))
  );
  my(norm=matconcat(Vec(normals)),base=norm[,1],g=0);
  for(i=1,rank,for(j=i+1,rank,for(k=2,matsize(norm)[2],g=gcd(g,base[i]*norm[j,k]-base[j]*norm[i,k]))));
  require(abs(matdet(boundary))==g,"Hyperplane quotient versus primitive dual wedge minors");
  my(im=primitive(image_cycle(slots,veronese(slots,n/2))[2]),v=coord*vecextract(im,pivot));
  require(h*v==im && denominator(v)==1,"Veronese coordinates");
  if(word_ranks && p==2,rank_job(Str("p",p,"-depth",depth,"-proper"),pc);rank_job(Str("p",p,"-depth",depth,"-tree"),tree);rank_job(Str("p",p,"-depth",depth,"-odd"),odd);rank_job(Str("p",p,"-depth",depth,"-boundary"),boundary));
  return([p,depth,nonunits(pc),nonunits(tree),nonunits(odd),nonunits(boundary),nonunits(matconcat([boundary,v])),nonunits(matconcat([tree,v]))]);
};
run_cuts()={
  my(data=List(),r=[0,8,13,21,26,37,38,41],offset=[1,3,3,0,0,3,0,4]);
  for(n=4,16,listput(data,cut_test(vector(8,i,ray_slope(r[i],2^(n+offset[i]))),2,n)));
  my(ternary=vector(8,i,sum(j=0,5,bittest(r[i],j)*3^j)));
  for(n=5,10,listput(data,cut_test(vector(8,i,ray_slope(ternary[i],3^(n+offset[i]))),3,n)));
  if(!word_ranks,print("{\"columns\":[\"prime\",\"depth\",\"proper\",\"proper_plus_tree_cuts\",\"proper_plus_odd_cuts\",\"proper_plus_nonuniform_hyperplanes\",\"hyperplanes_plus_veronese\",\"tree_plus_veronese\"],\"two_generator_family\":",Vec(data),"}"));
};
iferr(run_cuts(),failure,print(failure);quit(1));
