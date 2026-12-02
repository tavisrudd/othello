\\ Verify Hessian coordinates independently by bracket and fourfold determinants.
insist(ok,msg)=if(!ok,error(msg));
all_rows(a)=vector(matsize(a)[1],i,i);
get_rows(a,ids)=vecextract(a,ids,vector(matsize(a)[2],j,j));
get_cols(a,ids)=vecextract(a,all_rows(a),ids);
basis(a)=get_cols(a,matindexrank(a)[2]);
sat(a)={my(c=basis(a));c*=denominator(c);return(c*(mathnf(c~)~)^-1);};
pair_masks=select(w->hammingweight(w)==2,[0..255]);
words=concat([0],concat(vector(8,i,2^(i-1)),pair_masks));
edge_index(i,j)=setsearch(pair_masks,2^(i-1)+2^(j-1));
vertices(w)=select(i->bittest(w,i-1),[1..8]);
weight(w,d)=prod(i=1,8,if(bittest(w,i-1),d[i],1));
native=getenv("C1311_TRIANGLE_RANKS")=="1";
print_binary(label,a)={
  my(r=matrank(Mod(a,2)),n=matsize(a)[1]);
  my(v=vector(matsize(a)[2],i,select(j->a[j+1,i]%2,[0..n-1])));
  print("{\"expected\":",r,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",matsize(a)[1],",\"generators\":",v,"}}");
};
\\ Columns are multiplicity rows tensored with either the mark or its transverse vector.
word_det(t,ids,rows,mask)={
  my(n=#ids);
  return(matdet(matrix(n,n,i,j,rows[i,(j+1)\2]*if(bittest(mask,ids[i]-1),(j-1)%2,t[ids[i]]^((j-1)%2)))));
};
veronese_rows(t,ids)=matrix(#ids,#ids/2,i,j,t[ids[i]]^(j-1));
\\ Gale rows are dual to evaluation of degree-two polynomials at the marks.
gale_hessians(t,d)={
  my(b=matrix(8,5,i,j,d[i]*t[i]^(j-1)/prod(k=1,8,if(k==i,1,t[i]-t[k]))));
  my(upper=List());for(i=1,5,for(j=i,5,listput(upper,[i,j])));
  my(nodes=concat(vector(8,i,[i,i]),vector(28,j,vertices(pair_masks[j]))));
  my(u=matrix(36,15,k,l,my(a=nodes[k][1],c=nodes[k][2],i=upper[l][1],j=upper[l][2]);b[a,i]*b[c,j]+if(i==j,0,b[a,j]*b[c,i])));
  return(sat(get_rows(u,[9..36])*matker(get_rows(u,[1..8]))));
};
pairings(ids)={
  if(!#ids,return([[]]));
  my(out=List());
  for(j=2,#ids,my(rest=select(i->i!=ids[1]&&i!=ids[j],ids),parts=pairings(rest));
    for(k=1,#parts,listput(out,concat([[ids[1],ids[j]]],parts[k]))));
  return(Vec(out));
};
bracket(t,i,j,w)={
  my(a=bittest(w,i-1),b=bittest(w,j-1));
  return(if(a,if(b,0,-1),if(b,1,t[j]-t[i])));
};
matching_check(t,d,h)={
  my(matches=pairings([1..8]),a=matrix(37,#matches,i,j,weight(words[i],d)*prod(k=1,4,bracket(t,matches[j][k][1],matches[j][k][2],words[i]))));
  my(q=get_rows(a,[10..37])*matker(get_rows(a,[1..9])));
  insist(matrank(q)==7 && matrank(matconcat([q,h]))==7,"Matching/Gale mismatch");
};
tangent(t,d,i,j,k)={
  my(v=veronese_rows(t,[1..8]),a=matrix(37,8));
  for(l=1,8,my(u=v,f=if(l<=4,i,j),g=if(l<=4,j,i));u[f,]=v[k,];u[g,]=vector(4,s,s==1+(l-1)%4);
    for(w=1,37,a[w,l]=weight(words[w],d)*word_det(t,[1..8],u,words[w])));
  insist(matrank(get_rows(a,[1..9]))==2,"First tangent jets");
  return(sat(get_rows(a,[10..37])*matker(get_rows(a,[1..9]))));
};
block_jet(t,ids,w)={
  if(hammingweight(w)!=#ids/2-1,return(0));
  return(word_det(t,ids,veronese_rows(t,ids),w));
};
proper(t,d,include_quartets)={
  my(cols=List());
  for(mask=1,254,if(hammingweight(mask)==2 || (include_quartets && hammingweight(mask)==4 && bittest(mask,0)),
    my(a=vertices(mask),b=vertices(255-mask));
    my(y=vector(28,w,my(u=pair_masks[w]);weight(u,d)*block_jet(t,a,bitand(u,mask))*block_jet(t,b,bitand(u,255-mask)))~);
    listput(cols,y/content(y))));
  return(matconcat(Vec(cols)));
};
\\ Inspect the ten edge evaluations in a basis of the actual Gale lattice.
edge_audit(t,d,p,h,short,long)={
  my(w=vector(8,i,d[i]/prod(k=1,8,if(k==i,1,t[i]-t[k]))),b=matrix(8,5,i,j,w[i]*t[i]^(j-1)));
  my(subsets=select(mask->hammingweight(mask)==5,[0..255]));
  my(scores=vector(#subsets,j,valuation(matdet(get_rows(b,vertices(subsets[j]))),p)),pivot);
  vecmin(scores,&pivot);my(ids=vertices(subsets[pivot]));
  my(e=vector(5,i,w[ids[i]]*prod(k=1,5,if(k==i,1,t[ids[i]]-t[ids[k]]))));
  my(edges=List(),pairs=List());
  for(i=1,5,for(j=i+1,5,listput(edges,edge_index(ids[i],ids[j]));listput(pairs,[i,j])));
  edges=Vec(edges);pairs=Vec(pairs);
  my(here=get_rows(h,edges),eta=vector(10,k,1/(e[pairs[k][1]]*e[pairs[k][2]])));
  insist(matrank(Mod(here,p))==7,"Gale basis loses integral rank");
  my(grade=eta*here,pair_grade=eta*get_rows(short,edges),prop_grade=eta*get_rows(long,edges));
  insist(pair_grade==vector(28),"Pair-sextet diagonal detector");
  my(exponent=valuation(content(prop_grade),p)-valuation(content(grade),p));
  my(smith=matsnf(long),positive=select(x->x,Vec(smith)),vals=vecsort(vector(#positive,k,valuation(positive[k],p))));
  insist(vals==concat(vector(6),[exponent]),"Smith and diagonal detector disagree");
  for(i=1,5,for(j=i+1,5,my(col=get_rows(short,edges)[,edge_index(ids[i],ids[j])],tri=select(k->k!=i&&k!=j,[1..5]));
    my(cycle=vector(10,k,my(a=pairs[k][1],b=pairs[k][2]);
      if(a==i||a==j||b==i||b==j,0,if(a==tri[1]&&b==tri[3],-1,1)*e[a]*e[b]*(t[ids[a]]-t[ids[b]])))~);
    insist(matrank(matconcat([cycle,col]))==1 && valuation(content(col),p)==0,"Weighted triangle identity or primitivity")));
  my(cross=List());
  for(mask=1,254,if(hammingweight(mask)==4 && bittest(mask,0),
    my(a=vertices(mask),b=vertices(255-mask));
    my(l=vecmin(vector(4,i,valuation(w[a[i]]*prod(j=1,4,t[a[i]]-t[b[j]]),p))));
    my(r=vecmin(vector(4,i,valuation(w[b[i]]*prod(j=1,4,t[b[i]]-t[a[j]]),p))));
    listput(cross,-l-r)));
  insist(exponent==vecmin(Vec(cross))-valuation(content(grade),p),"Scalar quartet valuation formula");
  return(exponent);
};
check_case(t,offset,p,label)={
  my(d=vector(8,i,p^offset[i]),h=gale_hessians(t,d),short=proper(t,d,0),long=proper(t,d,1));
  insist(matsize(h)==[28,7],"Hessian rank");matching_check(t,d,h);
  insist(matrank(matconcat([h,long]))==7,"Proper symbol outside Hessians");
  my(total=short,counter=0);
  for(i=1,8,for(j=i+1,8,for(k=j+1,8,
    my(a=tangent(t,d,i,j,k),edges=[edge_index(i,j),edge_index(i,k),edge_index(j,k)]);
    my(ker=h*matker(get_rows(h,edges)));
    insist(matsize(a)==[28,4] && matrank(matconcat([a,ker]))==4 && matrank(ker)==4,"Triangle kernel mismatch");
    total=matconcat([total,a]);counter++)));
  my(ranks=apply(a->matrank(Mod(a,p)),[short,long,total]));
  insist(ranks[1]==6 && ranks[3]==7 && counter==56,"Integral symbol span");
  if(native&&p==2,print_binary(Str(label,"-pair-sextet"),short);print_binary(Str(label,"-proper"),long);print_binary(Str(label,"-with-tangents"),total));
  return([p,ranks,counter,edge_audit(t,d,p,h,short,long)]);
};
run()={
  my(t=[0,8,13,21,26,37,38,41],d=[1,3,3,0,0,3,0,4]);
  my(ternary=vector(8,i,sum(j=0,5,bittest(t[i],j)*9^j)));
  my(out=[check_case(t,d,2,"two-generator"),check_case([0..7],vector(8),2,"consecutive"),check_case([0,3,9,27,1,4,7,2],[1,0,3,2,3,0,2,4],3,"ternary"),check_case([0,1,2,3,4,5,10,25],[0,3,2,0,1,5,1,3],5,"quinary"),check_case(ternary,2*d,3,"stretched-nine")]);
  insist(out[1][4]==1 && out[5][4]==2,"Known bounded factors at two and three");
  if(!native,print("{\"columns\":[\"prime\",\"ranks for pair-sextets, all proper products, pair-sextets plus tangents\",\"triangles checked\",\"bounded exponent\"],\"cases\":",out,"}"));
};
iferr(run(),failure,print(failure);quit(1));
