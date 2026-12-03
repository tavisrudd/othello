\\ Rational equation of the six-axis twist; run with PARI/GP 2.17.3.
must(ok,reason)=if(!ok,error(reason));
triples=concat(vector(4,i,concat(vector(5-i,j,vector(6-i-j,k,[i,i+j,i+j+k])))));
compound(m)=matrix(20,20,i,j,matdet(vecextract(m,triples[i],triples[j])));
initial_form(m,pr)=trace(m^3)+3*trace(pr*compound(m));
cubic_coefficient(i,j,k,b,pr)={
  my(a=b[i],d=b[j],c=b[k]);
  if(i==k,return(initial_form(a,pr)));
  if(i==j,return((initial_form(a+c,pr)-initial_form(a-c,pr))/2-initial_form(c,pr)));
  if(j==k,return((initial_form(c+a,pr)-initial_form(c-a,pr))/2-initial_form(a,pr)));
  return(initial_form(a+d+c,pr)-initial_form(a+d,pr)-initial_form(a+c,pr)-initial_form(d+c,pr)+initial_form(a,pr)+initial_form(d,pr)+initial_form(c,pr));
};
monomials(n,d)=if(n==1,[d],concat(vector(d+1,k,apply(a->a+(k-1)*8^(n-1),monomials(n-1,d+1-k)))));
jacobian_rank(c,words,p)={
  my(low=monomials(5,4),high=Set(monomials(5,6)),map=matrix(#high,5*#low));
  for(k=1,#words,my(word=words[k],code=sum(j=1,3,8^(word[j]-1)));
    for(j=1,3,my(slot=word[j]);
      for(l=1,#low,map[setsearch(high,low[l]+code-8^(slot-1)),(slot-1)*#low+l]+=c[k])));
  return(matrank(Mod(map,p)));
};
twist(nonsplit)={
  my(f=if(nonsplit,x^6-x^5-10*x^4+30*x^3-31*x^2+7*x+9,x^6-2*x^5+3*x^4-4*x^2+4*x-3),g=polgalois(f));
  must(polisirreducible(f) && g[1]==if(nonsplit,120,60) && g[4]==if(nonsplit,"L(6):2 = PGL(2,5) = S_5(6)","L(6) = PSL(2,5) = A_5(6)"),"Sextic axis group");
  my(curve=ellinit([0,0,0,-189,-999]),apes=[ellap(curve,5),ellap(curve,7)]);
  must(apes==[-3,-1],"Ordinary traces");
  my(m=matcompanion(f),id=matid(6),h=(compound(id+m)-compound(id-m))/2-compound(m));
  my(disc=2869,sign_root=Mod(y,y^2-disc),fs,q);
  if(nonsplit,
    must(core(poldisc(f))==disc && valuation((disc+27)*(disc+243)^3/disc^3,19)==-3,"Sign field and non-CM elliptic axis");
    fs=nffactor(y^2-disc,charpoly(h))[,1],
    fs=factor(charpoly(h))[,1]);
  must(#fs==2 && poldegree(fs[1])==10 && poldegree(fs[2])==10,"Two orbits of triples");
  if(cmp(Vec(fs[1]),Vec(fs[2]))>0,fs=Vecrev(Vec(fs)));
  q=lift(Mod(fs[2],fs[1])^-1)*fs[2];
  my(pr=subst(q,x,h));
  must(pr^2==pr && trace(pr)==10,"Rational triple-orbit projector");
  if(nonsplit,
    pr=apply(a->lift(a),(2*pr-matid(20))/sign_root);
    must(vecmax(vector(400,i,poldegree(pr[1+(i-1)%20,1+(i-1)\20],y)))<=0,"Rational descended weights");
    pr=apply(a->polcoef(a,0,y),pr));
  my(b=vector(5,i,6*m^i-trace(m^i)*id),coeffs=List(),words=List());
  for(i=1,5,for(j=i,5,for(k=j,5,listput(words,[i,j,k]);listput(coeffs,cubic_coefficient(i,j,k,b,pr)))));
  my(c=Vec(coeffs),scale=content(c));c=c/scale;
  must(denominator(c)==1 && content(c)==1,"Primitive integral equation");
  \\ Independent check on all coefficients: split the field modulo a prime and sum triples directly.
  my(p=2,rr,marks);
  until(#rr==6 && poldisc(f)%p && poldisc(charpoly(h))%p && numerator(scale)%p && denominator(scale)%p,
    p=nextprime(p+1);rr=polrootsmod(f,p));
  my(root=if(nonsplit,sqrt(Mod(disc,p)),0),orbit=if(nonsplit,subst(liftall(fs[1]),y,root),fs[1]));
  marks=select(v->subst(orbit,x,sum(j=1,3,rr[v[j]]))==0,triples);
  must(#marks==10,"Reduction of chosen orbit");
  my(variables=vector(5,j,varhigher(Str("u",j))),val=vector(6,k,sum(i=1,5,variables[i]*(6*rr[k]^i-trace(m^i)))));
  my(trace_cubic=sum(k=1,6,val[k]^3),orbit_sum=sum(k=1,10,prod(j=1,3,val[marks[k][j]])));
  my(direct=trace_cubic+if(nonsplit,(6*orbit_sum-trace_cubic)/root,3*orbit_sum));
  my(expanded=sum(k=1,35,c[k]*prod(j=1,3,variables[words[k][j]])));
  must(direct==scale*expanded+Mod(0,p),"Direct split-prime polynomial identity");
  my(jrank=jacobian_rank(c,words,p));
  must(jrank==210,"Full Jacobian ideal in degree six");
  if(nonsplit,
    print("{\"axis_polynomial\":",Vec(f),",\"sign_radicand\":",disc,",\"twice_orbit_coefficients_in_1_sqrt_d\":",vector(11,i,my(a=2*lift(Vec(fs[1])[i]));[polcoef(a,0,y),polcoef(a,1,y)]),",\"equation_scale_numerator_denominator\":[",numerator(scale),",",denominator(scale),"],\"primitive_cubic_coefficients\":",c,",\"independent_split_prime\":",p,",\"jacobian_rank_degree_six\":",jrank,"}");return());
  print("{\"jacobian_rank_degree_six\":",jrank,",\"axis_polynomial\":",Vec(f),",\"axis_discriminant\":",poldisc(f),",\"ordinary_traces_5_7\":",apes,",\"triple_orbit_polynomial\":",Vec(fs[1]),",\"equation_scale\":",scale,",\"primitive_cubic_coefficients\":",c,",\"independent_split_prime\":",p,"}");
};
twist(getenv("C1311_NONSPLIT_SIGN")=="1");
