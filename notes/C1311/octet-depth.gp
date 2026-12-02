\\ Replay from the Othello root with PARI/GP 2.17.3.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");
emit_native=getenv("C1311_OCTET_RANKS")=="1";
catalan(r)=binomial(2*r,r)/(r+1);

even_partitions(mask)={
  if(!mask,return([[]]));
  my(first=valuation(mask,2),out=List());
  for(block=1,mask,
    if(bitand(mask,block)==block && bittest(block,first) && !(hammingweight(block)%2),
      my(rest=even_partitions(mask-block));
      for(j=1,#rest,listput(out,concat([block],rest[j])));
    );
  );return(Vec(out));
};

block_data(frames,mask)={
  my(ids=positions(mask,#frames),n=#ids,sl=vector(n,i,frames[ids[i]]),rows=veronese(sl,n/2));
  my(values=vector(2^n,w,matdet(matrix(n,n,i,j,rows[i,(j+1)\2]*sl[i][1+(j-1)%2,1+bittest(w-1,i-1)]))));
  require(content(values)!=0,"Zero determinant tensor");
  my(layer=vecmin(vector(#values,w,if(values[w],hammingweight(w-1),n+1))));
  my(offset=vecmin(vector(#values,w,if(values[w] && hammingweight(w-1)==layer,valuation(values[w],2),+oo))));
  my(cut=0);
  for(w=1,#values,if(values[w] && hammingweight(w-1)>layer,
    cut=max(cut,1+floor((offset-valuation(values[w],2))/(hammingweight(w-1)-layer)));
  ));
  my(limit=vector(#values,w,if(values[w] && hammingweight(w-1)==layer && valuation(values[w],2)==offset,1,0)));
  require(layer==n/2-1,"Unexpected determinant order");
  return([values,limit,layer,offset,cut]);
};

partition_columns(mask,parts,data,stable)={
  my(ids=positions(mask,8),n=#ids,col=matrix(2^n,#parts),embedded=vector(2^n,w,sum(j=1,n,bittest(w-1,j-1)*2^(ids[j]-1))));
  for(j=1,#parts,
    my(z=vector(2^n,w,1));
    for(k=1,#parts[j],my(b=parts[j][k],support=positions(b,8),v=data[b][1+stable]);
      for(w=1,#z,z[w]*=v[1+restrict_word(embedded[w],support)]));
    col[,j]=z~;
  );return(col);
};

rank_job(label,m,expected)={
  my(n=matsize(m)[1],vectors=vector(matsize(m)[2],i,select(j->m[1+j,i]%2,[0..n-1])));
  print("{\"expected\":",expected,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",n,",\"generators\":",vectors,"}}");
};

analyze(label,frames)={
  my(data=vector(255,b,if(!(hammingweight(b)%2),block_data(frames,b))));
  my(cut=vecmax(vector(255,b,if(data[b],data[b][5],0))),subs=vector(4),full,allstable,witness);
  for(b=1,255,if(data[b],
    my(parts=even_partitions(b),m=partition_columns(b,parts,data,1),pivots=matindexrank(Mod(m,2))[2]);
    require(#pivots==catalan(hammingweight(b)/2),"Stable block rank");
    if(emit_native && b!=255,rank_job(Str(label,"-support-",b),vecextract(m,[1..matsize(m)[1]],pivots),#pivots));
    subs[hammingweight(b)/2]++;
    if(b==255,full=parts;allstable=m;witness=pivots);
  ));
  my(n=#full,proper=[1..n-1],raw=partition_columns(255,full,data,0));
  require(full[n]==[255] && witness[14]==n,"Distinguished fourfold");
  my(base=vecextract(raw,[1..256],witness),ix=matindexrank(base)[1]);
  my(coef=vecextract(base,ix,[1..14])^-1*vecextract(raw,ix,[1..n]));
  require(base*coef==raw,"Characteristic-zero coordinates");
  my(forms=vector(3,b,+oo),single=data[255]);
  for(j=1,n-1,if(coef[14,j],
    my(part=full[j],s=#part-1,constant=valuation(coef[14,j],2)+single[4]-sum(k=1,#part,data[part[k]][4]));
    require(single[3]-sum(k=1,#part,data[part[k]][3])==s,"Partition slope");
    forms[s]=min(forms[s],constant);
  ));
  my(denom_v=valuation(matdet(vecextract(base,ix,[1..14])),2));
  my(precision=max(denom_v,vecmax(vector(255,b,if(data[b],data[b][4],0)))));
  for(j=1,n-1,my(part=full[j],constant=forms[#part-1]);
    if(constant!=+oo,precision=max(precision,constant+denom_v-single[4]+sum(k=1,#part,data[part[k]][4]))));
  my(small=vector(cut));
  for(depth=0,cut-1,
    my(weighted=matdiagonal(vector(256,w,2^(depth*hammingweight(w-1))))*raw);
    for(j=1,n,weighted[,j]=primitive(weighted[,j]));
    my(rankall=matrank(Mod(weighted,2)),srank=matrank(Mod(vecextract(weighted,[1..256],proper),2)));
    small[depth+1]=[rankall,srank];
  );
  if(emit_native,
    rank_job(Str(label,"-stable-basis"),vecextract(allstable,[1..256],witness),14);
    rank_job(Str(label,"-proper-basis"),vecextract(allstable,[1..256],witness[1..13]),13);
  );
  return([label,subs,n,cut,1+precision,small,vector(#forms,i,if(forms[i]==+oo,"none",forms[i])),vector(14,i,full[witness[i]])]);
};

\\ Compress the 256 evaluation rows without changing their integer span.
free_map(slots,marks)={
  my(rows=matrix(8,4),words=select(w->hammingweight(w)==4,[0..255]),m=matrix(256,16));
  for(i=3,8,rows[i,]=vector(4,j,marks[i-2][1]^(4-j)*marks[i-2][2]^(j-1)));
  for(a=1,4,for(b=1,4,
    rows[1,]=vector(4,j,j==a);rows[2,]=vector(4,j,j==b);
    for(k=1,#words,my(w=words[k],u=positions(w,8),v=positions(255-w,8));
      m[w+1,4*(a-1)+b]=(-1)^(vecsum(u)-10)*matdet(vecextract(rows,u,[1..4]))*matdet(vecextract(rows,v,[1..4])));
  ));
  for(i=1,8,my(old=m,s=slots[i]);
    for(w=0,255,my(z=bitnegimply(w,2^(i-1)),j=1+bittest(w,i-1));
      m[w+1,]=s[1,j]*old[z+1,]+s[2,j]*old[z+2^(i-1)+1,]));
  return(m);
};
free_slice(m,r)=sum(i=1,4,r[i]*vecextract(m,[1..matsize(m)[1]],[4*i-3..4*i]));
curve_row(x)=vector(4,k,x[1]^(4-k)*x[2]^(k-1));
\\ A column-independent matrix with integral row HNF B has saturated image C*B^-1.
fast_saturation(a)={
  my(c=vecextract(a,[1..matsize(a)[1]],matindexrank(a)[2]));
  return(c*(mathnf(c~)~)^-1);
};

kernel_check(frames,depths,marks,with_proper)={
  my(sl=vector(8,i,frames[i]*matdiagonal([1,2^depths[i]])),raw=free_map(sl,marks),m=mathnf(raw~)~);
  my(n=matsize(m)[1],flip_cols=vector(16,i,1+4*((i-1)%4)+(i-1)\4),flipped=vecextract(m,[1..n],flip_cols));
  require(n==10,"Contraction rank");
  my(span=matrix(n,0));
  for(i=1,6,my(v=curve_row(marks[i]),tan=fast_saturation(matconcat([free_slice(m,v),free_slice(flipped,v)])));
    require(matsize(tan)[2]==6,"Tangent rank");span=mathnf(matconcat([span,tan])));
  my(smith=smith_nonzero(span));require(#smith==10,"Tangent span rank");
  if(!with_proper,return([depths,vecprod(smith)]));
  my(rows=veronese(frames,4),r=rows[1,],s=rows[2,],central=free_slice(raw,r)*s~,col=primitive(free_slice(m,r)*s~));
  my(im=image_cycle(sl,rows)[2],dual=vector(256,k,(-1)^hammingweight(k-1)*central[257-k])~);
  require(primitive(im)==primitive(dual) || primitive(im)==-primitive(dual),"Connected image Poincare-dual check");
  my(after=smith_nonzero(matconcat([span,col])));
  my(proper=proper_blocks(sl),lower=smith_nonzero(proper),complete=smith_nonzero(matconcat([proper,primitive(im)])));
  require(smith[1..9]==vector(9,i,1) && after==vector(10,i,1) && lower[1..13]==vector(13,i,1) && complete==vector(14,i,1),"Integral fourfold certificate");
  if(emit_native,rank_job(Str("proper-depth-",depths[1],"-",depths[8]),proper,13);
    rank_job(Str("fourfold-depth-",depths[1],"-",depths[8]),matconcat([proper,primitive(im)]),14));
  return([depths,vecprod(smith),vecprod(after),vecprod(lower),vecprod(complete),content(im)]);
};

\\ Ten factors sharing one binary residue direction.
gap_example()={
  my(fr=vector(10,i,[1,0;2*(i-1),1]),T=sum(i=1,10,sum(j=1,i-1,valuation(2*(i-j),2))));
  my(depth=vector(10,i,i*(T+1)),parts=even_partitions(1023),first=vector(1024),sel=vector(1023));
  for(b=1,1023,if(!(hammingweight(b)%2),
    my(ids=positions(b,10));sel[b]=sum(k=1,#ids/2-1,2^(ids[k]-1))));
  for(i=1,#parts,my(word=sum(j=1,#parts[i],sel[parts[i][j]]));if(!first[1+word],first[1+word]=i));
  my(chosen=select(i->i>0,first),used=Set(concat(vector(#chosen,i,parts[chosen[i]]))));
  for(j=1,#used,my(b=used[j],ids=positions(b,10),u=block_data(fr,b)[1]);
    my(v=vector(#u,w,if(u[w],valuation(u[w],2)+sum(i=1,#ids,bittest(w-1,i-1)*depth[ids[i]]),+oo)));
    my(hits=select(w->v[1+w]==vecmin(v),[0..#u-1]));
    require(#hits==1 && hits[1]==restrict_word(sel[b],ids),"Separated-depth pivot"));
  require(#chosen==catalan(5),"Ten-slot binary rank");
  return([T,depth,#chosen,#used]);
};

go()={
  my(affine=vector(8,i,[1,0;i-1,1]));
  my(split=[[1,0;0,1],[1,0;2,1],[1,0;4,1],[1,0;6,1],[1,0;1,1],[1,0;3,1],[0,-1;1,0],[2,-1;1,0]]);
  my(a=analyze("affine",affine),b=analyze("three-branches",split));
  my(repeated=vector(8,i,[1,0;[0,1,0,1,2,3,4,5][i],1]),standard=vector(6,i,[1,i-1]));
  my(controls=vector(3,i,kernel_check(repeated,[[0,0,0,0,0,0,0,0],[3,3,5,3,5,4,6,5],[1,2,3,4,5,6,7,8]][i],standard,0)));
  my(hard=vector(3,i,my(fr=if(i==1,affine,split));kernel_check(fr,[vector(8,j,6),vector(8,j,5),vector(8,j,j+2)][i],vector(6,j,Vec(fr[j+2][,1])),1)));
  require(vector(3,i,controls[i][2])==[1,1,1] && vector(3,i,hard[i][2])==[16,8,2],"Marked kernel indices");
  require(a[4..7]==[3,30,[[14,14],[14,14],[14,14]],[-2,-4,-6]] && b[4..7]==[3,52,[[14,14],[14,14],[14,14]],[-2,-4,-5]],"Stable ranges and quotient exponents");
  if(!emit_native,print("{\"fields\":[\"configuration\",\"even_support_counts\",\"octet_partitions\",\"stable_from_depth\",\"frame_congruence_exponent\",\"small_depth_full_and_proper_partition_binary_ranks\",\"minimum_intercepts_for_slopes_1_2_3\",\"stable_basis_partition_masks\"],\"families\":[",a,",",b,"],\"tangent_controls_depths_and_index\":",controls,",\"marked_fields\":[\"depths\",\"tangent_index\",\"kernel_index_after_fourfold\",\"proper_index\",\"ambient_index_after_fourfold\",\"unbalanced_projection_content\"],\"marked\":",hard,",\"separated_decade_contact_depths_rank_tested_blocks\":",gap_example(),"}"));
};
if(octet_depth_library_only!=1,iferr(go(),failure,print(failure);quit(1)));
