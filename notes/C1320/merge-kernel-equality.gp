\\ C1320: direct test of ker(mu|P_{s,1}) = [u,z] P_{s-1} for the merge
\\ mu: Sym^s L (x) L (x) R -> Sym^(s+1) L (x) R on primitive-bracket-product lattices.
\\ PARI/GP 2.17.3, from the Othello root:
\\   gp -fq -s 2G notes/C1320/merge-kernel-equality.gp </dev/null | cmp - notes/C1320/merge-kernel-equality.out
\\ Slots are 2x2 matrices with columns a basis in (e,f); word bit i-1 is the letter in slot i.
allmatch(free)={
  if(#free==0,return([[]]));
  my(out=List(),a=free[1]);
  for(k=2,#free,
    my(rest=select(x->x!=a&&x!=free[k],free),sub=allmatch(rest));
    for(t=1,#sub,listput(out,concat([[a,free[k]]],sub[t]))));
  Vec(out);
};
\\ columns: products of primitive brackets over the given matchings
matchcols(slots,ms)={
  my(n=#slots,J=[0,1;-1,0],cols=matrix(2^n,#ms));
  my(br=matrix(n,n,i,j,if(i<j,my(c=slots[i]^(-1)*J*(slots[j]^(-1))~);c/content(c),0)));
  for(t=1,#ms,for(word=0,2^n-1,
    my(v=1);
    for(k=1,#ms[t],my(i=ms[t][k][1],j=ms[t][k][2]);
      v*=br[i,j][1+bittest(word,i-1),1+bittest(word,j-1)];if(!v,break));
    cols[word+1,t]=v));
  cols;
};
\\ identification of consecutive blocks; a block of size a has monomial basis by y-degree
mergemat(from,sizes)={
  \\ from: current block sizes; sizes: how many consecutive current blocks form each new block
  my(dimf=vector(#from,i,from[i]+1),tf=prod(i=1,#dimf,dimf[i]),new=vector(#sizes),pos=0);
  for(i=1,#sizes,new[i]=sum(k=1,sizes[i],from[pos+k]);pos+=sizes[i]);
  my(tn=prod(i=1,#new,new[i]+1),M=matrix(tn,tf));
  for(idx=0,tf-1,
    my(d=vector(#from),r=idx);
    for(i=1,#from,d[i]=r%dimf[i];r\=dimf[i]);
    my(row=0,stride=1,p=0);
    for(i=1,#sizes,row+=stride*sum(k=1,sizes[i],d[p+k]);stride*=new[i]+1;p+=sizes[i]);
    M[row+1,idx+1]=1);
  M;
};
\\ index of the lattice spanned by B inside the lattice with basis K; [] means equality
relsmith(K,B)={
  if(matsize(K)[2]==0,if(B==0||matsize(B)[2]==0,return([]),error("nonzero in zero lattice")));
  my(C=matsolve(K~*K,K~*B));
  if(K*C!=B||denominator(C)!=1,error("not contained"));
  my(d=select(x->x!=0,Vec(matsnf(C))));
  if(#d!=matsize(K)[2],return(concat(select(x->x!=1,vecsort(d)),vector(matsize(K)[2]-#d,i,0))));
  select(x->x!=1,vecsort(d));
};
\\ L occupies slots 1..s+1; others follow, with block sizes osizes (equal neighbours only).
kertest(L,s,others,osizes)={
  my(slots=concat(vector(s+1,i,L),others),n=#slots,ones=vector(n,i,1));
  my(up=concat([s,1],osizes),ms=allmatch([1..n]));
  my(toup=mergemat(ones,concat([s],concat([1],osizes))));
  my(Pup=mathnf(toup*matchcols(slots,ms)));
  my(mu=mergemat(up,concat([2],vector(#osizes,i,1))));
  my(K=Pup*matkerint(mu*Pup));
  my(withz=select(m->#select(e->e==[s,s+1],m)>0,ms));
  relsmith(K,toup*matchcols(slots,withz));
};
\\ control with power: on the binary quartet the kernel on saturated invariants is strictly larger
control()={
  my(q=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]],slots=concat([q[1],q[1]],q),ms=allmatch([1..6]));
  my(P=mathnf(matchcols(slots,ms)),mu=mergemat(vector(6,i,1),[2,1,1,1,1]));
  my(K=P*matkerint(mu*P),Ksat=matkerint(matkerint(K~)~),B=matchcols(slots,select(m->#select(e->e==[1,2],m)>0,ms)));
  print("control binary quartet s=1: [u,z]P in ker(mu|P) ",relsmith(K,B),"; [u,z]P in [u,z]H ",relsmith(Ksat,B));
};
control();
ball(p,R)={my(v=List([matid(2)]));for(k=1,R,my(q=p^k);for(a=0,q-1,listput(v,[1,0;a,q]));forstep(b=0,q-1,p,listput(v,[b,q;1,0])));Vec(v)};
scan(p,R,s,m,permille,seed)={
  \\ every L and every m-multiset of other vertices (repeats merged into blocks) in the ball
  my(V=ball(p,R),n=#V,cnt=0,bad=List());setrand(seed);
  forvec(c=vector(m,i,[1,n]),
    my(sz=List(),prev=0);
    for(i=1,m,if(c[i]==prev,sz[#sz]++,listput(sz,1));prev=c[i]);
    for(l=1,n,
      if(permille && random(1000)>=permille,next);
      cnt++;
      my(r=kertest(V[l],s,vector(m,i,V[c[i]]),Vec(sz)));
      if(#r,listput(bad,[l,c,r]))),1);
  print("p=",p," radius ",R," s=",s," other slots ",m," permille ",permille," tested ",cnt," unequal ",#bad," ",Vec(bad));
};
scan(2,2,1,2,0,1);scan(2,2,1,4,0,1);
scan(2,2,2,1,0,1);scan(2,2,2,3,0,1);
scan(2,2,3,2,0,1);scan(2,3,2,3,60,2);scan(2,2,3,4,40,3);scan(2,2,4,2,0,1);
scan(3,1,1,4,0,1);scan(3,1,2,3,0,1);scan(3,2,2,3,60,4);scan(3,1,3,2,0,1);scan(3,2,3,4,8,5);scan(3,1,4,2,0,1);
