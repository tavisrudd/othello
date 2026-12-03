\\ C1320 referee checks for notes/C1311/report--four-type-powers.org and
\\ notes/C1311/report--five-type-restitution.org.  PARI/GP 2.17.3, from the Othello root:
\\   gp -fq -s 2G notes/C1320/four-five-type-review.gp </dev/null | cmp - notes/C1320/four-five-type-review.out
\\ Independent reference implementation (no code shared with notes/C1311).
\\ A lattice is a 2x2 matrix whose columns are a basis in the common (e,f).
\\ A pattern is a vector of [M,a]: the factor Sym^a(L_M) in the monomial
\\ basis x^(a-w) y^w, w=0..a.  Coordinates are mixed radix, first factor
\\ least significant.

\\ derivation of Sym^a induced by the 2x2 matrix N acting on (x,y) columns
symder(N,a)={
  my(D=matrix(a+1,a+1));
  for(w=0,a,
    \\ d(x^(a-w) y^w) = (a-w) x^(a-w-1) y^w (N11 x + N21 y) + w x^(a-w) y^(w-1) (N12 x + N22 y)
    D[w+1,w+1]+=(a-w)*N[1,1]+w*N[2,2];
    if(w<a,D[w+2,w+1]+=(a-w)*N[2,1]);
    if(w>0,D[w,w+1]+=w*N[1,2]));
  D;
};
kron(A,B)={ \\ B more significant
  my(ra=matsize(A)[1],ca=matsize(A)[2],rb=matsize(B)[1],cb=matsize(B)[2]);
  matrix(ra*rb,ca*cb,i,j,A[(i-1)%ra+1,(j-1)%ca+1]*B[(i-1)\ra+1,(j-1)\ca+1]);
};
totalop(pat,X)={
  my(n=#pat,dims=vector(n,i,pat[i][2]+1),tot=0);
  for(i=1,n,
    my(N=pat[i][1]^(-1)*X*pat[i][1],T=Mat(1));
    for(j=1,n,T=kron(T,if(j==i,symder(N,pat[i][2]),matid(dims[j]))));
    tot+=T);
  tot;
};
\\ saturated integral invariants: integer kernel of the sl2 raising and lowering operators
invlat(pat)={
  my(E=totalop(pat,[0,1;0,0]),F=totalop(pat,[0,0;1,0]),S=matconcat([E;F]));
  S*=denominator(S);
  matkerint(S);
};
\\ merge from labelled slots (all degree one) to consecutive blocks of the given sizes
mergemat(sizes)={
  my(n=vecsum(sizes),dims=vector(#sizes,i,sizes[i]+1),tot=prod(i=1,#dims,dims[i]));
  my(M=matrix(tot,2^n));
  for(word=0,2^n-1,
    my(row=0,stride=1,off=0);
    for(i=1,#sizes,
      row+=stride*hammingweight(bitand(word>>off,2^sizes[i]-1));
      stride*=dims[i];off+=sizes[i]);
    M[row+1,word+1]=1);
  M;
};
\\ index data of the lattice spanned by columns A inside the saturated lattice with basis T
relsmith(T,A)={
  my(C=matsolve(T~*T,T~*A));
  if(T*C!=A || denominator(C)!=1,error("not contained"));
  if(matrank(C)!=matsize(T)[2],error("rank deficient"));
  my(d=select(x->x!=0,Vec(matsnf(C))));
  if(#d!=matsize(T)[2],error("snf rank"));
  select(x->x!=1,vecsort(d));
};
\\ primitive bracket columns and all perfect matchings on labelled slots
allmatch(n,free)={
  if(#free==0,return([[]]));
  my(out=List(),a=free[1]);
  for(k=2,#free,
    my(rest=select(x->x!=a&&x!=free[k],free),sub=allmatch(n,rest));
    for(t=1,#sub,listput(out,concat([[a,free[k]]],sub[t]))));
  Vec(out);
};
matchlat(slots)={
  my(n=#slots,J=[0,1;-1,0],ms=allmatch(n,[1..n]),cols=matrix(2^n,#ms));
  my(br=matrix(n,n,i,j,if(i<j,my(c=slots[i]^(-1)*J*(slots[j]^(-1))~);c/content(c),0)));
  for(t=1,#ms,
    for(word=0,2^n-1,
      my(v=1);
      for(k=1,#ms[t],my(i=ms[t][k][1],j=ms[t][k][2]);
        v*=br[i,j][1+bittest(word,i-1),1+bittest(word,j-1)];if(!v,break));
      cols[word+1,t]=v));
  cols;
};
labelled(slots)=vector(#slots,i,[slots[i],1]);
\\ products of saturated invariants on complementary proper even supports
properlat(slots)={
  my(n=#slots,cols=List());
  for(mask=1,2^n-2,if(bittest(mask,0)&&hammingweight(mask)%2==0,
    my(ids=select(i->bittest(mask,i-1),[1..n]),jds=select(i->!bittest(mask,i-1),[1..n]));
    my(A=invlat(labelled(vector(#ids,i,slots[ids[i]]))),B=invlat(labelled(vector(#jds,i,slots[jds[i]]))));
    for(a=1,matsize(A)[2],for(b=1,matsize(B)[2],
      listput(cols,vector(2^n,r,my(w=r-1);
        A[1+sum(i=1,#ids,bittest(w,ids[i]-1)<<(i-1)),a]*B[1+sum(i=1,#jds,bittest(w,jds[i]-1)<<(i-1)),b])~)))));
  matconcat(Vec(cols));
};
ray(a,q)=if(a<0,[0,-q;1,0],[1,0;a,q]);

ball(p,R)={my(v=List([matid(2)]));for(k=1,R,my(q=p^k);for(a=0,q-1,listput(v,[1,0;a,q]));forstep(b=0,q-1,p,listput(v,[b,q;1,0])));Vec(v)};
slotsof(types,mult)=concat(vector(#types,i,vector(mult[i],j,types[i])));
tally(~h,r)=mapput(~h,r,if(mapisdefined(h,r),mapget(h,r),0)+1);

\\ 1. Four types: nonunit Smith factors of labelled H/P, and of the merged images of H and P.
hp(types,mult)={my(s=slotsof(types,mult));relsmith(invlat(labelled(s)),matchlat(s))};
mg(types,mult,sizes,btypes)={
  my(s=slotsof(types,mult),T=invlat(vector(#sizes,i,[btypes[i],sizes[i]])),Mg=mergemat(sizes));
  [relsmith(T,Mg*invlat(labelled(s))),relsmith(T,Mg*matchlat(s))];
};
{my(bin=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]],star=vector(4,i,ray([0,1,2,-1][i],3^[2,3,4,5][i])));
print("four labelled binary 1111 ",hp(bin,[1,1,1,1])," 3221 ",hp(bin,[3,2,2,1])," 3311 ",hp(bin,[3,3,1,1])," 1331 ",hp(bin,[1,3,3,1])," 2222 ",hp(bin,[2,2,2,2])," three-types-332 ",hp(bin[1..3],[3,3,2]));
print("four labelled star 1111 ",hp(star,[1,1,1,1])," 3221 ",hp(star,[3,2,2,1])," 2222 ",hp(star,[2,2,2,2]));
print("four merged [H,P] binary 2222 ",mg(bin,[2,2,2,2],[2,2,2,2],bin)," 3221 ",mg(bin,[3,2,2,1],[3,2,2,1],bin)," 3311 ",mg(bin,[3,3,1,1],[3,3,1,1],bin));
print("four partial [H,P] binary (2+1,2,2,1) ",mg(bin,[3,2,2,1],[2,1,2,2,1],[bin[1],bin[1],bin[2],bin[3],bin[4]])," (2,1+1,1+1,1+1) ",mg(bin,[2,2,2,2],[2,1,1,1,1,1,1],[bin[1],bin[2],bin[2],bin[3],bin[3],bin[4],bin[4]]));
print("four merged [H,P] star 2222 ",mg(star,[2,2,2,2],[2,2,2,2],star)," 3221 ",mg(star,[3,2,2,1],[3,2,2,1],star));}

\\ 2. Five specified lattices: the six-slot defect and every residual profile.
{my(T5=[ray(0,2),ray(1,8),ray(3,8),[0,-8;1,0],[2,-8;1,0]],tot=vector(4),bad=List(),zero=0);
my(s=slotsof(T5,[2,1,1,1,1]),H=invlat(labelled(s)));
print("five A2BCDF H/proper ",relsmith(H,properlat(s))," H/matchings ",relsmith(H,matchlat(s)));
for(code=1,3^5-1,
  my(c=vector(5,i,(code\3^(i-1))%3),n=vecsum(c));
  if(n%2||#select(a->a==2,c)>3,next);
  my(idx=select(i->c[i]>0,[1..5]),sl=slotsof(T5,c),T=invlat(vector(#idx,k,[T5[idx[k]],c[idx[k]]])));
  tot[n/2]++;
  if(matsize(T)[2]==0,zero++;next);
  my(r=relsmith(T,mergemat(vector(#idx,k,c[idx[k]]))*if(n==8,properlat(sl),invlat(labelled(sl)))));
  if(#r,listput(bad,[c,r])));
print("five profiles ",tot," rank-zero ",zero," nonunit ",Vec(bad));}

\\ 3. Dyadic obstruction: cokernel of H(L,L,M1..M4) -> saturated invariants of Sym^2 L (x) M1..M4
\\ for a doubled vertex L and four further vertices, all five distinct.
obs(L,Ms)=relsmith(invlat(concat([[L,2]],vector(4,i,[Ms[i],1]))),mergemat([2,1,1,1,1])*invlat(labelled(concat([L,L],Ms))));
scan(R,permille)={
  my(V=ball(2,R),n=#V,cnt=0,h=Map());
  forsubset([n,4],sub,for(l=1,n,if(!setsearch(Set(Vec(sub)),l),
    if(permille && random(1000)>=permille,next);
    cnt++;tally(~h,obs(V[l],vector(4,i,V[sub[i]]))))));
  print("obstruction radius ",R," permille ",permille," tested ",cnt," cokernels ",Mat(h));
};
scan(2,0);
setrand(20261202);scan(3,25);

\\ 4. Four equal slots and four arbitrary ones at two: H_8 modulo proper-support products.
{my(V=ball(2,3),h=Map());setrand(7);
for(t=1,24,
  my(L=V[1+random(#V)],s=concat(vector(4,i,L),vector(4,i,V[1+random(#V)])));
  tally(~h,relsmith(invlat(labelled(s)),properlat(s))));
print("eight L^4 M1..M4 at 2: ",Mat(h));}

\\ 5. Residual profile (2,2,2;1,1) on random five distinct vertices: merged image of
\\ proper-support products and of the labelled saturated lattice.
resid(p,R,count,seed)={
  my(V=ball(p,R),hp=Map(),hh=Map());setrand(seed);
  for(t=1,count,
    my(idx=[]);while(#idx<5,idx=Set(concat(idx,[1+random(#V)])));
    my(T5=vector(5,i,V[idx[i]]),s=[T5[1],T5[1],T5[2],T5[2],T5[3],T5[3],T5[4],T5[5]]);
    my(T=invlat([[T5[1],2],[T5[2],2],[T5[3],2],[T5[4],1],[T5[5],1]]),Mg=mergemat([2,2,2,1,1]));
    tally(~hp,relsmith(T,Mg*properlat(s)));tally(~hh,relsmith(T,Mg*invlat(labelled(s)))));
  print("residual 22211 at ",p," radius ",R,": proper ",Mat(hp)," labelled ",Mat(hh));
};
resid(2,3,40,11);
resid(3,2,20,11);
