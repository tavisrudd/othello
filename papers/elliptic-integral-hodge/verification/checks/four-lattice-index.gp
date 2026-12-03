\\ Index of products of primitive brackets in the invariant lattice, against the
\\ distance formula of the four-lattice proposition and the pruning lemma.
\\ Run from this directory using PARI/GP 2.17.3.  A lattice is a 2x2 integer
\\ matrix whose columns are a basis in (e,f); forms are evaluated at words.
require(ok,msg)=if(!ok,error(msg));
setrand(1);
det2(a,b)=a[1]*b[2]-a[2]*b[1];
val(x,p)=if(x==0,10^9,valuation(x,p));
dist(A,B,p)={my(X=A^-1*B);val(matdet(X),p)-2*vecmin(vector(4,k,val(X[(k-1)\2+1,(k-1)%2+1],p)))};
matchings(s)={
  my(n=#s,res=List());
  if(n==0,return([[]]));
  for(i=2,n,my(rest=vecextract(s,setminus([2..n],[i])));
    foreach(matchings(rest),M,listput(res,concat([[s[1],s[i]]],M))));
  Vec(res)
};
word_vectors(Ls,r)=vector(#Ls,j,Ls[j][,1+bittest(r,j-1)]);
\\ Columns: the matching forms; rows: their values at the 2^n words.
matching_matrix(Ls)={
  my(n=#Ls,M=matchings([1..n]));
  matrix(2^n,#M,r,c,my(w=word_vectors(Ls,r-1));prod(t=1,#M[c],det2(w[M[c][t][1]],w[M[c][t][2]])))
};
\\ H: integral points of the rational span; P: matching columns made primitive.
hodge_basis(Ls)=matrixqz(matching_matrix(Ls),-2);
divisor_span(Ls)={my(V=matching_matrix(Ls));matrix(#V[,1],#V,r,c,V[r,c]/content(V[,c]))};
quotient(H,G)=select(x->x!=1,matsnf(matinverseimage(H,G)));
pendants(Ls,p)={
  my(n=#Ls,D=matrix(n,n,i,j,dist(Ls[i],Ls[j],p)));
  vector(n,i,my(m=10^9);
    for(j=1,n,for(k=j+1,n,if(j!=i&&k!=i,m=min(m,(D[i,j]+D[i,k]-D[j,k])/2))));m)
};
\\ A random vertex: a walk of random length from the standard lattice.
random_lattice(p,maxlen)={
  my(B=matid(2));
  for(s=1,random(maxlen+1),my(k=random(p+1));
    B=B*if(k==p,[p,0;0,1],[1,0;k,p]));
  B
};
four_index(Ls,p)={
  my(rho=vecmin(pendants(Ls,p)),q=quotient(hodge_basis(Ls),divisor_span(Ls)));
  require(q==if(rho,[p^rho],[]),Str("Four-lattice index ",Ls));
  rho
};
run()={
  my(named=List(),hist=vector(3,i,vector(4)));
  \\ The trivalent example at two and the four quotients of order three.
  my(tri=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]]);
  my(rst=[[1,0;0,3],[1,0;1,3],[1,0;2,3],[0,3;1,0]]);
  listput(named,four_index(tri,2));listput(named,four_index(rst,3));
  \\ The ternary star of the four-type check: depths 2,3,4,5 on four edges.
  my(star=vector(4,i,my(k=[0,1,2,-1][i],d=[2,3,4,5][i]);if(k<0,[3^d,0;0,1],[1,0;k,3^d])));
  listput(named,four_index(star,3));
  my(primes=[2,3,5],trials=1000);
  for(t=1,#primes,my(p=primes[t]);
    for(s=1,trials,my(Ls=vector(4,i,random_lattice(p,6)),rho=four_index(Ls,p));
      hist[t][min(rho,3)+1]++));
  \\ Pruning by-product: all six slots leaves at distance at least r from the
  \\ hull of the others; at least C_3-1=4 Smith factors divisible by p^r.
  my(leafy=0,p=5);
  for(s=1,1000,my(Ls=vector(6,i,random_lattice(p,4)),pend=pendants(Ls,p),r=vecmin(pend));
    if(r>0,leafy++;
      my(q=quotient(hodge_basis(Ls),divisor_span(Ls)));
      require(#select(x->x%(p^r)==0,q)>=4,Str("Pruning bound ",Ls))));
  my(stars=vector(2,r,my(Ls=vector(6,i,if(i==6,[p^r,0;0,1],[1,0;i-1,p^r])));
    quotient(hodge_basis(Ls),divisor_span(Ls))));
  print("{\"named_exponents\":",Vec(named),",\"random_quartets_per_prime\":",trials,
    ",\"exponent_histogram_0_1_2_3plus\":{\"2\":",hist[1],",\"3\":",hist[2],",\"5\":",hist[3],
    "},\"all_leaf_random_sextets_at_5\":",leafy,",\"six_branch_star_at_5_smith\":",stars,"}");
};
iferr(run(),failure,print(failure);quit(1));
