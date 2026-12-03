\\ divisor products on powers of a threefold with multiplication by a sextic CM order.
\\ The lattice H^1 is the regular module of the maximal order; the Hodge group is the
\\ norm-one torus, whose Lie algebra is the purely imaginary part of the field.
require(ok, message) = if(!ok, error(message));

\\ ---- exterior algebra on bit masks; a form is a vector of [mask, coefficient] ----
wedgeSign(a,b) = {
  my(s=0, j=0, t=b);
  while(t, if(t%2, s+=hammingweight(a>>(j+1))); t>>=1; j++);
  if(s%2,-1,1)
};
wedge(X,Y) = {
  my(M=Map(), old);
  foreach(X,u, foreach(Y,v,
    if(!bitand(u[1],v[1]),
      my(key=bitor(u[1],v[1]), value=u[2]*v[2]*wedgeSign(u[1],v[1]));
      if(mapisdefined(M,key,&old), value+=old);
      mapput(M,key,value))));
  my(pairs=Mat(M));
  if(!#pairs, return([]));
  select(v->v[2]!=0, vector(matsize(pairs)[1],i,[pairs[i,1],pairs[i,2]]))
};

\\ ---- the field: derivations, real subfield, number-field side of the prediction ----
complexConjugation(K, pol) = {
  my(realfields=select(f->nfinit(f[1]).r1==3,nfsubfields(pol,3)));
  require(K.r1==0 && #realfields==1, "expected a unique totally real cubic subfield");
  my(embedding=Mod(realfields[1][2],pol), bars=List());
  foreach(nfgaloisconj(K), s,
    if(lift(s)!=x && nfgaloisapply(K,s,embedding)==embedding, listput(bars,s)));
  require(#bars==1, "expected exactly one nonidentity automorphism fixing the real subfield");
  bars[1]
};
fieldData(pol) = {
  my(K=nfinit(pol), bar=complexConjugation(K,pol));
  my(C=matconcat(vector(6,j,nfalgtobasis(K,nfgaloisapply(K,bar,nfbasistoalg(K,matid(6)[,j]))))));
  my(minus=matkerint(C+matid(6)));
  require(matsize(minus)==[6,3], "imaginary part has rank three");
  my(Z=vector(3,h,matconcat(vector(6,j,nfeltmul(K,minus[,h],matid(6)[,j])))));
  my(Fpol=polredbest(nfsubfields(pol,3)[1][1]), F=nfinit(Fpol));
  require(F.r1==3 && K.r1==0, "not a sextic CM field");
  my(W=vector(6,h,matconcat(vector(6,j,nfeltmul(K,matid(6)[,h],matid(6)[,j])))));
  [Z, F, #nfsubfields(pol,2), W]
};
ramification(F,p) = vecsort(apply(P->P.e, idealprimedec(F,p)));
\\ T = polarization of 6*Norm; m = polarization of the adjugate a -> Norm(a)/a.
formSide(F) = {
  my(tr(a)=nfelttrace(F,a), e=matid(3), content=0, cols=List());
  for(i=1,3, for(j=i,3,
    my(a=e[,i], b=e[,j], ab=nfeltmul(F,a,b));
    listput(cols, 2*ab-tr(a)*b-tr(b)*a+(tr(a)*tr(b)-tr(ab))*nfalgtobasis(F,1));
    for(k=j,3,
      my(c=e[,k]);
      content=gcd(content, tr(a)*tr(b)*tr(c)-tr(a)*tr(nfeltmul(F,b,c))-tr(b)*tr(nfeltmul(F,a,c))
        -tr(c)*tr(ab)+2*tr(nfeltmul(F,ab,c))))));
  [abs(matdet(mathnf(matconcat(Vec(cols))))), content]
};
predicted(F) = {
  my(two=ramification(F,2), three=ramification(F,3));
  [if(vecmax(two)>1,2,1), if(vecmax(two)>1,2,1)*if(three==[3],3,1)]
};

\\ ---- invariant degree-two classes on a pair of factors ----
pairLattices(Z) = {
  my(swap=matrix(36,36,r,c,(r-1)\6==(c-1)%6 && (r-1)%6==(c-1)\6));
  my(D=matconcat(vector(3,h,matrix(36,36,r,c,
    if((r-1)%6==(c-1)%6,Z[h][1+(r-1)\6,1+(c-1)\6])+if((r-1)\6==(c-1)\6,Z[h][1+(r-1)%6,1+(c-1)%6])))~));
  my(cross=matkerint(D), self=matkerint(matconcat([D;swap+matid(36)])));
  require(matsize(cross)==[36,6] && matsize(self)==[36,3], "ranks of the pair lattices");
  [self, cross]
};
divisorList(lattices,n) = {
  my(answer=List());
  for(f=0,n-1, for(g=f,n-1,
    my(B=lattices[if(f==g,1,2)], degree=vector(n,i,(i==f+1)+(i==g+1)));
    for(h=1,matsize(B)[2],
      my(form=List());
      for(i=1,6, for(j=if(f==g,i+1,1),6,
        if(B[6*(i-1)+j,h], listput(form,[bitor(1<<(6*f+i-1),1<<(6*g+j-1)),B[6*(i-1)+j,h]]))));
      listput(answer,[Vec(form),degree]))));
  Vec(answer)
};

\\ ---- one Kunneth profile: Smith factors of all divisor products in the block ----
hodgeRank(profile) = {
  my(slot=prod(i=1,3,(1+'y*'t^(16^(i-1)))*('t^(16^(i-1))+'y)), total=1);
  foreach(profile,d, total*=polcoef(slot,d,'y));
  polcoef(total,273*#profile,'t)
};
columns=List();
products(L,profile,k,start,form,degree,left) = {
  if(!left, if(degree==profile, listput(columns,form)); return);
  for(h=start,#L,
    my(next=degree+L[h][2]);
    if(vecmin(profile-next)>=0, products(L,profile,k,h,if(left==k,L[h][1],wedge(form,L[h][1])),next,left-1)))
};
\\ Middle Kunneth component of the graph of multiplication by alpha on A x A, up to one global
\\ sign: the sum over triples I of sign(I) (third exterior power of alpha)(e_{complement of I}) tensor e_I.
\\ The class is cubic in alpha, so its values at exponent vectors of total degree at most three span.
graphForms(W) = {
  my(triples=List(), answer=List());
  forsubset([6,3],I,listput(triples,Vec(I)));
  forvec(c=vector(6,i,[0,3]), if(vecsum(c)<=3 && vecsum(c)>0,
    my(M=sum(i=1,6,c[i]*W[i]), form=List());
    foreach(triples,I,
      my(J=setminus([1..6],I), sign=wedgeSign(sum(i=1,3,1<<(J[i]-1)),sum(i=1,3,1<<(I[i]-1))));
      foreach(triples,R,
        my(minor=matdet(matrix(3,3,a,b,M[R[a],J[b]])));
        if(minor, listput(form,[bitor(sum(i=1,3,1<<(R[i]-1)),sum(i=1,3,1<<(5+I[i]))),sign*minor]))));
    listput(answer,Vec(form))));
  Vec(answer)
};
\\ Return pivot indices among the original rows and columns. Keeping a basis
\\ between batches preserves the rank and lets a full-rank minor end the scan.
pivotsAt(M,p,target,rowOrder,columnOrder) = {
  my(rows=[],cols=[]);
  forstep(i=1,#rowOrder,192,
    my(candidates=concat(rows,Vec(rowOrder[i..min(i+191,#rowOrder)])));
    my(piv=matindexrank(Mod(vecextract(M,candidates,columnOrder),p)));
    rows=vecextract(candidates,piv[1]);
    cols=vecextract(columnOrder,piv[2]);
    if(#rows==target,break));
  [rows,cols]
};
shuffledIndices(n) = {
  my(indices=[1..n]);
  forstep(i=n,2,-1,
    my(j=1+random(i), value=indices[i]);
    indices[i]=indices[j]; indices[j]=value);
  indices
};
\\ The gcd of any collection of nonzero maximal minors bounds the index.
\\ Additional minors only reduce the work of factoring that bound.
minorBound(M,target,rows,cols) = {
  my(bound=0);
  for(trial=1,8,
    my(P=pivotsAt(M,65521,target,rows,cols));
    require(#P[1]==target,"maximal minor reaches the rational target rank");
    bound=gcd(bound,abs(matdet(vecextract(M,P[1],P[2]))));
    my(rest=bound);
    forprime(p=2,200,rest/=p^valuation(rest,p));
    if(rest<2^32,break);
    rows=shuffledIndices(#rows); cols=shuffledIndices(#cols));
  bound
};
\\ After removing a p-unit pivot block B, the remaining Smith factors have
\\ valuation one exactly when its Schur complement divided by p has full
\\ residual rank modulo p. One Newton step lifts the inverse of B modulo p^2.
checkFirstPowers(M,p,P,loss,cols) = {
  my(s=#P[1], B=vecextract(M,P[1],P[2]), R=vecextract(M,P[1],cols));
  my(T=lift(Mod(B,p)^-1), X=lift(Mod((2*matid(s)-T*B)*T,p^2)*Mod(R,p^2)));
  my(n=matsize(M)[1], basis=matrix(0,#cols));
  forstep(i=1,n,40,
    my(block=vecextract(M,[i..min(i+39,n)],cols));
    my(residual=block-vecextract(block,[1..matsize(block)[1]],P[2])*X);
    require(content(residual)%p==0,"Schur complement is divisible by the prime");
    basis=lift(matimage(matconcat([basis;Mod(residual/p,p)])~))~;
    if(matsize(basis)[1]==loss,return(1)));
  error("remaining Smith factors require higher prime powers")
};
fourFactorSmith(M,target) = {
  my(rows=[1..matsize(M)[1]],cols=[1..matsize(M)[2]]);
  my(bound=minorBound(M,target,rows,cols), rest=bound, primes=List());
  forprime(p=2,200,
    if(rest%p==0,listput(primes,p); rest/=p^valuation(rest,p)));
  require(rest<2^36,"cofactor of the minor bound exceeds the trial limit");
  primes=concat(Vec(primes),Vec(factor(rest)[,1]));
  my(smith=vector(target,i,1));
  foreach(primes,p,
    my(P=pivotsAt(M,p,target,rows,cols), s=#P[1], loss=target-s);
    if(loss,
      if(valuation(bound,p)>loss,checkFirstPowers(M,p,P,loss,cols));
      for(i=s+1,target,smith[i]*=p)));
  smith
};
profileSmith(lattices,profile,extra=[]) = {
  my(n=#profile, k=vecsum(profile)/2, L=divisorList(lattices,n));
  columns=List();
  products(L,profile,k,1,[],vector(n),k);
  my(rows=Map(), count=0, r);
  foreach(columns,form, foreach(form,term, if(!mapisdefined(rows,term[1]), count++; mapput(rows,term[1],count))));
  my(M=matrix(count,#columns));
  for(c=1,#columns, foreach(columns[c],term, M[mapget(rows,term[1]),c]=term[2]));
  my(expected=hodgeRank(profile), enlarged=[]);
  my(smith=if(n==4 && k==3,fourFactorSmith(M,expected),select(v->v!=0,matsnf(M))));
  require(#smith==expected, "divisor products must attain the rational Hodge rank");
  if(#extra,
    my(E=matrix(count,#extra,r,c,0));
    for(c=1,#extra, foreach(extra[c],term,
      require(mapisdefined(rows,term[1]), "graph class outside the support of divisor products");
      E[mapget(rows,term[1]),c]=term[2]));
    enlarged=select(v->v!=0,matsnf(matconcat([M,E])));
    require(#enlarged==expected, "graph classes must lie in the rational Hodge space"));
  [k, #columns, expected, vecsort(select(v->v!=1,smith)), vecsort(select(v->v!=1,enlarged))]
};

profiles = [[4],[3,1],[2,2],[2,1,1],[1,1,1,1],[6],[5,1],[4,2],[3,3]];
profiles=concat(profiles,[[4,1,1],[3,2,1],[2,2,2]]);
if(getenv("CM_DIVISOR_FOUR_FACTOR")=="1", profiles=[[3,1,1,1],[2,2,1,1]]);
runField(label,pol) = {
  my(data=fieldData(pol), F=data[2], lattices=pairLattices(data[1]));
  my(numberSide=formSide(F), guess=predicted(F));
  print1("{\"label\":\"",label,"\",\"sextic\":\"",pol,"\",\"real_cubic\":\"",F.pol,"\",\"real_disc\":",F.disc,
    ",\"ramification_at_2\":",ramification(F,2),",\"ramification_at_3\":",ramification(F,3),
    ",\"imaginary_quadratic_subfields\":",data[3],
    ",\"predicted_index_h4_h6\":",guess,",\"number_field_index_h4_h6\":",numberSide,",\"profiles\":[");
  for(i=1,#profiles,
    my(result=profileSmith(lattices,profiles[i],if(profiles[i]==[3,3],graphForms(data[4]),[])));
    if(profiles[i]==[4], require(vecprod(result[4])==numberSide[1], "H^4 index against the adjugate lattice"));
    if(profiles[i]==[6], require(vecprod(result[4])==numberSide[2], "H^6 index against the form content"));
    print1(if(i>1,",",""),"{\"profile\":",profiles[i],",\"codim\":",result[1],",\"products\":",result[2],
      ",\"rank\":",result[3],",\"nonunit_smith\":",result[4],
      if(profiles[i]==[3,3],Str(",\"nonunit_smith_with_graphs\":",result[5]),""),"}"));
  print1("]}")
};
fields = {[
  ["zeta7", polcyclo(7)],
  ["zeta9", polcyclo(9)],
  ["disc148-i", polcompositum(x^3-x^2-3*x+1,x^2+1)[1]],
  ["disc148-sqrt-3", polcompositum(x^3-x^2-3*x+1,x^2+3)[1]],
  ["disc148-sqrt-7", polcompositum(x^3-x^2-3*x+1,x^2+7)[1]],
  ["disc568-i", polcompositum(x^3-x^2-6*x-2,x^2+1)[1]],
  ["disc568-sqrt-7", polcompositum(x^3-x^2-6*x-2,x^2+7)[1]],
  ["disc81-i", polcompositum(x^3-3*x+1,x^2+1)[1]],
  ["disc621-i", polcompositum(x^3-6*x-3,x^2+1)[1]],
  ["disc756-sqrt-7", polcompositum(x^3-6*x+2,x^2+7)[1]],
  ["disc1944-sqrt-7", polcompositum(x^3-9*x-6,x^2+7)[1]],
  ["disc1300-sqrt-3", polcompositum(x^3-10*x-10,x^2+3)[1]],
  ["disc321-i", polcompositum(x^3-x^2-4*x+1,x^2+1)[1]],
  ["zeta7plus-nonabelian", x^6+8*x^4+19*x^2+13]
]};
\\ Content of a polarized norm from the integer multiplication matrices.
polarizedContent(multiplication) = {
  my(g=#multiplication, t=vector(g,i,eval(Str("normvar",i))));
  my(N=matdet(sum(i=1,g,t[i]*multiplication[i])), content=0);
  forvec(m=vector(g,i,[0,g]),
    if(vecsum(m)!=g,next);
    my(coefficient=N);
    for(i=1,g, coefficient=polcoef(coefficient,m[i],t[i]));
    require(type(coefficient)=="t_INT","norm coefficient must be integral");
    content=gcd(content,coefficient*prod(i=1,g,m[i]!)));
  abs(content)
};
permanentContent(pol) = {
  my(F=nfinit(pol), g=poldegree(pol), I=matid(g));
  require(F.r2==0, "totally real field expected");
  my(multiplication=vector(g,k,
    matconcat(vector(g,j,nfalgtobasis(F,nfeltmul(F,I[,k],I[,j]))))));
  my(content=polarizedContent(multiplication));
  my(guess=1);
  foreach(factor(F.disc)[,1],p, foreach(idealprimedec(F,p),P, guess*=p^(P.f*valuation(P.e!,p))));
  Str("{\"real_field\":\"",pol,"\",\"disc\":",F.disc,",\"content\":",content,",\"ramification_factorial_product\":",guess,"}")
};
quartics = {[x^4-x^3-3*x^2+x+1, x^4-x^3-4*x^2+4*x+1, x^4-5*x^2+5, x^4-4*x^2+2, x^4-4*x^2+1,
  x^4-2*x^3-3*x^2+4*x+1, x^4-9*x^2+3*x+3, x^4-6*x^2+6, x^4-12*x^2+18]};
\\ Index in the real cubic order of the span of all adjugates a -> Norm(a)/a (divided squares of divisors).
adjugateIndex(pol) = {
  my(F=nfinit(polredbest(nfsubfields(pol,3)[1][1])), tr(a)=nfelttrace(F,a), e=matid(3), cols=List());
  for(i=1,3,
    my(a=e[,i], aa=nfeltmul(F,a,a));
    listput(cols, aa-tr(a)*a+((tr(a)^2-tr(aa))/2)*nfalgtobasis(F,1));
    for(j=i+1,3,
      my(b=e[,j], ab=nfeltmul(F,a,b));
      listput(cols, 2*ab-tr(a)*b-tr(b)*a+(tr(a)*tr(b)-tr(ab))*nfalgtobasis(F,1))));
  abs(matdet(mathnf(matconcat(Vec(cols)))))
};
\\ With CM_DIVISOR_LIBRARY=1 the file only defines its functions (used by closeout.gp).
main() = {
  my(only=getenv("CM_DIVISOR_ONLY"), first=1);
  print1("{\"schema\":1,\"fields\":[");
  foreach(fields,f, if(!only || only==f[1], print1(if(first,"",",\n")); first=0; runField(f[1],f[2])));
  if(getenv("CM_DIVISOR_FOUR_FACTOR")=="1", print("]}"); quit);
  print1("],\n\"adjugate_span_index\":",vector(#fields,i,adjugateIndex(fields[i][2])));
  print1(",\n\"quartic_permanent_content\":[");
  for(i=1,#quartics, print1(if(i>1,",",""),permanentContent(quartics[i])));
  print("]}")
};
if(getenv("CM_DIVISOR_LIBRARY")!="1", main());
