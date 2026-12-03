\\ Order of the multilinear Hodge lattice modulo products on complementary
\\ proper supports, for the products of the unbounded-order corollary:
\\ rays x_i=(1,i-1), z_i=(0,1), depths d_i=i(T+1)+e.  Expected order
\\ p^(d_1-a) with a=floor(log_p(2m-1)).  Run from this directory using
\\ PARI/GP 2.17.3.
require(ok,msg)=if(!ok,error(msg));
det2(a,b)=a[1]*b[2]-a[2]*b[1];
matchings(s)={
  my(n=#s,res=List());
  if(n==0,return([[]]));
  for(i=2,n,my(rest=vecextract(s,setminus([2..n],[i])));
    foreach(matchings(rest),M,listput(res,concat([[s[1],s[i]]],M))));
  Vec(res)
};
word_vectors(Ls,r)=vector(#Ls,j,Ls[j][,1+bittest(r,j-1)]);
matching_matrix(Ls)={
  my(n=#Ls,M=matchings([1..n]));
  matrix(2^n,#M,r,c,my(w=word_vectors(Ls,r-1));prod(t=1,#M[c],det2(w[M[c][t][1]],w[M[c][t][2]])))
};
hodge_basis(Ls)=matrixqz(matching_matrix(Ls),-2);
\\ Bit j-1 of a word of the full set restricted to the positions in idx.
restrict_word(r,idx)=sum(i=1,#idx,bittest(r,idx[i]-1)*2^(i-1));
\\ Products h_A(w|A) h_B(w|B) for bases of H(A) and H(B), B the complement.
products(Ls,A)={
  my(n=#Ls,B=setminus([1..n],A),HA=hodge_basis(vecextract(Ls,A)),HB=hodge_basis(vecextract(Ls,B)),out=List());
  for(a=1,#HA,for(b=1,#HB,
    listput(out,vector(2^n,r,HA[1+restrict_word(r-1,A),a]*HB[1+restrict_word(r-1,B),b])~)));
  out
};
\\ Smith factors of H(S) modulo the span of products on complementary proper
\\ supports; supports containing slot 1 list each split once.
proper_quotient(Ls)={
  my(n=#Ls,H=hodge_basis(Ls),gens=List());
  forsubset(n-1,T,my(A=concat([1],vector(#T,i,T[i]+1)));
    if(#A%2==0 && #A<n,foreach(products(Ls,A),v,listput(gens,v))));
  select(x->x!=1,matsnf(matinverseimage(H,matconcat(Vec(gens)))))
};
family(p,m,e)={
  my(n=2*m,T=sum(j=1,n-1,valuation(j!,p)),a=logint(n-1,p));
  my(d=vector(n,i,i*(T+1)+e),Ls=vector(n,i,[1,0;i-1,p^d[i]]));
  my(q=proper_quotient(Ls));
  require(q==[p^(d[1]-a)],Str("Exact order p=",p," m=",m," e=",e));
  [p,m,e,T,a,d[1]-a]
};
run()={
  my(rows=List());
  foreach([2,3,5,7],p,foreach([0,1,2],e,listput(rows,family(p,2,e))));
  foreach([2,3,5,7],p,foreach([0,1],e,listput(rows,family(p,3,e))));
  foreach([3,5,7],p,listput(rows,family(p,4,0)));
  print("{\"columns\":[\"p\",\"m\",\"e\",\"T\",\"a\",\"exponent\"],\"rows\":",Vec(rows),"}");
};
iferr(run(),failure,print(failure);quit(1));
