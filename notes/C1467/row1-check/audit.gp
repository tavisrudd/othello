\\ C1467 independent replay, PARI/GP 2.17.3. No ellrank, ell2cover or pairing API.
default(realprecision,80);
check(t)=if(!t,error("failed assertion"));
check(version()==[2,17,3]);
setrand(1);
B(j)=48828125*j^3-2905405697713962414326169600*j^2-1103478004447658994263213998080*j-247046233292997838215327351046144;
C=12288000;
K=bnfinit(y^3-2,1);
al=Mod(y,y^3-2);
check(bnfcertify(K) && K.no==1 && K.disc==-108 && K.fu==[1-al]);
be=(24403878646895480515182592*al^2+30746960406303630125285376*al+38738742636186165524348928)/5^9;
check(B(be)==0 && poldegree(minpoly(be))==3);
\\ Quartic candidates in encounter order (basis then sums) from pinned
\\ twists.gp reduced quartic lines, d=1 and -31. Verify all relations below.
g=vector(9);
g[1]=-6666004087971901854330*x^4 - 1862809170812346127245835*x^3 - 131067671941870548389341980*x^2 + 90933771559362291033931500*x - 15677069869934066768175330;
g[2]=-125249324764991119273038004*x^4 + 147047417894352039978185800*x^3 + 201255185156006158566799260*x^2 - 143456383784565765997972900*x - 119243706966146064564683075;
g[3]=-1321603765718686785533483*x^4 + 24809288214116593831789401*x^3 - 108179547637918559867201937*x^2 - 77660647671157952877179641*x - 12941016896078500746672198;
g[4]=-1953057511324544360083971*x^4 - 40107210166931644440371284*x^3 - 42893717785072960729889316*x^2 + 1674126378131032418075591736*x - 3402236424642184749475042436;
g[5]=-3168492662886204070539975*x^4 + 22980794543567605918217825*x^3 + 3984513663231264146572590*x^2 - 165607002234561771305104320*x - 164509024121160436184573618;
g[6]=-3584211813453700445422295*x^4 + 83568637904390672463279340*x^3 - 464273607497494253957366100*x^2 - 262987719399979740353211960*x - 35528226130168927246032900;
g[7]=11192174154792929357214*x^4 - 408642634254752478951720*x^3 + 3454795909321861584963210*x^2 + 5088042706388883765343975*x + 1733436950198388086728200;
g[8]=165681428269820050775724*x^4 + 680078559294419063208264*x^3 - 7533389621624913317948196*x^2 - 16897101670198271087578396*x + 102239361939175230223208929;
g[9]=2332756383660631145580*x^4 - 361862722573515821493000*x^3 + 12465158377611944794304940*x^2 + 121377205751432660353003300*x + 262570611283885121418211885;
model(d)={
  my(f=d*x^3*B(1/x-C),a=polcoef(f,3),E,V,e,r);
  E=ellinit([0,polcoef(f,2),0,a*polcoef(f,1),a^2*polcoef(f,0)]);
  e=ellminimalmodel(E,&V);
  r=(a/(be+C)-V[2])/V[1]^2;
  check(e[1]==0 && e[2]==0 && e[3]==0 && r^3+e[4]*r+e[5]==0);
  [E,e,r]
}
quart(f,e,r)={
  my(a,b,c,d,t,i,j,h,G,H,z,ph=-12*r);
  [a,b,c,d,t]=Vec(f);
  i=12*a*t-3*b*d+c^2;
  if(i==-3*e[4], f*=4; [a,b,c,d,t]=Vec(f); i*=16);
  j=72*a*c*t+9*b*c*d-27*a*d^2-27*b^2*t-2*c^3;
  check(i==-48*e[4] && j==-1728*e[5] && ph^3-3*i*ph+j==0);
  h=(3*b^2-8*a*c)*x^4+4*(b*c-6*a*d)*x^3+2*(2*c^2-24*a*t-3*b*d)*x^2+4*(c*d-6*b*t)*x+3*d^2-8*c*t;
  G=(4*ph*f+h)/3; z=polcoef(G,4);
  H=deriv(deriv(G,x),x)/12+2*(i-ph^2)/9;
  check(z!=0 && H^2==z*G && a!=0);
  [f,z,H,ph,G]
}
sq(v,p)={
  if(v==0,return(0));
  if(!p,return(v>0));
  my(t=valuation(v,p),u=v/p^t);
  t%2==0 && if(p==2, u%8==1, kronecker(u%p,p)==1)
}
sample(f,p)={
  my(v,t,R);
  if(!p,
    if(polcoef(f,4)>0,return(10^60));
    R=polrootsreal(f); check(#R>=2);
    return(round(10^50*(R[1]+R[2])/2)/10^50)
  );
  for(i=0,5000,
    for(k=0,2,
      t=if(k==0,i,if(k==1,-i,1/(p*(i+1))));
      if(sq(subst(f,x,t),p),return(t))
    )
  );
  error("missing local point ",p)
}
places(f)=concat([0],Set(factor(abs(210*poldisc(f)))[,1]));
locally(f)={
  my(S=places(f),t);
  for(i=1,#S,t=sample(f,S[i]);check(sq(subst(f,x,t),S[i])));
}
\\ Rational Hilbert symbols, with p=0 for the real place.
symbolQ(a,b,p)={
  if(!p,return(if(a<0 && b<0,-1,1)));
  my(i=valuation(a,p),j=valuation(b,p),u=a/p^i,v=b/p^j);
  if(p==2,
    u=u%8; v=v%8;
    return((-1)^(((u-1)*(v-1)/4+i*(v^2-1)/8+j*(u^2-1)/8)%2))
  );
  (-1)^(i*j*(p-1)/2%2)*kronecker(u%p,p)^(j%2)*kronecker(v%p,p)^(i%2)
}
pairing(A,D,F)={
  my(m,u,w,q,b=polcoef(D[1],4),f=A[1],S,t,v,neg=List());
  u=A[2]*D[2]*F[2];
  check(nfeltissquare(K,u,&m)); m=nfbasistoalg(K,m);
  check(m^2==u);
  w=D[2]*F[2]/m*A[3];
  my(inverse=matrix(3,3,i,j,nfalgtobasis(K,A[4]^(j-1))[i])^-1);
  q=Pol(vector(3,k,(inverse*nfalgtobasis(K,polcoef(w,3-k)))[3]));
  check(q!=0);
  q=q/content(q)*sign(pollead(q));
  S=setunion(places(f),Set(factor(abs(b))[,1]));
  for(i=2,#S,check(isprime(S[i])));
  for(i=1,#S,
    t=sample(f,S[i]); check(sq(subst(f,x,t),S[i]));
    v=subst(q,x,t); check(v!=0);
    check(symbolQ(b,v,S[i])==hilbert(b,v,S[i]));
    if(symbolQ(b,v,S[i])==-1,listput(neg,S[i]))
  );
  print("  gamma ",q,"  negative ",Vec(neg));
  #neg%2
}
test(d)={
  my(E,e,r,L,n=if(d==1,3,2),M=matrix(n,n),k=n);
  [E,e,r]=model(d);
  L=vector(if(n==3,6,3),i,quart(g[if(n==3,i,i+6)],e,r));
  for(i=1,#L,locally(L[i][1]));
  for(i=1,n,for(j=i+1,n,
    k++; M[i,j]=M[j,i]=pairing(L[i],L[j],L[k])
  ));
  check(M==if(n==3,[0,1,0;1,0,1;0,1,0],[0,1;1,0]));
  print("Pairing ",d," ",M);
}
\\ Bound Selmer by orthogonality to sampled local Kummer images.
columns(S)={
  my(L=List([al-1]),T,u,omit);
  for(i=1,#S,
    T=idealprimedec(K,S[i]); omit=0;
    for(j=1,#T,
      if(!omit && T[j].f%2,omit=1;next);
      u=nfbasistoalg(K,bnfisprincipal(K,T[j])[2]);
      check(abs(norm(u))==S[i]^T[j].f);
      listput(L,u*norm(u))
    )
  );
  Vec(L)
}
rows(e,r,p,U)={
  my(T=idealprimedec(K,p),n=#T-1+(p==2),f=x^3+e[4]*x+e[5],R,
     M=matrix(#U,0),D=abs(poldisc(f)),s,c,t,V);
  if(!n,return(M));
  s=valuation(D,p)+8;
  R=concat([0],apply(lift,Vec(polrootspadic(f,p,s))));
  for(i=1,#R,for(h=1,2,
    c=if(h==1,R[i],-R[i]/2);
    for(k=if(p==2,-4,0),s-1,for(a=0,12,
      t=c+a*p^k;
      if(!sq(subst(f,x,t),p),next);
      V=vector(#U,j,(1-prod(l=1,#T,nfhilbert(K,U[j],t-r,T[l])))/2)~;
      if(matrank(Mod(concat(M,V),2))>#M,M=concat(M,V));
      if(#M==n,return(M))
    ))
  ));
  M
}
upper(d)={
  my(E,e,r,S,U,M,T);
  [E,e,r]=model(d);
  check(gcd(7*19,e.disc)==1 && ellcard(ellinit(e,7))==5 && ellcard(ellinit(e,19))==21);
  S=Vec(factor(abs(2*e.disc))[,1]); U=columns(S);
  M=matrix(#U,0);
  for(i=1,#S,check(isprime(S[i])));
  for(i=1,#S,T=rows(e,r,S[i],U);M=concat(M,T));
  my(rank=matrank(Mod(M,2)));
  print("d, generators, rows, rank, bound ",[d,#U,#M,rank,#U-rank]);
  #U-rank
}
classes(d)={
  my(E,e,r,L,n=if(d==1,3,2),z,p,T,t,b,v,w,R);
  [E,e,r]=model(d);
  L=vector(n,i,quart(g[if(n==3,i,i+6)],e,r));
  for(i=1,2^n-1,
    z=prod(j=1,n,L[j][2]^bittest(i,j-1));
    check(!nfeltissquare(K,z));
    if(d==1,check(nfeltissquare(K,z*(-5*B(-C)/(be+C)))==(i==7)))
  );
  if(d!=1,return());
  print("forced class in basis [1, 1, 1]");
  for(k=1,2,
    [p,b,t]=[[47,41,[1,1,0]],[41,5,[0,0,2]]][k];
    T=select(pr->pr.f==1 && nfmodpr(K,be,pr)==b,idealprimedec(K,p));
    check(#T==1); T=T[1];
    check(!issquare(nfmodpr(K,-5*B(-C)/(be+C),T)));
    R=vector(3,j,
      v=subst(L[j][1],x,t[j]);w=subst(L[j][5],x,t[j]);
      check(valuation(v,p)==0 && sq(v,p) && idealval(K,w,T)==0);
      1-issquare(nfmodpr(K,w,T))
    );
    print("chi ",p," ",R);
    check(R==if(k==1,[1,1,1],[0,1,0]))
  )
}
P=(x^2+27)*(25*x^6+4320*x^5+670761*x^4+6018624*x^3+18110547*x^2+3149280*x+492075);
W=(x+3)^3-27;
N=(W+27)*(W+3)^3;
L0=x^6+18*x^5+135*x^4+504*x^3+891*x^2+486*x-27;
check(L0^2==N-1728*W);
reject(p,j)={
  my(F=factormod(N-j*W,p),u);
  for(i=1,matsize(F)[1],
    u=F[i,1];
    if(Mod(P,u)^((p^poldegree(u)-1)/2)!=-1,next);
    if(F[i,2]==1,return(1));
    if(p==71 && j==24 && u==x^2+4*x+7,
      check(F[i,2]==2 && Mod(W,u)^2520==1 && Mod(deriv(L0),u)!=0);
      return(1)
    )
  );0
}
sieve()={
  my(E=model(-3)[1],a=-3*B(-C),h=1728+C,t,G,p,F,Q,n,m,j,
     allowed=vector(36,k,k-1),ok);
  check(issquare(-3*h*B(1728),&t)); G=[a/h,a*t/h^2]; check(ellisoncurve(E,G));
  for(i=1,6,
    [p,m,n]=[[7,5,5],[263,282,47],[83,90,6],[557,564,12],[59,54,9],[71,72,36]][i];
    check(E.disc%p && a%p);
    F=ellinit(E,p);
    check(ellcard(F)==m && ellorder(F,G)==n);
    if(i<=2,next);
    ok=vector(n);
    for(k=0,n-1,
      Q=ellmul(F,G,k);
      if(k==0,check(Q==[0]);j=(-C)%p,check(Q[1]!=0);j=lift(a/Q[1]-C));
      ok[k+1]=1-reject(p,j)
    );
    allowed=select(k->ok[k%n+1],allowed);
    print("sieve ",p," ",allowed)
  );
  check(#allowed==0)
}
localchecks()={
  my(q=x^2+9*x+27,b=Mod(x,q),u,v,D,s,T,z=Mod(y,y^2+y+1),H,Q=P/(x^2+27));
  check(subst(P,x,b)==5*3^16*(b+6));
  for(k=1,4,
    u=k*3^16*(b+6)*subst(deriv(W),x,b)+729*subst(deriv(P),x,b);
    check(Mod(1,5)*(lift(u)-k*(-2*x-1)+1)==0)
  );
  D=vector(8,i,valuation(norm(polcoef(subst(P,x,x+Mod(y,y^2+9*y+27)),i,x)),3));
  print("cusp Taylor norm valuations ",D);
  for(i=1,8,check(D[i]+8*i>34));
  check(polresultant(Q,N-y*W,x)==3^36*B(y)^2);
  check(polresultant(x^2+27,N-y*W,x)==3^10*(y+C)^2);
  check(polresultant(W,P)==3^46*5^4 && poldisc(P)==2^72*3^114*5^4*11^2*31^8*251^2);
  for(i=1,2,
    [s,v,u]=[[11,0,4],[251,232,23]][i];
    check(subst(N-v*W,x,u)%s==0 && poldegree(gcd(Mod(1,s)*(x^2+27),Q))==0)
  );
  T=subst(P,x,2*x-3)/256; check(denominator(T)==1);
  H=subst(T,x,x+59*z);
  u=vector(9,i,lift(Mod(1,64)*lift(polcoef(H,i-1))));
  check(u==[56*y,32*y+28,32*y+16,40*y+8,32*y+5,16*y+28,24*y+38,24*y+4,25]);
  print("shift mod 64 ",u);
  check(59^3%64==3);
  check(Mod(1,8)*(subst(P,x,x-3)-x^8)==0)
}
localchecks();
for(i=1,4,check(upper([1,-3,-31,93][i])==[3,1,2,0][i]));
test(1);
test(-31);
classes(1);
classes(-31);
sieve();
print("audit complete")
