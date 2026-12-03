\\ Products of saturated pair and quartet classes on a ten-slot dyadic block.
en_require(ok,reason)=if(!ok,error(reason));
en_frames(y)=[matid(2),[1,0;0,2],[1,0;1,2],[0,2;1,0],[1,0;0,2*y],[1,0;y,2*y]];
en_pair(i,j,k,l,F)={
  if(i==5 && j==6,return([1,2;-2,0][k,l]));
  my(v=F[i][,k],w=F[j][,l]);v[1]*w[2]-v[2]*w[1]
};
en_small(t,y)={
  my(F=en_frames(y),n=#t,ms=if(n==2,[[[1,2]]],[[[1,2],[3,4]],[[1,3],[2,4]]]),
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
  while(t,if(bittest(t,i) && (hammingweight(t)==2 || hammingweight(t)==4),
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
en_main()={
  my(types=List(),cap=0,out=List());
  en_sets=select(b->hammingweight(b)==2||hammingweight(b)==4,[1..1023]);
  en_idx=vector(1023,b,select(i->bittest(b,i-1),[1..10]));
  en_partitions=en_parts(1023);en_cache=Map();
  foreach([2,4],n,forvec(t=vector(n,k,[1,6]),
    if(sum(i=1,n,t[i]==5)<=1 && sum(i=1,n,t[i]==6)<=1,
      listput(types,Vec(t));cap=max(cap,en_small(t,0)[1])),1));
  for(c=-1,cap,
    my(table=Map(),n=0,controls=0);
    foreach(types,t,mapput(table,t,en_small(t,if(c<0,0,2^c))[2]));
    forvec(t=vector(8,i,[1,4]),my(check=n%31==0);controls+=check;
      en_require(en_rank(concat(Vec(t),[5,6]),table,check)==42,Str("rank at ",[c,t]));
      n++,1);
    en_require(n==binomial(11,8),"coverage");
    listput(out,[c,n,controls]));
  print("{\"cutoff\":",cap,",\"support_types\":",#types,",\"contact_strata_controls\":",Vec(out),",\"rank\":42}")
};
iferr(en_main(),err,print(err);quit(1));quit;
