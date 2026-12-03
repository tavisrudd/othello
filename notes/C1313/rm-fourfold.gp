\\ C1313: an abelian fourfold with real multiplication by a totally real quartic order and
\\ Hodge group the restriction of scalars of SL_2. The lattice H^1 is O_F + O_F; the integral
\\ Hodge classes are the saturated kernel of the derivations of sl_2(O_F) on the exterior powers.
\\ Run from the Othello root with C1313_LIBRARY=1 (the generator supplies wedge and require).
read("notes/C1313/trace-ideal.gp");
subsetsOf(d) = { my(L=List()); forsubset([8,d],S,listput(L,sum(i=1,d,1<<(S[i]-1)))); Vec(L) };
\\ matrix of the derivation induced by the 8 x 8 integer matrix X on the d-th exterior power
derivation(X,masks,index) = {
  my(M=matrix(#masks,#masks));
  for(c=1,#masks,
    my(mask=masks[c]);
    for(j=0,7, if(bittest(mask,j),
      my(rest=mask-(1<<j));
      for(i=0,7, if(X[i+1,j+1] && !bittest(rest,i),
        \\ replace e_j by e_i in place: sign from moving across the elements strictly between
        my(lo=min(i,j), hi=max(i,j), between=if(i==j,0,hammingweight(bitand(rest,(1<<hi)-(1<<(lo+1))))));
        M[mapget(index,rest+(1<<i)),c]+=X[i+1,j+1]*(-1)^between)))));
  M
};
hodgeLattice(ders,d) = {
  my(masks=subsetsOf(d), index=Map());
  for(c=1,#masks, mapput(index,masks[c],c));
  [matkerint(matconcat(vector(#ders,h,derivation(ders[h],masks,index))~)), masks, index]
};
toForm(v,masks) = select(t->t[2]!=0, vector(#masks,c,[masks[c],v[c]]));
toVector(form,index,size) = { my(v=vector(size)~); foreach(form,t, v[mapget(index,t[1])]=t[2]); v };
divided(form,k) = {
  my(power=form); for(i=2,k, power=wedge(power,form));
  foreach(power,t, require(t[2]%k!==0, "divided power is integral"));
  apply(t->[t[1],t[2]/k!],power)
};
\\ index of the span of the given forms in the saturated lattice of rank r (0 if the rank is smaller)
spanIndex(forms,index,size,r) = {
  my(S=select(v->v!=0,matsnf(matconcat(apply(f->toVector(f,index,size),forms)))));
  if(#S<r, 0, abs(vecprod(S)))
};
monomials(n,total) = { my(L=List()); forvec(c=vector(n,i,[0,total]), if(vecsum(c)==total, listput(L,c))); Vec(L) };
runQuartic(pol) = {
  my(F=nfinit(pol), A=vector(4,h,matconcat(vector(4,j,nfeltmul(F,matid(4)[,h],matid(4)[,j])))), zero=matrix(4,4));
  require(F.r2==0, "totally real quartic expected");
  my(ders=concat(vector(4,h,[matconcat([zero,A[h];zero,zero]),matconcat([zero,zero;A[h],zero]),matconcat([A[h],zero;zero,-A[h]])])));
  my(H=vector(4,k,hodgeLattice(ders,2*k)));
  for(k=1,4, require(matsize(H[k][1])[2]==binomial(4,k), "rank of the Hodge lattice"));
  my(D=vector(4,h,toForm(H[1][1][,h],H[1][2])), out=List());
  for(k=2,4,
    my(index=H[k][3], size=#H[k][2], r=binomial(4,k), products=List(), pd=List(), pure=List());
    foreach(monomials(4,k),c,
      my(plain=0, div=0);
      for(i=1,4, for(j=1,c[i], plain=if(plain===0,D[i],wedge(plain,D[i]))));
      for(i=1,4, if(c[i], my(g=divided(D[i],c[i])); div=if(div===0,g,wedge(div,g))));
      listput(products,plain); listput(pd,div));
    forvec(c=vector(4,i,[0,k]), if(vecsum(c),
      my(form=List()); for(i=1,4, foreach(D[i],t, listput(form,[t[1],c[i]*t[2]])));
      my(M=Map(), old); foreach(form,t, mapput(M,t[1],t[2]+if(mapisdefined(M,t[1],&old),old,0)));
      my(pairs=Mat(M));
      listput(pure,divided(select(t->t[2]!=0,vector(matsize(pairs)[1],i,[pairs[i,1],pairs[i,2]])),k))));
    listput(out,[2*k, spanIndex(Vec(products),index,size,r), spanIndex(concat(Vec(products),Vec(pure)),index,size,r),
      spanIndex(Vec(pd),index,size,r)]));
  my(ram(p)=vecsort(apply(P->[P.e,P.f],idealprimedec(F,p))));
  print1("{\"real_field\":\"",pol,"\",\"disc\":",F.disc,",\"ramification_at_2\":",ram(2),",\"ramification_at_3\":",ram(3),",\"degrees\":[");
  for(i=1,#out, print1(if(i>1,",",""),"{\"degree\":",out[i][1],",\"index_products\":",out[i][2],
    ",\"index_products_and_pure_divided_powers\":",out[i][3],",\"index_divided_power_monomials\":",out[i][4],"}"));
  print1("]}")
};
{
my(list=[x^4-x^3-3*x^2+x+1, x^4-x^3-4*x^2+4*x+1, x^4-4*x^2+2, x^4-5*x^2+5, x^4-9*x^2+3*x+3, x^4-2*x^3-3*x^2+4*x+1]);
print1("{\"schema\":1,\"fourfolds\":[");
for(i=1,#list, print1(if(i>1,",\n","")); runQuartic(list[i]));
print("]}");
}
