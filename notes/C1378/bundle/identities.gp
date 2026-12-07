
lab = [-1,0,1,4,2,3];
mob(M,zz) = { my(a=M[1,1],b=M[1,2],c=M[2,1],d=M[2,2],den);
  if(zz==-1, if(c%5==0,-1,lift(Mod(a,5)/c)),
     den=(c*zz+d)%5; if(den==0,-1,lift(Mod(a*zz+b,5)/den))); }
permof(M) = vector(6,i, my(w=mob(M,lab[i])); select(j->lab[j]==w,[1..6])[1]);
pcomp(g,h) = vector(6,i,g[h[i]]);
pord(g) = my(h=g,n=1); while(h!=[1,2,3,4,5,6],h=pcomp(g,h);n++); n;
nfix(g) = sum(i=1,6,g[i]==i);
{ A5=List(); ODD=List();
  for(a=0,4,for(b=0,4,for(c=0,4,for(d=0,4, my(dt=(a*d-b*c)%5,g);
    if(dt, g=permof([a,b;c,d]);
      if(dt==1||dt==4, listput(A5,g), listput(ODD,g)))))));
  A5=Set(Vec(A5)); ODD=Set(Vec(ODD));
  if(#A5!=60||#ODD!=60, error("group")); }
ORB = Set(apply(h->vecsort([h[1],h[2],h[3]]),A5));
if(#ORB!=10, error("orbit"));
act(g,v) = my(w=vector(6)); for(i=1,6,w[g[i]]=v[i]); w;      \\ e_i -> e_{g(i)}
pull(h,v) = vector(6,j,v[h[j]]);                              \\ h^{-1} v

g = apply(c->eval(c)+1, Vec(REP));

\\ C1378: identities over Q(s) used in audit.md (sections 1-3).  Prints one line per check;
\\ every line must end in 1.  The first 21 lines are those of conjcert.gp (group, orbit).
s='s; t=s^2; th=6/(s-1); mu=th^2+3*th+9; cub=th^3+3*th^2-27*th-54;
print("mu = 9(t+3)/(s-1)^2: ", mu==9*(t+3)/(s-1)^2);
print("theta^3+3theta^2-27theta-54 = -54 s (t-5)/(s-1)^3: ", cub==-54*s*(t-5)/(s-1)^3);
thp=-3*th/(th+3);
print("theta' = 6/(-s-1): ", thp==6/(-s-1));
cubicv(th,v) = sum(q=1,6,v[q]^3)+th*sum(i=1,#ORB,v[ORB[i][1]]*v[ORB[i][2]]*v[ORB[i][3]]);
{ my(cv=['c1,'c2,'c3,'c4,'c5],v=concat(cv,[-vecsum(cv)]),ok=1,okeven=1);
  for(i=1,#ODD, if(cubicv(th,act(ODD[i],v))!=(1+th/3)*cubicv(thp,v), ok=0));
  for(i=1,#A5, if(cubicv(th,act(A5[i],v))!=cubicv(th,v), okeven=0));
  print("F_s(gamma v) = (1+theta/3) F_{-s}(v) on H, all 60 odd gamma: ", ok);
  print("F_s(h v) = F_s(v) on H, all 60 h in A_5: ", okeven); }
{ my(v='v,a,b,Pp,Phi,al,be,d=t-5,A,B,k,X);
  a=(-3*v-th-3)/mu; b=((th+3)*v+th)/mu;
  Pp=th*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b); Phi=-Pp-(3*a-th*b)*v/th^2;
  al=polcoef(Phi,3,v); be=polcoef(Phi,2,v);
  print("Phi_s is a cubic with leading coefficient theta(theta^3+3theta^2-27theta-54)/mu^3: ", poldegree(Phi,v)==3 && al==th*cub/mu^3);
  print("constant term of Phi_s = -leading coefficient: ", polcoef(Phi,0,v)==-al);
  A=-27*d^2*(t+3)*(t+27); B=54*d^3*(t+27)*(t^2+18*t-27); k=18*(t+3)/(s-1);
  X=k^2*(al*v+be/3);
  print("rho_s lands on R_t: X^3+AX+B = k^6 alpha^2 Phi_s(v): ", X^3+A*X+B==k^6*al^2*Phi);
  print("disc Phi_s = -(4A^3+27B^2)/(k^12 alpha^2): ", poldisc(Phi,v)==-(4*A^3+27*B^2)/(k^12*al^2));
  print("4A^3+27B^2 = -2^8 3^12 (t-5)^6 t (t+27)^2: ", 4*A^3+27*B^2==-2^8*3^12*(t-5)^6*t*(t+27)^2);
  print("  k^12 alpha^2 = ", factor(k^12*al^2));
  \\ no point of order two on the generic R_t over Q(s): the monic cubic in Z[s][x] has no
  \\ root modulo (23, s-3), and none modulo (47, s^2-40) over F_47
  my(f23=Mod(1,23)*subst('x^3+A*'x+B,s,3));
  print("x^3+Ax+B has no root in F_23 at s = 3 (so R_t(Q(s))[2] = 0): ", #polrootsmod(lift(f23),23)==0);
  print("Phi_3 over F_23 is 21v^3+6v^2+12v+2 (appendix, Prop. cert-computation): ", Mod(1,23)*subst(Phi,s,3)==Mod(1,23)*(21*v^3+6*v^2+12*v+2)); }
quit
