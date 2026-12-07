\\ Fixed-line sums for a conjugate marking (first implementation, PARI/GP).
\\ Inputs (globals set by the caller): P prime, T non-square residue, REP one-line form of an
\\ odd coordinate permutation g (string of the images of the labels 0..5), NEG (0/1: which
\\ square root of T), OUT output path.
\\ Written from the formulas of the appendix on the Fano cycles only (labels, coordinates,
\\ recipe, rho_s, root model); it shares no code with conj.py or with detector-23.
\\ Arithmetic: PARI finite fields and ell*.
\\
\\ Output: the lines of the Fano surface S_s (s^2 = T, s in F_{P^2}) fixed by gF, the sums
\\ sigma_{g,i} = sum f_{i5}(L), their traces to F_P and chi of the traces, the Lefschetz
\\ number, the swap relation F_R f_{i5}(L) = -f_{g(i),g(5)}(L) on every fixed line, the
\\ triangle relation on every fixed line, and the number of fixed lines in the incidence open.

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
if(!setsearch(ODD,g), error("REP not in the odd coset"));
n = pord(g); p = P; N2 = 2*n;
if(kronecker(T,p)!=-1, error("T must be a non-square"));
zK = ffgen(p^N2,'zK); one = zK^0;
frob(e) = e^p;
tofp(e) = { if(e^p!=e, error("not in F_p")); my(q=e.pol); if(type(q)=="t_POL",polcoef(q,0),q) };
s = sqrt(T*one); if(s^2!=T, error("sqrt")); if(NEG, s=-s);
if(frob(s)!=-s, error("s is rational"));
th = 6/(s-1); mu = th^2+3*th+9; cub = th^3+3*th^2-27*th-54;
{ my(v='v,a,b,Pp);
  a = (-3*v-th-3)/mu; b = ((th+3)*v+th)/mu;
  Pp = th*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b);
  Phi = -Pp-(3*a-th*b)*v/th^2; }
if(poldegree(Phi)!=3, error("Phi"));
al = polcoef(Phi,3); be = polcoef(Phi,2);
dd = T-5; RA = (-27*dd^2*(T+3)*(T+27))%p; RB = (54*dd^3*(T+27)*(T^2+18*T-27))%p;
E = ellinit([RA*one,RB*one]);
kk = 18*(T+3)/(s-1);
scalars_ok = (T*(T+27)*(T-5)*(T+3))%p!=0 && th!=0 && mu!=0 && cub!=0 && al!=0 && poldisc(Phi)!=0 && polcoef(Phi,0)!=0;

\\ ---- twisted form U_g = {v : v_{g(i)} = v_i^p}, sum zero, with an F_p-basis Bp
{ my(seen=vector(6),B=List(),w=ffprimroot(zK),tr=List());
  for(i=1,6, if(!seen[i],
    my(cyc=List([i]),j=g[i]); seen[i]=1;
    while(j!=i, listput(cyc,j); seen[j]=1; j=g[j]);
    my(m=#cyc, wm=w^((p^N2-1)/(p^m-1)));
    for(e=0,m-1, my(v=vector(6,q,0*one), x=wm^e, t0=0*one);
      for(r=1,m, v[cyc[r]]=x; t0+=x; x=frob(x));
      if(x!=wm^e, error("cycle")); listput(B,v); listput(tr,t0))));
  B=Vec(B); tr=Vec(tr);
  my(trp=vector(6,i,tofp(tr[i])));
  my(ker=lift(matker(Mod(Mat(trp),p))));
  if(matsize(ker)[2]!=5, error("kernel"));
  Bp = vector(5,j, vector(6,q, sum(i=1,6,ker[i,j]*B[i][q])));
  for(j=1,5, if(act(g,apply(frob,Bp[j]))!=Bp[j], error("basis not fixed by gF"))); }

cubicK(v) = sum(q=1,6,v[q]^3)+th*sum(i=1,#ORB,v[ORB[i][1]]*v[ORB[i][2]]*v[ORB[i][3]]);
cv = ['c1,'c2,'c3,'c4,'c5];
\\ the cubic on U_g in the coordinates of Bp: a scalar times a form over F_p (asserted)
{ my(GK=cubicK(vector(6,q,sum(j=1,5,cv[j]*Bp[j][q]))),lead=0,cf,mult);
  Gp=0;
  for(a=1,5,for(b=a,5,for(c=b,5,
    cf = simplify(deriv(deriv(deriv(GK,cv[a]),cv[b]),cv[c]));
    mult = if(a==b&&b==c,6,if(a==b||b==c,2,1));
    cf = cf/mult;
    if(cf!=0 && lead==0, lead=cf);
    if(cf!=0, Gp += Mod(tofp(cf/lead),p)*cv[a]*cv[b]*cv[c]))));
  if(lead==0, error("cubic vanishes")); }

\\ ---- all F_p-lines of {Gp = 0} in P^4: each meets {c5 = 0} in one point or lies in it
normpt(v) = { my(i=1); while(v[i]%p==0,i++); lift(Mod(v,p)/v[i]) };
rootsz(f,var) = { \\ roots in F_p of a polynomial in var with intmod coefficients; -1 = all
  if(f==0, return(-1)); if(poldegree(f,var)<=0, return([]));
  Vec(lift(polrootsmod(lift(f),p))) };
{ my(pts=List(),G4=subst(Gp,'c5,0),Ga,f,r);
  Ga=subst(G4,'c1,1);
  for(a2=0,p-1, my(Gb=subst(Ga,'c2,a2)); for(a3=0,p-1,
    f=subst(Gb,'c3,a3); r=rootsz(f,'c4); if(r===-1, r=[0..p-1]);
    for(i=1,#r, listput(pts,[1,a2,a3,r[i],0]))));
  Ga=subst(subst(G4,'c1,0),'c2,1);
  for(a3=0,p-1, f=subst(Ga,'c3,a3); r=rootsz(f,'c4); if(r===-1, r=[0..p-1]);
    for(i=1,#r, listput(pts,[0,1,a3,r[i],0])));
  f=subst(subst(subst(G4,'c1,0),'c2,0),'c3,1); r=rootsz(f,'c4); if(r===-1, r=[0..p-1]);
  for(i=1,#r, listput(pts,[0,0,1,r[i],0]));
  if(subst(subst(subst(subst(G4,'c1,0),'c2,0),'c3,0),'c4,1)==0, listput(pts,[0,0,0,1,0]));
  PTS=Vec(pts); }
dG = vector(5,a,deriv(Gp,cv[a]));
{ my(lines=List(),inH=List(),X='X,Y='Y,Z='Z,lam='lam);
  for(ip=1,#PTS, my(Pt=PTS[ip],grad,ker,d,Gs,Bq,Cq,B1,C1,sols=List(),fb,fc,gg,r);
    grad=vector(5,a,lift(substvec(dG[a],cv,Pt)));
    if(grad==vector(5), error("singular point of the twisted form"));
    ker=lift(matker(Mod(Mat(grad),p)));
    d=0; for(om=1,4, my(sub=vecextract(ker,2^4-1-2^(om-1)));
      if(matrank(Mod(concat(Mat(Pt~),sub),p))==4, d=sub; break));
    if(d==0, error("complement"));
    Gs=substvec(Gp,cv,vector(5,a,Pt[a]+lam*(X*d[a,1]+Y*d[a,2]+Z*d[a,3])));
    if(polcoef(Gs,0,lam)!=0||polcoef(Gs,1,lam)!=0, error("tangent expansion"));
    Bq=polcoef(Gs,2,lam); Cq=polcoef(Gs,3,lam);
    B1=subst(Bq,X,1); C1=subst(Cq,X,1);
    for(yy=0,p-1, fb=subst(B1,Y,yy); fc=subst(C1,Y,yy);
      if(fb==0&&fc==0, error("plane of lines"));
      gg=gcd(fb,fc); r=rootsz(gg,Z); for(i=1,#r, listput(sols,[1,yy,r[i]])));
    fb=subst(subst(Bq,X,0),Y,1); fc=subst(subst(Cq,X,0),Y,1);
    if(fb==0&&fc==0, error("plane of lines"));
    gg=gcd(fb,fc); r=rootsz(gg,Z); for(i=1,#r, listput(sols,[0,1,r[i]]));
    if(subst(subst(subst(Bq,X,0),Y,0),Z,1)==0&&subst(subst(subst(Cq,X,0),Y,0),Z,1)==0, listput(sols,[0,0,1]));
    for(i=1,#sols, my(D=lift(Mod(d*sols[i]~,p))~);
      if(D[5]!=0, listput(lines,[Pt,D]),
        my(all=vecsort(concat([normpt(D)],vector(p,c,normpt(Pt+(c-1)*D)))));
        listput(inH,[all[1],all[2]]))));
  LINES=concat(Vec(lines),Set(Vec(inH))); }
nlines = #LINES;
lefschetz(a) = { my(c1=nfix(g)-1,c2=nfix(pcomp(g,g))-1);
  1+a*c1+(a^2*c1^2-c2*(a^2-2*p))/2+p*a*c1+p^2 };
Ep = ellinit([Mod(RA,p),Mod(RB,p)]); nR = ellcard(Ep); tra = p+1-nR;

liftline(L) = vector(2,k,vector(6,q,sum(j=1,5,L[k][j]*Bp[j][q])));

\\ ---- recipe for f_45; returns [0,reason] or [1,point,r1*r2 != 0]
half = 1/(2*one);
abxyw(V) = [(V[1]+V[2])*half,(V[3]+V[4])*half,(V[1]-V[2])*half,(V[3]-V[4])*half,(V[5]-V[6])*half];
LyLw(a,b) = [th*a+(th+3)*b, -(th+3)*a-3*b];
f45(L) = { my(c1=abxyw(L[1]),c2=abxyw(L[2]),l1,l2,A,C,Bq,disc,roots,sq,tot=[0],open=1);
  if(c1[1]*c2[2]==c1[2]*c2[1]&&c1[1]*c2[3]==c1[3]*c2[1]&&c1[2]*c2[3]==c1[3]*c2[2], return([0,"l0"]));
  l1=LyLw(c1[1],c1[2]); l2=LyLw(c2[1],c2[2]);
  A=l1[1]*l1[2]-th^2*c1[3]^2; C=l2[1]*l2[2]-th^2*c2[3]^2;
  Bq=l1[1]*l2[2]+l2[1]*l1[2]-2*th^2*c1[3]*c2[3];
  disc=Bq^2-4*A*C; if(disc==0, return([0,"tangent"]));
  if(A==0, roots=if(C==0,[[one,0*one],[0*one,one]],[[one,0*one],[C,-Bq]]),
    if(!issquare(disc,&sq), error("no square root"));
    roots=[[(-Bq+sq)/(2*A),one],[(-Bq-sq)/(2*A),one]]);
  for(k=1,2, my(c=roots[k][1]*c1+roots[k][2]*c2,l=LyLw(c[1],c[2]),u,r,pt);
    if(l[2]==0, return([0,"Lw"]));
    u=th*c[3]/l[2]; r=(c[5]+u*c[4])/l[2];
    if(r^2!=subst(Phi,'v,u^2), error("incidence point not on D_s"));
    if(r==0, open=0);
    pt=[kk^2*(al*u^2+be/3),kk^3*al*r];
    if(!ellisoncurve(E,pt), error("rho does not land on R_t"));
    tot=elladd(E,tot,pt));
  [1,tot,open] };
\\ f_ab for labels a != b (1-based): every available expression, asserted to agree
HAB = matrix(6,6,a,b, if(a==b,[],select(h->h[5]==a&&h[6]==b,A5)));
fab(a,b,L) = { my(val=0,got=0,r);
  for(k=1,#HAB[a,b], r=f45([pull(HAB[a,b][k],L[1]),pull(HAB[a,b][k],L[2])]);
    if(r[1], if(got&&val!=r[2], error("two expressions of f_ab disagree")); val=r[2]; got=1; ncmp++));
  for(k=1,#HAB[b,a], r=f45([pull(HAB[b,a][k],L[1]),pull(HAB[b,a][k],L[2])]);
    if(r[1], r=ellneg(E,r[2]); if(got&&val!=r, error("two expressions of f_ab disagree")); val=r; got=1; ncmp++));
  if(got,[1,val],[0]) };
ncmp=0; ntri=0; route="";
fi5(i,L) = { my(r=fab(i,6,L),r1,r2);
  if(r[1], route=concat(route,"d"); return(r[2]));
  for(j=1,5, if(j!=i, r1=fab(i,j,L); r2=fab(j,6,L);
    if(r1[1]&&r2[1], ntri++; route=concat(route,"c"); return(elladd(E,r1[2],r2[2])))));
  error("f_i5 not computable") };
frobpt(Q) = if(#Q==1,Q,[frob(Q[1]),frob(Q[2])]);

\\ ---- optional line data (LOUT a path): every fixed line with its five edge values
\\ an element sum c_i zK^i of F_{P^N2} = F_P[zK]/(modulus) is written as the integer sum c_i P^i
encff(e) = { my(q=e.pol); if(type(q)=="t_POL", sum(i=0,poldegree(q),(polcoef(q,i)%p)*p^i), q%p) };
encpt(Q) = if(#Q==1, "O", Str(encff(Q[1]),",",encff(Q[2])));
encvec(v) = { my(s=Str(v[1])); for(i=2,#v, s=Str(s,",",v[i])); s };
LDATA = type(LOUT)=="t_STR";
{ if(LDATA,
  if(REP=="014532", write(LOUT, "# Fixed lines of gF on the Fano surface S_s, s^2 = 40 in F_{47^2} (the root\n# with NEG=0 of conjcert.gp), with their edge values f_i5(L); written by conjcert.gp and\n# checked by replay47.sh, which regenerates this text and compares it with the decompressed file.\n# Format: see verification/README.md, section on the published fixed-line data."));
  write(LOUT, "case p=", p, " t=", T, " g=", REP, " n=", n, " field_degree=", N2,
    " modulus=", encvec(Vecrev(lift(zK.mod))), " s=", encff(s), " lines=", nlines);
  for(j=1,5, write(LOUT, "basis ", encvec(apply(encff,Bp[j]))))); }

\\ ---- sums, swap relation, triangle relation, incidence open
{ my(sig=vector(5,i,[0]),nopen=0,sw_t=0,sw_minus=0,sw_plus=0,sep=0,tri_t=0,tri_bad=0,firstval=0);
  for(il=1,nlines, my(L=liftline(LINES[il]),vals=vector(5),r);
    for(k=1,2, if(act(g,apply(frob,L[k]))!=L[k], error("line not fixed by gF")));
    if(cubicK(L[1])!=0||cubicK(L[2])!=0||cubicK(L[1]+L[2])!=0||cubicK(L[1]+2*L[2])!=0, error("line not on V_s"));
    r=f45(L); if(r[1]&&r[3], nopen++);
    route=""; for(i=1,5, vals[i]=fi5(i,L); sig[i]=elladd(E,sig[i],vals[i]));
    if(LDATA, write(LOUT, encvec(LINES[il][1]), " ", encvec(LINES[il][2]), " ",
      encpt(vals[1]), " ", encpt(vals[2]), " ", encpt(vals[3]), " ", encpt(vals[4]), " ",
      encpt(vals[5]), " ", route));
    \\ swap relation at a fixed line: F_R f_{i5}(L) = - f_{g(i),g(5)}(L), right side by the recipe
    for(i=1,5, r=fab(g[i],g[6],L);
      if(r[1], sw_t++;
        if(frobpt(vals[i])==ellneg(E,r[2]), sw_minus++);
        if(frobpt(vals[i])==r[2], sw_plus++)));
    if(il==1, firstval=vals[1], if(ellmul(E,elladd(E,vals[1],ellneg(E,firstval)),120)!=[0], sep++));
    \\ triangle relation on two triples of each orbit
    my(trip=[[1,2,3],[1,2,6],[2,4,6],[3,4,5]]);
    for(k=1,#trip, my(x=fab(trip[k][1],trip[k][2],L),y=fab(trip[k][2],trip[k][3],L),w=fab(trip[k][3],trip[k][1],L));
      if(x[1]&&y[1]&&w[1], tri_t++; if(elladd(E,elladd(E,x[2],y[2]),w[2])!=[0], tri_bad++))));
  \\ traces to F_p and chi
  my(e=if(nR%7==0&&nR%49!=0,(nR/7)*lift(1/Mod(nR/7,7)),0),T1=0,logs=vector(5),trp=vector(5),in_k2=1,tw=vector(5));
  for(i=1,5, if(frobpt(frobpt(sig[i]))!=sig[i], in_k2=0));
  if(nR%7==0&&nR%49!=0,
    for(x=0,p-1, if(T1==0, my(y2=Mod(x^3+RA*x+RB,p),y); if(issquare(y2,&y),
      my(q=ellmul(Ep,[Mod(x,p),y],e)); if(q!=[0], T1=q))));
    for(i=1,5, my(q=elladd(E,sig[i],frobpt(sig[i])),qp,c);
      qp=if(#q==1,[0],[Mod(tofp(q[1]),p),Mod(tofp(q[2]),p)]);
      trp[i]=if(#qp==1,"O",lift(qp));
      qp=ellmul(Ep,qp,e); c=-1;
      for(cc=0,6, if(ellmul(Ep,T1,cc)==qp, c=cc)); if(c<0, error("log"));
      logs[i]=c),
    logs="none"; T1="none");
  write(OUT, "{\"p\":",p,",\"t\":",T,",\"rep\":\"",REP,"\",\"neg\":",NEG,",\"order\":",n,
    ",\"field_degree\":",N2,",\"scalars_ok\":",scalars_ok,",\"trace\":",tra,",\"order_R\":",nR,
    ",\"points_in_hyperplane\":",#PTS,",\"fixed_lines\":",nlines,",\"lefschetz\":",lefschetz(tra),
    ",\"incidence_open_lines\":",nopen,",\"sigma_in_k2\":",in_k2,
    ",\"swap_tested\":",sw_t,",\"swap_minus\":",sw_minus,",\"swap_plus\":",sw_plus,",\"separating\":",sep,
    ",\"triangle_tested\":",tri_t,",\"triangle_failures\":",tri_bad,
    ",\"agreeing_expressions\":",ncmp,",\"triangle_routes\":",ntri,
    ",\"T1\":",if(type(T1)=="t_STR","null",lift(T1)),",\"e\":",e,
    ",\"trace_points\":",trp,",\"log\":",if(type(logs)=="t_STR","null",logs),"}"); }
quit
