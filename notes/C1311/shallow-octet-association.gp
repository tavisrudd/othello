\\ Exhaust labelled lattice multisets up to explicit integral changes of basis.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");
shallow_native=getenv("C1311_SHALLOW_RANKS")=="1";
layer_cache=Map();
word_orders=Map();
ball(p,r)={
  my(ls=List([matid(2)]));
  for(d=1,r,my(q=p^d);
    for(a=0,q-1,listput(ls,ray_slope(a,q)));
    forstep(a=0,q-1,p,listput(ls,[a,-q;1,0])));
  return(Vec(ls));
};
actions(ls)={
  my(idx=Map(),n=#ls,group=List([vector(n,i,i)]),seen=Map(),gens=[ [0,-1;1,0],[1,1;0,1],[-1,0;0,1] ]);
  for(i=1,n,mapput(idx,mathnf(ls[i]),i));
  gens=apply(g->vector(n,i,mapget(idx,mathnf(g*ls[i]))),gens);
  mapput(seen,group[1],1);
  my(k=1);
  while(k<=#group,
    for(i=1,#gens,my(next=vector(n,j,gens[i][group[k][j]]));
      if(!mapisdefined(seen,next),listput(group,next);mapput(seen,next,1)));k++);
  return(Vec(group));
};
lower_space(labels,ls)={
  my(data);
  if(!mapisdefined(layer_cache,labels,&data),
    data=satcols(matching_columns(apply(i->ls[i],labels)));mapput(layer_cache,labels,data));
  return(data);
};
tensor_placement(a,b,mask)={
  my(ids=positions(mask,8),rest=positions(255-mask,8),order);
  if(!mapisdefined(word_orders,mask,&order),
    order=vector(256,w,1+restrict_word(w-1,ids)+2^#ids*restrict_word(w-1,rest));mapput(word_orders,mask,order));
  my(ab=matrix(2^(#ids+#rest),matsize(a)[2]*matsize(b)[2],w,j,
    a[1+(w-1)%2^#ids,1+(j-1)%matsize(a)[2]]*b[1+((w-1)>>#ids),1+((j-1)\matsize(a)[2])]));
  return(vecextract(ab,order,[1..matsize(ab)[2]]));
};
extend_cols(current,newcols,p)={
  my(joined=matconcat([current,newcols]),piv=matindexrank(Mod(joined,p))[2]);
  return(vecextract(joined,[1..256],piv));
};
proper_basis(labels,ls,p)={
  my(b=matrix(256,0));
  forstep(k=2,4,2,for(mask=1,254,if(hammingweight(mask)==k && (k==2 || bittest(mask,0)),
    my(ids=positions(mask,8),rest=positions(255-mask,8));
    my(a=lower_space(vecextract(labels,ids),ls),c=lower_space(vecextract(labels,rest),ls));
    b=extend_cols(b,tensor_placement(a,c,mask),p);if(matsize(b)[2]==14,return(b)))));
  return(b);
};
merged_rank(labels,cols,p)={
  my(types=Set(labels),n=#labels,counts=vector(#types,i,#select(x->x==types[i],labels)));
  my(size=prod(i=1,#types,counts[i]+1),out=matrix(size,matsize(cols)[2]));
  for(w=0,2^n-1,
    my(row=0,stride=1,offset=0);
    for(i=1,#types,
      row+=stride*hammingweight(bitand(w>>offset,2^counts[i]-1));
      stride*=counts[i]+1;offset+=counts[i]);
    out[row+1,]+=cols[w+1,]);
  return(matrank(Mod(out,p)));
};
inspect_ball(p,r)={
  my(ls=ball(p,r),group=actions(ls),count=0,old=0,checks=0,profiles=vectorsmall(binomial(#ls+7,8)),choose=matrix(#ls,8,i,j,binomial(i+j-2,j)),hist=vector(15),unfilled=List(),sym8=0,sym6=0,symfails=List(),six_seen=Map());
  layer_cache=Map();
  forvec(v=vector(8,i,[1,#ls]),
    my(labels=Vec(v));count++;
    if(profiles[1+sum(j=1,8,choose[labels[j],j])],next);
    for(g=1,#group,my(t=vecsort(apply(i->group[g][i],labels)));profiles[1+sum(j=1,8,choose[t[j],j])]=1);
    if(#Set(labels)<=4,old++;next);
    checks++;
    my(b=proper_basis(labels,ls,p),initial=matsize(b)[2]);
    hist[initial+1]++;
    if(initial<14,listput(unfilled,[labels,initial]));
    if(#Set(labels)==5 && vecmax(vector(#ls,i,#select(j->j==i,labels)))==2,
      sym8++;if(merged_rank(labels,b,p)!=4,listput(symfails,labels)));
    if(shallow_native && p==2,
      my(sup=vector(matsize(b)[2],j,select(i->b[i+1,j]%2,[0..255])));
      print("{\"expected\":",matsize(b)[2],",\"input\":{\"label\":\"orbit-",checks,"\",\"coordinate_count\":256,\"generators\":",sup,"}}"));
    ,1);
  forvec(six=vector(6,i,[1,#ls]),my(v=Vec(six));
    if(#Set(v)!=5 || mapisdefined(six_seen,v),next);
    for(g=1,#group,mapput(six_seen,vecsort(apply(i->group[g][i],v)),1));
    sym6++;if(merged_rank(v,lower_space(v,ls),p)!=3,listput(symfails,v));
    ,1);
  return([p,r,#ls,#group,count,old,checks,hist,Vec(unfilled),sym6,sym8,Vec(symfails)]);
};
complete_defects(data)={
  my(ls=ball(data[1],data[2]),cases=data[9],out=List());
  my(special=[1,6,6,7,8,9,9,15]);
  my(joined=[1,0,0,0;1,-1,0,0;0,-13,-12,9;0,-8,1,13;0,7,-1,-11;1,1,0,0;0,-5,-12,0;0,9,0,-5]);
  for(k=1,#cases,
    my(labels=cases[k][1],slots=apply(i->ls[i],labels),pr=proper_blocks(slots));
    my(rows=if(labels==special,joined,veronese(slots,4)),im=image_cycle(slots,rows));
    my(c=content(im[2]),before=select(x->x>1,smith_nonzero(pr)));
    require(c!=0 && before==[3],"Exceptional quotient and nonzero cycle");
    require(smith_nonzero(matconcat([pr,primitive(im[2])]))==vector(14,i,1),"Balanced fourfold generation");
    listput(out,[labels,if(labels==special,"joined","Veronese"),before,im[1],c]));
  return(Vec(out));
};
run_shallow()={
  if(shallow_native,inspect_ball(2,2);return());
  my(a=inspect_ball(2,2),b=inspect_ball(3,1),c=inspect_ball(3,2));
  require(a[5]==24310 && b[5]==495 && c[5]==735471,"Multiset counts");
  require(a[4]==48 && b[4]==24 && c[4]==648,"Frame group orders");
  require(#a[9]==0 && #b[9]==0 && #c[9]==8,"Exceptional orbit counts");
  require(#a[12]+#b[12]+#c[12]==0,"Merged six- and eight-slot ranks");
  my(fixes=complete_defects(c));
  print("{\"fields\":[\"prime\",\"radius\",\"vertices\",\"group_order\",\"multisets\",\"at_most_four_type_orbits\",\"checked_orbits\",\"proper_rank_histogram_from_zero\",\"deficient_proper_orbits\",\"six_slot_merged_checks\",\"eight_slot_merged_checks\",\"deficient_merged_orbits\"],\"balls\":[",a,",",b,",",c,"],\"repair_fields\":[\"labels\",\"plane\",\"proper_smith_nonunits\",\"image_covolume\",\"projection_content\"],\"repairs\":",fixes,"}");
};
iferr(run_shallow(),failure,print(failure);quit(1));
