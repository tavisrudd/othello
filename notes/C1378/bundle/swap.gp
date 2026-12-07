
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

\\ C1378: exact check of the geometric swap relation at rational markings.
\\   f^{(s)}_{ab}(gam L) = - f^{(-s)}_{gam^-1 a, gam^-1 b}(L)   for L on V_{-s}, gam odd.
\\ (With F: S_s -> S_{-s} and f^{(-s)} o F = F_R o f^{(s)} this is the relation
\\ f_ab o gam F = -F_R o f_{gam^-1 a, gam^-1 b} of notes/C1377/conjugate.md, B.)
\\ Globals: PLIST (primes), NS (markings per prime), NP (points per marking), OUT.
\\ Recipe and models from appendix-fano.tex; the same lines 13-33 as conjcert.gp (group).
REPS = apply(r->apply(c->eval(c)+1,Vec(r)), ["014532","104523","123450"]);
REPS = concat(REPS,[ODD[7],ODD[23],ODD[41],ODD[58]]);
for(i=1,#REPS, if(!setsearch(ODD,REPS[i]), error("representative not odd")));
cubicv(th,v) = sum(q=1,6,v[q]^3)+th*sum(i=1,#ORB,v[ORB[i][1]]*v[ORB[i][2]]*v[ORB[i][3]]);
cv = ['c1,'c2,'c3,'c4,'c5];
rootsz(f,var,p) = { if(f==0, return(-1)); if(poldegree(f,var)<=0, return([])); Vec(lift(polrootsmod(lift(f),p))) };
\\ F_p-lines of V_theta through the first NP points of its section by {c5 = 0} (basis e_j - e_5)
somelines(th,p,np) = { my(Gp,pts=List(),lines=List(),dG,X='X,Y='Y,Z='Z,lam='lam,G4,f,r);
  Gp=cubicv(Mod(th,p),concat(cv,[-vecsum(cv)]))*Mod(1,p); G4=subst(subst(Gp,'c5,0),'c1,1);
  for(a2=0,p-1, if(#pts<np, my(Gb=subst(G4,'c2,a2)); for(a3=0,p-1, if(#pts<np,
    f=subst(Gb,'c3,a3); r=rootsz(f,'c4,p); if(r===-1, r=[0..p-1]);
    for(i=1,#r, listput(pts,[1,a2,a3,r[i],0]))))));
  dG=vector(5,a,deriv(Gp,cv[a]));
  for(ip=1,#pts, my(Pt=pts[ip],grad,ker,d,Gs,Bq,Cq,B1,C1,fb,fc,gg);
    grad=vector(5,a,lift(substvec(dG[a],cv,Pt)));
    if(grad==vector(5), next);
    ker=lift(matker(Mod(Mat(grad),p)));
    d=0; for(om=1,4, my(sub=vecextract(ker,2^4-1-2^(om-1)));
      if(matrank(Mod(concat(Mat(Pt~),sub),p))==4, d=sub; break));
    Gs=substvec(Gp,cv,vector(5,a,Pt[a]+lam*(X*d[a,1]+Y*d[a,2]+Z*d[a,3])));
    Bq=polcoef(Gs,2,lam); Cq=polcoef(Gs,3,lam); B1=subst(Bq,X,1); C1=subst(Cq,X,1);
    for(yy=0,p-1, fb=subst(B1,Y,yy); fc=subst(C1,Y,yy);
      if(fb==0&&fc==0, next);
      gg=gcd(fb,fc); r=rootsz(gg,Z,p);
      for(i=1,#r, my(D=lift(Mod(d*[1,yy,r[i]]~,p))~);
        listput(lines,[concat(Pt,[-vecsum(Pt)]),concat(D,[-vecsum(D)])]))));
  Vec(lines) };
\\ marking data over K = F_{p^2}: [theta, Phi, alpha, beta, k]
marking(s,one) = { my(th=6/(s-1)*one,mu=th^2+3*th+9,v='v,a,b,Pp,Phi,t=s^2);
  a=(-3*v-th-3)/mu; b=((th+3)*v+th)/mu;
  Pp=th*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b); Phi=-Pp-(3*a-th*b)*v/th^2;
  [th,Phi,polcoef(Phi,3),polcoef(Phi,2),18*(t+3)/(s-1)*one] };
abxyw(V,half) = [(V[1]+V[2])*half,(V[3]+V[4])*half,(V[1]-V[2])*half,(V[3]-V[4])*half,(V[5]-V[6])*half];
f45(mk,E,L,one) = { my(th=mk[1],half=1/(2*one),c1=abxyw(L[1],half),c2=abxyw(L[2],half),l1,l2,A,C,Bq,disc,roots,sq,tot=[0]);
  my(LyLw=(a,b)->[th*a+(th+3)*b,-(th+3)*a-3*b]);
  if(c1[1]*c2[2]==c1[2]*c2[1]&&c1[1]*c2[3]==c1[3]*c2[1]&&c1[2]*c2[3]==c1[3]*c2[2], return([0]));
  l1=LyLw(c1[1],c1[2]); l2=LyLw(c2[1],c2[2]);
  A=l1[1]*l1[2]-th^2*c1[3]^2; C=l2[1]*l2[2]-th^2*c2[3]^2; Bq=l1[1]*l2[2]+l2[1]*l1[2]-2*th^2*c1[3]*c2[3];
  disc=Bq^2-4*A*C; if(disc==0, return([0]));
  if(A==0, roots=if(C==0,[[one,0*one],[0*one,one]],[[one,0*one],[C,-Bq]]),
    if(!issquare(disc,&sq), error("no square root"));
    roots=[[(-Bq+sq)/(2*A),one],[(-Bq-sq)/(2*A),one]]);
  for(k=1,2, my(c=roots[k][1]*c1+roots[k][2]*c2,l=LyLw(c[1],c[2]),u,r,pt);
    if(l[2]==0, return([0]));
    u=th*c[3]/l[2]; r=(c[5]+u*c[4])/l[2];
    if(r^2!=subst(mk[2],'v,u^2), error("incidence point not on D_s"));
    pt=[mk[5]^2*(mk[3]*u^2+mk[4]/3),mk[5]^3*mk[3]*r];
    if(!ellisoncurve(E,pt), error("rho does not land on R_t"));
    tot=elladd(E,tot,pt));
  [1,tot] };
HAB = matrix(6,6,a,b, if(a==b,[],select(h->h[5]==a&&h[6]==b,A5)));
fab(mk,E,a,b,L,one) = { my(val=0,got=0,r);
  for(k=1,#HAB[a,b], r=f45(mk,E,[pull(HAB[a,b][k],L[1]),pull(HAB[a,b][k],L[2])],one);
    if(r[1], if(got&&val!=r[2], error("two expressions of f_ab disagree")); val=r[2]; got=1));
  for(k=1,#HAB[b,a], r=f45(mk,E,[pull(HAB[b,a][k],L[1]),pull(HAB[b,a][k],L[2])],one);
    if(r[1], r=ellneg(E,r[2]); if(got&&val!=r, error("two expressions of f_ab disagree")); val=r; got=1));
  if(got,[1,val],[0]) };
{ my(rows=List(),tot_t=0,tot_m=0,tot_bad=0,tot_sep=0);
  for(ipr=1,#PLIST, my(p=PLIST[ipr],z=ffgen(p^2,'z),one=z^0,ns=0);
    for(s=2,p-2, my(t=s^2%p); if(ns<NS && (t*(t+27)*(t-5)*(t+3))%p!=0,
      my(d=t-5,E=ellinit([-27*d^2*(t+3)*(t+27),54*d^3*(t+27)*(t^2+18*t-27)]*one),
         mkp=marking(Mod(s,p),one),mkm=marking(Mod(-s,p),one),
         lines=somelines(lift(Mod(6,p)/(-s-1)),p,NP),tested=0,minus=0,plus=0,sep=0,first=Map(),w);
      if(E.disc==0, error("singular R_t"));
      for(il=1,#lines, my(L=lines[il]*one);
        if(cubicv(mkm[1],L[1])!=0||cubicv(mkm[1],L[2])!=0||cubicv(mkm[1],L[1]+L[2])!=0||cubicv(mkm[1],L[1]-L[2])!=0, error("not on V_{-s}"));
        for(ig=1,#REPS, my(gam=REPS[ig],gL=[act(gam,L[1]),act(gam,L[2])],gi=vector(6));
          for(i=1,6,gi[gam[i]]=i);
          if(cubicv(mkp[1],gL[1])!=0||cubicv(mkp[1],gL[1]+gL[2])!=0, error("gamma L not on V_s"));
          for(a=1,6,for(b=1,6, if(a!=b,
            my(lhs=fab(mkp,E,a,b,gL,one),rhs=fab(mkm,E,gi[a],gi[b],L,one));
            if(lhs[1]&&rhs[1], tested++;
              if(lhs[2]==ellneg(E,rhs[2]), minus++);
              if(lhs[2]==rhs[2], plus++);
              if(ig==1 && mapisdefined(first,[a,b],&w),
                 if(ellmul(E,elladd(E,rhs[2],ellneg(E,w)),2)!=[0], sep++),
                 if(ig==1, mapput(first,[a,b],rhs[2])))))))));
      ns++; tot_t+=tested; tot_m+=minus; tot_bad+=(tested-minus); tot_sep+=sep;
      listput(rows,Str("{\"p\":",p,",\"s\":",s,",\"lines\":",#lines,",\"tested\":",tested,",\"minus\":",minus,",\"plus\":",plus,",\"separating\":",sep,"}")))));
  my(body=""); for(i=1,#rows, body=Str(body,if(i>1,",\n ",""),rows[i]));
  write(OUT,"{\"total_tested\":",tot_t,",\"total_minus\":",tot_m,",\"failures\":",tot_bad,",\"total_separating\":",tot_sep,",\"rows\":[\n ",body,"]}"); }
quit
