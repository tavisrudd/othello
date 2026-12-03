\\ Coordinates on six pins of depth four and four free slots of depth two.
pk_need(ok, reason) = if(!ok, error(reason));
pk_match(slots) = {
  if(!#slots, return([[]]));
  my(result=List());
  forstep(i=2,#slots,2,
    my(left=if(i>2,slots[2..i-1],[]), right=if(i<#slots,slots[i+1..#slots],[]));
    foreach(pk_match(left),a, foreach(pk_match(right),b,
      listput(result,concat([[[slots[1],slots[i]]],a,b])))));
  Vec(result)
};
pk_words(slots,p) = {
  my(bases=pk_match([1..#slots]));
  matrix(2^#slots,#bases,w,j,prod(k=1,#bases[j],
    my(i=bases[j][k][1],h=bases[j][k][2], a=slots[i],b=slots[h]);
    my(x=bittest(w-1,i-1),y=bittest(w-1,h-1));
    if(x,if(y,0,-p^if(a<=6,4,2)), if(y,p^if(b<=6,4,2), b-a))))
};
pk_saturate(M) = M*(mathnf(M~)~)^(-1);
pk_index(slots) = vector(1024,w,1+sum(j=1,#slots,bittest(w-1,slots[j]-1)*2^(j-1)));
pk_vanish(slots,M) = {
  my(mask=sum(i=1,#slots,if(slots[i]<=6,2^(i-1),0)));
  my(ev=select(w->!bitand(w-1,mask),[1..2^#slots]));
  my(kernel=matker(vecextract(M,ev,[1..matsize(M)[2]])));
  if(matsize(kernel)[2],pk_saturate(M*kernel),matrix(2^#slots,0))
};

\\ Enumerate all proper even supports capable of a vanishing factor. The other
\\ support always receives its full integral invariant lattice.
pk_columns(p,r) = {
  my(columns=List());
  forsubset([10,2*r],q,
    my(Q=Vec(q), T=setminus([1..10],Q));
    if(#select(i->i<=6,Q)<4,next);
    my(A=pk_vanish(Q,pk_words(Q,p)), B=pk_saturate(pk_words(T,p)));
    my(qr=pk_index(Q),tr=pk_index(T));
    for(i=1,matsize(A)[2],for(j=1,matsize(B)[2],
      listput(columns,vector(1024,w,A[qr[w],i]*B[tr[w],j])~))));
  matconcat(Vec(columns))
};
pk_valuations(M,p) = {
  my(values=List(),modulus=p^8);
  for(h=0,7,
    my(pivot=matindexrank(Mod(M,p)),r=#pivot[1],n=matsize(M)[1],m=matsize(M)[2]);
    for(j=1,r,listput(values,h));
    if(#values==26,return(select(v->v>0,Vec(values))));
    my(I=Vec(pivot[1]),J=Vec(pivot[2]));
    my(R=setminus([1..n],vecsort(I)),C=setminus([1..m],vecsort(J)));
    if(r,M=lift(Mod(vecextract(M,R,C),modulus)-
      Mod(vecextract(M,R,J),modulus)*matinvmod(vecextract(M,I,J),modulus)*vecextract(M,I,C)));
    M=(M%modulus)/p;
    modulus/=p);
  error("insufficient precision")
};

\\ A small collection of proper products for the ternary cancellation.
\\ The input coordinates identify a deterministic pair of saturated basis columns.
pk_basis_products(p,r,requested) = {
  my(result=List(),offset=0);
  forsubset([10,2*r],q,
    my(Q=Vec(q), T=setminus([1..10],Q));
    my(ca=#pk_match([1..#Q]),cb=#pk_match([1..#T]),count=ca*cb);
    my(chosen=select(i->offset<i && i<=offset+count,requested));
    if(#chosen,
      my(A=pk_saturate(pk_words(Q,p)),B=pk_saturate(pk_words(T,p)));
      my(qr=pk_index(Q),tr=pk_index(T));
      foreach(chosen,c,
        my(k=c-offset-1,i=1+(k\cb),j=1+(k%cb));
        listput(result,vector(1024,w,A[qr[w],i]*B[tr[w],j])~)));
    offset+=count);
  matconcat(Vec(result))
};
pk_verify(p,expected) = {
  my(S=pk_columns(p,2),counts=List(),suffix=List());
  for(r=2,4,
    if(r>2,S=matconcat([S,pk_columns(p,r)]));
    listput(counts,matsize(S)[2]);
    listput(suffix,pk_valuations(S,p)));
  pk_need(Vec(suffix)==expected,"unexpected elementary divisors");
  print([p,Vec(counts),Vec(suffix)]);
  if(p==3,
    my(ev=vector(16,i,64*(i-1)+1));
    my(B=pk_basis_products(p,1,[1,2,3,4,5,6,7,8,9,10,12,13,31,85,99,113]));
    my(u=pk_basis_products(p,2,[611])[,1]);
    my(E=vecextract(B,ev,[1..16]), coeff=E^(-1)*vecextract(u,ev));
    my(den=denominator(coeff), v=den*(u-B*coeff));
    pk_need(valuation(matdet(E),3)==0 && den%3!=0,"evaluation basis is not a ternary unit basis");
    pk_need(denominator(v)==1 && vecextract(v,ev)==0,"failed exact vanishing");
    pk_need(matrank(Mod(matconcat([S,v]),3))==26,"failed ternary repair");
    print(["ternary cancellation",den,26]));
};
iferr(pk_verify(2,[[1,1,1,2],[],[]]);pk_verify(3,[[1,1,1,2],[1,1],[1]]),err,print(err);quit(1));
quit;
