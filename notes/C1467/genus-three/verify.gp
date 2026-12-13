\\ PARI/GP 2.17.3. Run in this directory. Exact certificate producer and checks.
default(strictargs,1);
must(c,msg) = if(!c,error(msg));
T=y^3-2; u=Mod(y,T); K=nfinit(T);
must(K.disc==-108 && K.index==1,"integral basis");
A=x^2+27;
Q=25*x^6+4320*x^5+670761*x^4+6018624*x^3+18110547*x^2+3149280*x+492075;
R=A*Q;
s=(-324*u^2+216*u+288)/5; v=(162*u^2-432*u+288)/5;
w=(1458*u^2-1944*u+135)/5;
B=x^2+s*x+27; C=x^2+v*x+w;
must(polresultant(T,lift(B),y)==Q/25 && polresultant(T,lift(C),y)==Q/25,"norms");
must(Q%(B*C)==0 && subst(B,x,-3)==subst(C,x,-3),"pair");
print("disc Q ",factor(poldisc(Q)));
must(factor(abs(poldisc(Q)))[,1]==[2,3,5,11,31,251]~,"support");
p5=u^2+1; q5=u^2-2*u-1; p11=u^2+u-1; q11=2*u^2+3*u-1;
r1=u^2+2*u-1; r2=1-2*u^2; r3=u^2+3;
p251=5*u+1; q251=25*u^2-5*u+1;
gens=[u,u+1,p5,q5,p11,q11,r1,r2,r3,p251,q251];
genPrime(g)={my(W=idealfactor(K,g));must(matsize(W)==[1,2] && W[1,2]==1,"prime generator");W[1,1]};
places=apply(genPrime,gens);
must(#Set(places)==11,"distinct primes");
print("signed norms ",apply(norm,gens));
classes=[u-1,-q5,q11,-r1*r2,r1*r3,q251];
pr=[89,677,4049,593,701,17]; roots=[16,234,3097,473,285,8];
M=90552000; rows=matrix(6,6);
{
for(i=1,6,
  my(p=pr[i],h=Mod(roots[i],p),E=ellinit([0,129,1,930,6006],p),m=ellcard(E));
  must(isprime(p) && h^3==2 && kronecker(3,p)==-1 && M%(2*m)==0,"sieve prime");
  must(ellorder(E,[0,77])==m && ellmul(E,[0,77],2)[1]==-93,"doubling");
  must(subst(lift(subst(B,x,-3)),y,h)!=0,"unit");
  for(j=1,6,my(z=subst(lift(classes[j]),y,h));must(z!=0,"class unit");rows[i,j]=!issquare(z));
  print("sieve ",[p,roots[i],m,rows[i,]]));
}
must(matdet(rows)%2,"characters");
d=poldisc(B); f=poldisc(C);
a=25*(4*(27+w)-2*s*v); b=625*d*f; c=a^2-4*b;
print("a b c ",lift([a,b,c]));
must(norm(b*c)!=0,"smooth");
\\ One real embedding, so its sign is the norm sign.
pos(z)=norm(z)>0;
must(pos(a) && pos(b) && pos(c),"real signs");
\\ Independent odd symbol formula. For the unique dyadic place use reciprocity.
odd(g,h,p)={
  my(j=idealval(K,g,p),k=idealval(K,h,p),q=p.p^p.f);
  my(z=if(j==0 && k==0,1,nfmodpr(K,g^k/h^j,p)));
  (-1)^(j*k*((q-1)/2))*if(issquare(z),1,-1)
};
signK(z)=sign(norm(z+0*u));
sym(g,h,p)={
  my(res=nfhilbert(K,g,h,p),alt=1);
  if(p.p!=2,alt=odd(g,h,p),
     my(I=Set(concat(idealfactor(K,g)[,1],idealfactor(K,h)[,1])));
     if(signK(g)<0 && signK(h)<0,alt=-1);
     for(i=1,#I,if(I[i].p!=2,alt*=odd(g,h,I[i]))));
  must(res==alt,"symbol check");res==-1
};
localSquare(z,p)={
  my(j=idealval(K,z,p),h);
  must(z!=0 && j%2==0 && nfislocalpower(K,p,z,2),"local square");
  if(p.p!=2,
     h=nfbasistoalg(K,p.gen[2]);must(issquare(nfmodpr(K,z/h^j,p)),"odd residue"),
     h=z/u^j;
     for(i=0,7,my(t=1+bittest(i,0)*u+bittest(i,1)*u^2+bittest(i,2)*u^3);
       if(idealval(K,t^2-h,p)>=7,return(1)));
     error("dyadic Hensel"))
};
\\ Codes [prime index, kind, l, m]. kind 0 gives the dual constant
\\ coefficient, 1 a near-root trial, 2 a monomial at the indicated valuation.
descent(A2,A4,ids,trials,real)={
  my(U=concat([Mod(-1,T),u-1],apply(i->gens[i],ids)),L=-2*A2,N=A2^2-4*A4);
  my(H=matrix(#trials+real,#U),support=Set(idealfactor(K,A4)[,1]));
  must(support==Set(apply(i->places[i],ids)),"bad support");
  print("columns ",lift(U));
  if(real,must(pos(-A2)&&pos(A4),"real");H[1,]=apply(g->signK(g)<0,U);print("real ",H[1,]));
  for(i=1,#trials,
    my(t=trials[i],pi=gens[t[1]],p=places[t[1]],z=t[3]+u*t[4]);
    my(h=if(t[2]==0,N,if(t[2]==1,A2+z*pi^ceil(idealval(K,A4,p)/2),z*pi^t[5])));
    localSquare(h*(h^2+L*h+N),p);
    H[i+real,]=apply(g->sym(g,h,p),U);
    print(t," ",H[i+real,]));
  my(mn=matindexrank(Mod(H,2))[2]);
  must(#mn==matsize(H)[1] && matdet(vecextract(H,"..",mn))%2,"rank");
  print("pivot columns ",mn)
};
tE=[[1,0,0,0],[1,1,-1,-2],[1,2,-8,0,5],[2,1,-7,-3],[3,1,-8,-2],[4,1,-3,0],[7,1,-7,-2]];
tF=[[1,1,-7,0],[1,1,-6,0],[2,1,-6,-2],[5,1,-7,-1],[10,2,-8,-3,1]];
descent(a,b,[1,2,3,5,9,10],tE,0);
descent(-2*a,c,[1,2,3,4,7,8],tF,1);
E=ellinit([0,a,0,b,0],K);
P=[25*f,125*f*(s-v)];
must(ellisoncurve(E,P) && poldegree(factor(Mod(1,7)*T)[1,1])==3 && norm(E.disc*P[2]*subst(B,x,-3))%7!=0,"7 units");
ratio=B/C;
must((2*(1-ratio)*x+s-ratio*v)^2==f*ratio^2+(a/25)*ratio+d,"map");
mod49(z)=z*Mod(1,49);
U=ellmul(E,P,29);
must(Mod(lift(U+[ -P[1],P[2] ]),7)==[0,0],"return");
\\ Check 29P from scratch via doubling, then successive additions over O/49.
{
my(W=mod49(P),Z=W,k,r,t);
for(i=2,29,
  t=if(i==2,2*W[2],Z[1]-W[1]);must(t^2394==1,"addition unit");
  k=if(i==2,(3*W[1]^2+2*a*W[1]+b)*(2*W[2])^2393,(Z[2]-W[2])*(Z[1]-W[1])^2393);
  r=k^2-a-W[1]-Z[1];Z=[r,k*(W[1]-r)-W[2]]);
must(mod49(U)==Z,"mod 49 replay");
}
logdir=Mod(lift(-(U[1]-P[1])/(14*P[2])),7);
V=ellmul(E,P,30);must(logdir==Mod(lift(-V[1]/(7*V[2])),7),"formal logarithm");
tan2=Mod(lift(1/subst(B,x,-3)),7);
must(logdir==1+5*u^2 && tan2==5+5*u+2*u^2,"transverse");
print("P ",lift(P)," 29P mod 49 ",liftall(mod49(U)));
print("log and rescaled tangent ",liftall([logdir,tan2]));
Y=x^3+9*x^2+27*x; jmap=(Y+27)*(Y+3)^3/Y;
H9=((Y+27)*(Y+3)^3+12288000*Y)/((x+9)*A);
must(denominator(H9)==1 && poldegree(H9)==9 && Mod(H9,3)==Mod(x^9,3) && subst(H9,x,0)==3,"Eisenstein");
must(gcd(R,H9)==1 && gcd(R,Y+3)==1,"ordinary sheets");
{
for(i=1,2,
  my(p=[61,547][i],H=[Y+3,H9][i],rt=polrootsmod(H,p));
  my(S=vector(#rt,j,kronecker(lift(subst(R,x,rt[j])),p)));
  must(p%3==1 && #rt==poldegree(H) && vecmin(S)==-1 && vecmax(S)==1 && prod(j=1,#S,S[j])!=0,"signs");
  print("Frobenius ",[p,lift(rt),S]));
}
must(Mod(R/x^4,x^2+9*x+27)==-5*3^11,"cusp sign");
{
for(i=1,2,
  my(h=[-3,-9][i],z=sqrtint(subst(R,x,h)));
  must(z^2==subst(R,x,h),"point");
  print("h, abs(z), j ",[h,z,subst(jmap,x,h)]));
}
print("OK");
