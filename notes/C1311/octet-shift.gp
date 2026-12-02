\\ Fixed-ray Hodge lattices under a common binary depth shift.
octet_depth_library_only=1;
read("notes/C1311/octet-depth.gp");
shift_native=getenv("C1311_SHIFT_RANKS")=="1";
rows_of(a,indices)=vecextract(a,indices,[1..matsize(a)[2]]);
cols_of(a,indices)=vecextract(a,[1..matsize(a)[1]],indices);
rational_hnf(a)=mathnf(denominator(a)*a)/denominator(a);
vmin(a)=valuation(content(a),2);

\\ Compute an integral basis for each leading Taylor layer, then lift it rationally.
layer_basis(slots)={
  my(n=#slots,ambient=2^n,match=matching_columns(slots),sel=matindexrank(match)[2],rank=#sel);
  my(test=matrix(ambient,rank,w,j,(-1)^hammingweight(w-1)*match[ambient+1-w,sel[j]]));
  my(piv=List(),layers=List(),echelon=matrix(0,rank));
  for(h=0,n/2-1,for(w=1,ambient,if(hammingweight(w-1)==h,
    my(extended=matconcat([echelon~,test[w,]~])~);
    if(matrank(extended)>#piv,echelon=extended;listput(piv,w);listput(layers,h));
  )));
  require(#piv==rank,"Incomplete rational jet filtration");
  my(lifted=test*echelon^-1,change=matid(rank),cut=0);
  for(h=0,n/2-1,my(ids=select(j->layers[j]==h,[1..rank]),words=select(w->hammingweight(w-1)==h,[1..ambient]));
    my(head=vecextract(lifted,words,ids),b=(rational_hnf(head~)~)^-1);
    for(i=1,#ids,for(j=1,#ids,change[ids[i],ids[j]]=b[i,j]));
  );
  lifted=lifted*change;
  for(j=1,rank,for(w=1,ambient,if(lifted[w,j],my(gap=hammingweight(w-1)-layers[j]);
    require(gap>=0,"Nonzero word below leading layer");
    if(gap>0,cut=max(cut,ceil((1-valuation(lifted[w,j],2))/gap)));
  )));
  return([lifted,Vec(layers),Vec(piv),cut]);
};

two_block_products(data)={
  my(columns=List(),orders=List());
  for(mask=1,254,if(bittest(mask,0) && !(hammingweight(mask)%2),
    my(ids=positions(mask,8),rest=positions(255-mask,8),a=data[mask],b=data[255-mask]);
    for(i=1,#a[2],for(j=1,#b[2],
      listput(columns,box(a[1][,i],b[1][,j],ids,rest));
      listput(orders,a[2][i]+b[2][j]);
    ));
  ));
  return([matconcat(Vec(columns)),Vec(orders)]);
};
smith_at_two(a)={
  my(d=denominator(a),diagonal=smith_nonzero(d*a));
  return(vecsort(vector(#diagonal,i,valuation(diagonal[i],2)-valuation(d,2))));
};

limit_product(data,products)={
  my(h=data[255],g=h[2],ord=products[2],coords=rows_of(h[1],h[3])^-1*rows_of(products[1],h[3]));
  require(h[1]*coords==products[1],"Product coordinates outside the Hodge space");
  require(g[14]==3 && g[13]==2,"Single top layer");
  my(gap=matrix(14,#ord,i,j,g[i]-(i==14)-ord[j]));
  my(lim=matrix(14,#ord,i,j,if(gap[i,j]==0,coords[i,j],0)));
  my(c=rational_hnf(lim),lower=rational_hnf(rows_of(lim,[1..13])),low_smith=smith_at_two(lower));
  require(matsize(c)==[14,14],"Deflated product limit has deficient rank");
  my(bound=vmin(c^-1),cut=vecmax(vector(255,i,if(hammingweight(i)%2,0,data[i][4]))));
  for(i=1,14,for(j=1,#ord,if(coords[i,j],my(q=gap[i,j]);
    require(q>=0,"Improper leading order");
    if(q>0,cut=max(cut,ceil((1-bound-valuation(coords[i,j],2))/q)));
  )));
  my(e=valuation(matdet(c)/matdet(lower),2));
  cut=max(cut,low_smith[13]-vmin(c));cut=max(cut,low_smith[13]-e);
  require(vecmin(low_smith)>=0,"Nonintegral lower projection");
  return([cut,low_smith,e,lim]);
};

word_column(slots,rows)={
  my(n=#slots);
  return(vector(2^n,w,matdet(matrix(n,n,i,j,rows[i,(j+1)\2]*slots[i][1+(j-1)%2,1+bittest(w-1,i-1)])))~);
};
symbol_at(slots,rows,grade)={
  my(y=word_column(slots,rows),indices=select(w->hammingweight(w-1)==grade,[1..256]));
  require(sum(w=1,256,if(hammingweight(w-1)<grade,abs(y[w]),0))==0,"Unexpected lower word");
  my(offset=vmin(vecextract(y,indices)),cut=0);
  require(offset!=+oo,"Zero leading symbol");
  y/=2^offset;
  for(w=1,256,if(y[w] && hammingweight(w-1)>grade,
    cut=max(cut,ceil((1-valuation(y[w],2))/(hammingweight(w-1)-grade)))));
  return([vector(256,w,if(hammingweight(w-1)==grade,y[w],0))~,cut]);
};
shallow_check(fr,ds,rows,depth)={
  my(sl=vector(8,i,fr[i]*matdiagonal([1,2^(ds[i]+depth)])),p=proper_blocks(sl),z=matrix(256,2));
  for(k=1,2,my(im=image_cycle(sl,rows[k])[2],direct=word_column(sl,rows[k]));
    my(dual=vector(256,w,(-1)^hammingweight(w-1)*direct[257-w])~);
    z[,k]=primitive(im);require(z[,k]==primitive(dual) || z[,k]==-primitive(dual),"Image normalization and word evaluation disagree"));
  my(before=smith_nonzero(p),one=smith_nonzero(matconcat([p,z[,1]])),both=smith_nonzero(matconcat([p,z])));
  require(both==vector(14,i,1),"Incomplete algebraic lattice at a shallow depth");
  return([depth,select(i->i>1,before),select(i->i>1,one)]);
};

shift_example()={
  my(ray=[0,8,13,21,26,37,38,41],offset=[1,3,3,0,0,3,0,4],fr=vector(8,i,[1,0;ray[i],1]));
  my(sl=vector(8,i,fr[i]*matdiagonal([1,2^offset[i]])));
  my(data=vector(255,mask,if(!(hammingweight(mask)%2),layer_basis(vector(hammingweight(mask),i,sl[positions(mask,8)[i]])))));
  my(pr=two_block_products(data),limit=limit_product(data,pr),h=data[255],rw=veronese(fr,4),second=rw);
  second[1,]=[0,3,1,1];second[3,]=[-1,11,151,1971];
  my(symbols=[symbol_at(sl,rw,3),symbol_at(sl,second,2)],cut=max(limit[1],max(symbols[1][2],symbols[2][2])));
  my(low=rows_of(limit[4],[1..13]),symbol_coords=vector(2));
  for(k=1,2,my(grade=4-k,ids=select(i->h[2][i]==grade,[1..14]),w=select(i->hammingweight(i-1)==grade,[1..256]));
    symbol_coords[k]=matinverseimage(vecextract(h[1],w,ids),vecextract(symbols[k][1],w));
    require(denominator(symbol_coords[k])%2,"Symbol has a binary denominator"));
  require(valuation(content(symbol_coords[1]),2)==0,"Top fourfold is imprimitive");
  my(extra=vector(13,i,if(h[2][i]==2,symbol_coords[2][i-6],0))~);
  require(smith_at_two(matconcat([low,extra]))==vector(13,i,0),"Second fourfold fails to fill the lower lattice");
  if(shift_native,rank_job("lower-products",low,12);rank_job("lower-with-second-fourfold",matconcat([low,extra]),13));
  my(smalls=vector(cut+1,i,shallow_check(fr,offset,[rw,second],i-1)));
  return([cut,limit[2],limit[3],smalls]);
};
\\ Record the fixed contraction independently of the global proper-product group.
marked_kernel()={
  my(fr=vector(8,i,[1,0;i-1,1]),ds=[7,5,7,7,5,7,3,4],sl=vector(8,i,fr[i]*matdiagonal([1,2^ds[i]])));
  my(x=vector(6,i,[1,i+1]),m=rational_hnf(free_map(sl,x)~)~,flip=cols_of(m,vector(16,i,1+4*((i-1)%4)+(i-1)\4)),t=matrix(10,0));
  for(i=1,6,my(v=curve_row(x[i]));t=mathnf(matconcat([t,fast_saturation(matconcat([free_slice(m,v),free_slice(flip,v)]))])));
  my(one=primitive(free_slice(m,curve_row([1,0]))*curve_row([1,1])~));
  my(two=primitive(free_slice(m,[1,0,10,2])*[1,-63,-61,-35]~));
  my(indices=[t,matconcat([t,one]),matconcat([t,two]),matconcat([t,one,two])]);
  my(groups=vector(4,i,select(d->d>1,smith_nonzero(indices[i]))));
  my(global=shallow_check(fr,ds,[veronese(fr,4),veronese(fr,4)],0));
  require(groups==[[2,4],[2],[4],[]] && global==[0,[2],[]],"Marked versus global quotient");
  if(shift_native,for(i=1,4,rank_job(Str("marked-kernel-",i),indices[i],[8,9,9,10][i])));
  return([groups,global[2]]);
};

\\ With parameter X, retain exactly the word layers used by a two-block product.
parameter_block(ray,delta,b,X)={
  my(ids=positions(b,8),n=#ids,r=n/2,out=vector(2^n));
  for(w=0,2^n-1,if(hammingweight(w)>=r-1 && hammingweight(w)<=r,
    my(weight=sum(k=1,n,bittest(w,k-1)*delta[ids[k]]));
    out[w+1]=X^weight*matdet(matrix(n,n,i,j,
      ray[ids[i]]^((j-1)\2)*if(bittest(w,i-1),(j-1)%2,ray[ids[i]]^((j-1)%2))));
  ));
  my(v=vecmin(vector(2^n,w,if(hammingweight(w-1)==r-1,valuation(out[w],X),+oo))));
  my(head=vector(2^n,w,if(hammingweight(w-1)==r-1,polcoef(out[w],v,X),0)));
  require(content(head)==1,"Leading parameter content over the integers");
  return(out/X^v);
};
\\ The tangent at the fifth marked row has two independent row variations.
tangent_jets(ray,delta,X)={
  my(fr=vector(8,i,[1,0;ray[i],1]),cubic=veronese(fr,4));
  my(words=concat([0],concat(vector(8,i,2^(i-1)),select(w->hammingweight(w)==2,[0..255]))),a=matrix(#words,8));
  for(j=1,8,my(rows=cubic,fixed=if(j<=4,1,3),moving=if(fixed==1,3,1));
    rows[fixed,]=cubic[5,];rows[moving,]=vector(4,k,k==(j-1)%4+1);
    for(w=1,#words,my(mask=words[w],weight=sum(i=1,8,bittest(mask,i-1)*delta[i]));
      a[w,j]=X^weight*matdet(matrix(8,8,i,k,rows[i,(k+1)\2]*
        if(bittest(mask,i-1),(k-1)%2,ray[i]^((k-1)%2)))));
  );return(a);
};

regular_basis(h,X)={
  my(y=cols_of(h,matindexrank(h)[2]),n=matsize(y)[2]);
  for(j=1,n,my(v=vector(28,i,valuation(y[i,j],X)),row,ord=vecmin(v,&row));
    require(ord<+oo,"Dependent tangent jet columns");
    y[,j]/=y[row,j];
    for(k=j+1,n,y[,k]-=y[row,k]*y[,j]);
  );
  my(at_zero=subst(y,X,0));return(y*(rational_hnf(at_zero~)~)^-1);
};
\\ For a rational function over Q, get integral numerator and denominator.
integral_fraction(f)={
  my(a=numerator(f),b=denominator(f),k=lcm(denominator(content(a)),denominator(content(b))));
  return([k*a,k*b]);
};
parameter_tangent(ray,delta,X,detect)={
  my(a=tangent_jets(ray,delta,X),head=rows_of(a,[1..9]),two=rows_of(a,[10..37]),h=two*matker(head));
  my(y=regular_basis(h,X),c=subst(y,X,0),hits=select(j->abs(c[detect,j])==1,[1..matsize(c)[2]]));
  require(#hits>0,"No tangent detects the missing quadratic word");
  my(col=y[,hits[1]],coords=matinverseimage(a,concat(vector(9),Vec(col))~),denom_constant=1);
  require(a*coords==concat(vector(9),Vec(col))~,"Rational tangent identity");
  for(i=1,28,my(diff=(col[i]-subst(col[i],X,0))/X);
    if(diff,my(d=integral_fraction(diff)[2]);denom_constant=lcm(denom_constant,abs(subst(d,X,0)))));
  for(i=1,8,my(d=integral_fraction(coords[i])[2]);d/=X^valuation(d,X);
    denom_constant=lcm(denom_constant,abs(subst(d,X,0))));
  require(denom_constant==1 && denominator(c)==1,"Nonunit constant in the rational tangent certificate");
  return([matsize(y)[2],Vec(c[detect,]),denom_constant]);
};

stretch_example()={
  my(X='x,base=[0,8,13,21,26,37,38,41],delta=[1,3,3,0,0,3,0,4]);
  my(ray=vector(8,i,sum(j=0,5,bittest(base[i],j)*X^j)),parts=select(b->#b==2,even_partitions(255)));
  my(blocks=vector(255,b,if(!(hammingweight(b)%2),parameter_block(ray,delta,b,X))));
  my(words=concat(select(w->hammingweight(w)==2,[0..255]),[25]),m=matrix(29,63,k,j,
    prod(i=1,2,my(b=parts[j][i]);blocks[b][1+restrict_word(words[k],positions(b,8))])));
  require(abs(subst(blocks[255][26],X,0))==1,"Triple anchor misses primitive top");
  my(v=vecmin(vector(63,j,valuation(m[29,j],X))));m[29,]/=X^v;
  require(denominator(m)==1,"Deflated jet matrix has polynomial denominators");
  my(result=vector(2),derivatives=vector(2));
  for(k=1,2,my(a=rows_of(m,[1..27+k]),zero=subst(a,X,0),two=subst(a,X,2));
    result[k]=[matrank(zero),matrank(Mod(zero,2)),smith_at_two(two)];
    my(d=subst(deriv(a,X),X,0),res=matkerint(zero~)~*d*matkerint(zero));
    derivatives[k]=[smith_nonzero(zero),matrank(res),content(res)];
    require(derivatives[k]==[vector(5+k,i,1),1,1],"Integral first derivative has a nonunit obstruction");
    if(shift_native,rank_job(Str("stretched-limit-",k),zero,5+k));
  );
  require(v==-4 && result==[[6,6,[0,0,0,0,0,0,1]],[7,7,[0,0,0,0,0,0,0,1]]],"Stretched determinant orders");
  my(mark=select(i->words[i]==12,[1..28])[1],at_two=subst(m,X,2));
  require(content(subst(m[mark,],X,0))==0 && valuation(content(at_two[mark,]),2)>0,"Proper quadratic detector");
  my(fr=vector(8,i,[1,0;base[i],1]),sl=vector(8,i,fr[i]*matdiagonal([1,2^delta[i]])),mixed=veronese(fr,4));
  mixed[1,]=[0,3,1,1];mixed[3,]=[-1,11,151,1971];
  require(valuation(symbol_at(sl,mixed,2)[1][13],2)==0,"Mixed quadratic detector");
  my(tangent=parameter_tangent(ray,delta,X,mark),r4=subst(ray,X,4),fr4=vector(8,i,[1,0;r4[i],1]));
  my(sl4=vector(8,i,fr4[i]*matdiagonal([1,2^(18+2*delta[i])])),pr=proper_blocks(sl4),top=primitive(image_cycle(sl4,veronese(fr4,4))[2]));
  my(control=[select(d->d>1,smith_nonzero(pr)),select(d->d>1,smith_nonzero(matconcat([pr,top])))]);
  require(control==[[4,1024],[4]],"Direct test of the stretched product");
  my(r6=subst(ray,X,6),fr6=vector(8,i,[1,0;r6[i],1]),sl6=vector(8,i,fr6[i]*matdiagonal([1,6^(12+delta[i])])),pr6=proper_blocks(sl6));
  my(v6=primitive(image_cycle(sl6,veronese(fr6,4))[2]),composite=[select(d->d>1,smith_nonzero(pr6)),select(d->d>1,smith_nonzero(matconcat([pr6,v6])))]);
  require(composite==[[6,6^8],[6]],"Simultaneous two- and three-primary check");
  return([v,result,25,12,tangent,control,derivatives,composite]);
};
run_shift()={
  my(a=shift_example(),b=marked_kernel(),c=stretch_example());
  require(a[1]==12 && a[2]==concat(vector(12,i,0),[1]) && a[3]==-4,"Stable elementary divisors");
  for(i=1,#a[4],my(n=i-1,want=if(n<=1,[],if(n<=4,[2],[2,2^(n-4)])));
    require(a[4][i]==[n,want,if(n<2,[],[2])],"Exact shallow quotient"));
  if(!shift_native,print("{\"stable_threshold_lower_exponents_top_intercept_shallow_quotients\":",a,",\"marked_tangent_quotients_and_global_proper\":",b,",\"stretched_row_exponent_limits_anchor_detector_tangent_binary_check_derivatives_composite_check\":",c,"}"));
};
iferr(run_shift(),failure,print(failure);quit(1));
