ap_library_only=1;read("notes/C1320/decet-progression.gp");
\\ Products of saturated pair and quartet classes on a ten-slot dyadic block.
en_require(ok,reason)=if(!ok,error(reason));
en_frames(y)=vector(10,i,[1,0;i-1,2^en_depth[i]]);
en_pair(i,j,k,l,F)={
  my(v=F[i][,k],w=F[j][,l]);v[1]*w[2]-v[2]*w[1]
};
en_small(t,y)={
  my(F=en_frames(y),n=#t,ms=if(n==2,[[[1,2]]],if(n==4,[[[1,2],[3,4]],[[1,3],[2,4]]],[[[1,2],[3,4],[5,6]],[[1,2],[3,6],[4,5]],[[1,4],[2,3],[5,6]],[[1,6],[2,3],[4,5]],[[1,6],[2,5],[3,4]]])),
     A=matrix(2^n,#ms,i,j,prod(k=1,#ms[j],
       my(a=ms[j][k][1],b=ms[j][k][2]);
       en_pair(t[a],t[b],1+bittest(i-1,a-1),1+bittest(i-1,b-1),F))),
     C=(mathnf(A~)~)^(-1),M=A*C);
  en_require(matsize(C)==[#ms,#ms] && denominator(M)==1,"integral basis on support");
  [valuation(denominator(C),2),vector(#ms,j,sum(i=1,2^n,(M[i,j]%2)*2^(i-1)))]
};
en_parts(s)={
  if(!s,return([[]]));
  my(t=s,i=valuation(s,2),L=List());
  while(t,if(bittest(t,i) && (hammingweight(t)==2 || hammingweight(t)==4 || hammingweight(t)==6),
    foreach(en_parts(bitxor(s,t)),r,listput(L,concat([t],r))));t=bitand(t-1,s));
  Vec(L)
};
\\ Embed a short-support word vector by repeating its values on unused slots.
en_embed(b,x)={
  my(key=[b,x]);if(mapisdefined(en_cache,key),return(mapget(en_cache,key)));
  my(s=en_idx[b],v=sum(w=0,1023,
       2^w*bittest(x,sum(j=1,#s,bittest(w,s[j]-1)*2^(j-1)))));
  mapput(en_cache,key,v);v
};
en_add(v)={
  my(original=v);
  while(v,my(k=logint(v,2)+1);
    if(!en_basis[k],en_basis[k]=v;listput(en_chosen,original);return());
    v=bitxor(v,en_basis[k]))
};
en_rank(t,table,control)={
  my(bits=vector(1023));
  foreach(en_sets,s,
    my(key=apply(j->t[j],en_idx[s]),localcols=mapget(table,key));
    bits[s]=apply(x->en_embed(s,x),localcols));
  en_basis=vector(1024);en_chosen=List();
  foreach(en_partitions,P,
    my(a=[2^1024-1]);
    foreach(P,b,my(out=List());foreach(a,z,foreach(bits[b],w,listput(out,bitand(z,w))));a=Vec(out));
    foreach(a,x,en_add(x));if(#en_chosen==42,break));
  if(control,
    my(A=matrix(1024,#en_chosen,i,j,bittest(en_chosen[j],i-1)));
    en_require(matrank(Mod(A,2))==#en_chosen,"direct word matrix rank"));
  #en_chosen
};


first_parts(s)={
 if(!s,return([[]]));my(t=s,i=valuation(s,2),L=List());
 while(t,if(bittest(t,i)&&hammingweight(t)%2==0,
   foreach(first_parts(bitxor(s,t)),r,listput(L,concat([t],r))));t=bitand(t-1,s));Vec(L)
};
first_pq(s)={
 if(!s,return([[]]));my(t=s,i=valuation(s,2),L=List());
 while(t,if(bittest(t,i)&&(hammingweight(t)==2||hammingweight(t)==4),
   foreach(first_pq(bitxor(s,t)),r,listput(L,concat([t],r))));t=bitand(t-1,s));Vec(L)
};
first_rank(include_full)={
 en_basis=vector(1024);en_chosen=List();
 foreach(first_parts(1023),P,if(include_full||#P>1,
   my(x=2^1024-1);foreach(P,b,x=bitand(x,first_masks[b]));en_add(x)));
 #en_chosen
};
first_basis(t,ms)={
 my(F=en_frames(0),n=#t,A=matrix(2^n,#ms,i,j,prod(k=1,#ms[j],
   my(a=ms[j][k][1],b=ms[j][k][2]);
   en_pair(t[a],t[b],1+bittest(i-1,a-1),1+bittest(i-1,b-1),F))));
 (mathnf(A~)~)^(-1)
};
first_main()={
first_depth=[2,2,2,2,4,0,3,0,4,0];
ap_deltas=vector(1024,i,ap_delta(i-1));
first_masks=vector(1023);
for(b=1,1023,if(hammingweight(b)%2==0,
  my(B=ap_block(b),v=apply(t->valuation(t[3],2)+sum(i=0,9,bittest(t[1],i)*first_depth[i+1]),B),z=vecmin(v));
  first_masks[b]=sum(j=1,#B,if(v[j]==z,2^B[j][1],0));
  for(i=0,9,if(!bittest(b,i),first_masks[b]=bitor(first_masks[b],first_masks[b]*2^(2^i))));
));
proper=first_rank(0);full=first_rank(1);
en_depth=first_depth;
en_sets=select(b->hammingweight(b)==2||hammingweight(b)==4||hammingweight(b)==6,[1..1023]);
en_idx=vector(1023,b,select(i->bittest(b,i-1),[1..10]));
en_partitions=en_parts(1023);en_cache=Map();
table=Map();foreach(en_sets,s,my(key=en_idx[s]);mapput(table,key,en_small(key,0)[2]));
saturated=en_rank([1..10],table,1);
sextet=first_basis([2,4,5,6,7,9],[[[1,2],[3,4],[5,6]],[[1,2],[3,6],[4,5]],[[1,4],[2,3],[5,6]],[[1,6],[2,3],[4,5]],[[1,6],[2,5],[3,4]]]);
quartet=first_basis([1,3,8,10],[[[1,2],[3,4]],[[1,3],[2,4]]]);
en_require(sextet[,2]==[0,1/32,-1/16,1/16,-7/16]~ && quartet[,2]==[0,1]~,"repair basis coefficients");
en_partitions=first_pq(1023);pair_quartet=en_rank([1..10],table,1);
my(repair6=mapget(table,en_idx[378])[2],repair4=mapget(table,en_idx[645])[2]);
en_add(bitand(en_embed(378,repair6),en_embed(645,repair4)));
en_require(#en_chosen==42,"explicit saturated support repair");
en_require(proper==41 && full==41 && pair_quartet==41 && saturated==42,"rank certificate");
print("{\"depths\":",Vec(first_depth),",\"proper_veronese_rank\":",proper,",\"full_veronese_rank\":",full,",\"saturated_pair_quartet_rank\":",pair_quartet,",\"saturated_proper_rank\":",saturated,"}");
};
iferr(first_main(),err,print(err);quit(1));
quit;
