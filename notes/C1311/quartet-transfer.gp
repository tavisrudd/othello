\\ Run with PARI/GP 2.17.3 from the Othello root.
\\ Each positive determinant slot basis is given by its columns in (e,f).
require(ok,reason)=if(!ok,error(reason));
smith_nonzero(m)=vecsort(select(x->x>0,matsnf(mathnf(m))));
powerset(n)=[0..2^n-1];
basic_bracket=[0,1;-1,0];
bracket(a,b)=a^(-1)*basic_bracket*(b^(-1))~;
primitive(m)=m/content(m);
positions(mask,n)=select(i->bittest(mask,i-1),[1..n]);
restrict_word(word,indices)=sum(i=1,#indices,bittest(word,indices[i]-1)*2^(i-1));
box(x,y,ids,jds)=vector(2^(#ids+#jds),r,x[1+restrict_word(r-1,ids)]*y[1+restrict_word(r-1,jds)])~;
pair_column(a,b,prim=1)={
  my(m=bracket(a,b));
  if(prim,m=primitive(m));
  return(vector(4,k,m[1+bittest(k-1,0),1+bittest(k-1,1)])~);
};
matching_columns(slots)={
  my(n=#slots,cols=List());
  if(n==2,return(Mat(pair_column(slots[1],slots[2]))));
  for(j=2,n,
    my(ids=[1,j],jds=select(i->i!=1 && i!=j,[1..n]));
    my(a=pair_column(slots[1],slots[j]),b=matching_columns(vector(#jds,i,slots[jds[i]])));
    for(k=1,matsize(b)[2],listput(cols,box(a,b[,k],ids,jds)));
  );
  return(matconcat(Vec(cols)));
};

\\ Evaluate the fundamental class of the connected image subtorus.
\\ Pullbacks of target H^1 span its integral H^1; column HNF gives the index.
image_cycle(slots,rows)={
  my(n=#slots,r=matsize(rows)[2],cols=matrix(2*r,2*n));
  require(n==2*r,"Middle-dimensional slot count");
  for(i=1,n,for(j=1,r,for(k=1,2,for(h=1,2,
    cols[2*j-2+h,2*i-2+k]=rows[i,j]*slots[i][h,k];
  ))));
  for(i=1,n,require(matdet(slots[i])>0,"Elliptic orientation"));
  my(idx=abs(matdet(mathnf(cols))),answer=vector(2^n));
  for(t=0,2^n-1,
    my(test=matrix(n,n,i,j,cols[i,2*j-bittest(t,j-1)]));
    answer[t+1]=(-1)^(n*(n-1)/2+hammingweight(t))*matdet(test)/idx;
  );
  require(denominator(answer)==1,"Nonintegral fundamental class");
  return([idx,answer~]);
};
raw_pairing(slots,permutation)={
  my(a=permutation[1..2],b=permutation[3..4]);
  return(box(pair_column(slots[a[1]],slots[a[2]],0),pair_column(slots[b[1]],slots[b[2]],0),a,b));
};
ray_slope(a,q)=if(a<0,[0,-q;1,0],[1,0;a,q]);
veronese(slots,r)=matrix(#slots,r,i,j,slots[i][1,1]^(r-j)*slots[i][2,1]^(j-1));

check_quartet(slots,rows,expected)={
  my(m=matching_columns(slots),pre=smith_nonzero(m),s=image_cycle(slots,rows));
  my(post=smith_nonzero(matconcat([m,s[2]])));
  require(pre==[1,expected] && post==[1,1],"Quartet saturation");
  return([pre,s[1],post]);
};
check_six(slots)={
  my(m=matching_columns(slots),partial=m);
  for(mask=1,63,if(hammingweight(mask)==4,
    my(ids=positions(mask,6),jds=positions(63-mask,6),four=vector(4,i,slots[ids[i]]));
    my(surface=image_cycle(four,veronese(four,2))[2]);
    my(divisor=pair_column(slots[jds[1]],slots[jds[2]]));
    partial=matconcat([partial,box(surface,divisor,ids,jds)]);
  ));
  my(s=image_cycle(slots,veronese(slots,3)));
  my(a=smith_nonzero(m),b=smith_nonzero(partial),c=smith_nonzero(matconcat([partial,s[2]])));
  return([a,b,s[1],c]);
};
\\ Compare with the full saturated Hodge lattices on both proper supports.
\\ The double integral kernel computes the saturation of a rational span.
satcols(a)=matkerint(matkerint(a~)~);
proper_blocks(slots)={
  my(n=#slots,total=2^n-1,cols=List());
  for(mask=1,total-1,if(bittest(mask,0) && hammingweight(mask)%2==0,
    my(ids=positions(mask,n),jds=positions(total-mask,n));
    my(left=satcols(matching_columns(vector(#ids,i,slots[ids[i]]))));
    my(right=satcols(matching_columns(vector(#jds,i,slots[jds[i]]))));
    for(i=1,matsize(left)[2],for(j=1,matsize(right)[2],
      listput(cols,box(left[,i],right[,j],ids,jds));
    ));
  ));
  return(mathnf(matconcat(Vec(cols))));
};
higher_check(slots,p)={
  my(n=#slots,ordinary=matching_columns(slots),proper=proper_blocks(slots));
  my(image=image_cycle(slots,veronese(slots,n/2)));
  my(result=[smith_nonzero(ordinary),smith_nonzero(proper),image[1],smith_nonzero(matconcat([proper,image[2]]))]);
  my(rank=matsize(proper)[2]);
  require(result[2]==concat(vector(rank-1,i,1),[p]) && result[4]==vector(rank,i,1),"Higher-slot saturation");
  return(result);
};
check_all()={
  my(binary=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]]);
  my(rows=[1,1;1,-1;1,0;0,1],proof=image_cycle(binary,rows));
  my(raw=matconcat([raw_pairing(binary,[1,2,3,4]),raw_pairing(binary,[1,3,2,4])]));
  my(ab=matinverseimage(raw,proof[2]));
  require(proof[1]==4 && abs(ab[1])==16 && abs(ab[2])==32,"Binary graph coordinates");
  my(first=check_quartet(binary,rows,2));
  my(star=vector(4,i,ray_slope([0,1,2,-1][i],3^[2,3,4,5][i])));
  my(second=check_quartet(star,veronese(star,2),9));
  my(p=3,l=2,ds=[3,2,4,3],other=[[1,0;0,p^ds[1]],[1,0;1,p^ds[2]],[0,-p^(l+ds[3]);1,0],[p^l,-p^(l+ds[4]);1,0]]);
  my(third=check_quartet(other,[1,0;1,p^l;0,1;1,1],p^vecmin(ds)));
  my(rays=[-1,0,1,2,3,4],six=vector(6,i,ray_slope(rays[i],5)));
  my(fourth=check_six(six));
  require(fourth==[[1,5,5,5,25],[1,1,1,1,5],25,[1,1,1,1,1]],"Six-slot layers");
  my(depths=[1,2,3,4,2,3],six_mixed=vector(6,i,ray_slope(rays[i],5^depths[i])));
  my(fifth=check_six(six_mixed));
  require(fifth[3]==125 && fifth[4]==[1,1,1,1,1],"Mixed-depth six-slot test");
  my(cherries=[[1,0;0,4],[1,0;2,4],[1,0;1,4],[1,0;3,4],[0,-4;1,0],[2,-4;1,0]]);
  my(sixth=higher_check(cherries,2));
  my(eight=vector(8,i,ray_slope(i-2,7)),seventh=higher_check(eight,7));
  require(sixth[3]==32 && valuation(seventh[3],7)==3,"Veronese index");
  print("{\"binary_coefficients\":",Vec(ab),",\"binary\":",first,",\"star\":",second,",\"long_binary\":",third,",\"six_star\":",fourth,",\"mixed_six_star\":",fifth,",\"six_binary_pairs\":",sixth,",\"eight_star\":",seventh,"}");
};
if(transfer_library_only!=1,iferr(check_all(),failure,print(failure);quit(1)));
