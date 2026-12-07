\\ C1378: certificate conditions (1), (2: scalar part), (3), (5) at a conjugate residue, from
\\ Definition def:certificate / def:good-residue and machinery.tex (quartic Q_J, forward map f).
\\ Globals: P, W, OUT.
p=P; w=W;
RAB(t) = my(d=t-5); [-27*d^2*(t+3)*(t+27), 54*d^3*(t+27)*(t^2+18*t-27)];
J3(t) = (t+27)*(t+3)^3/t;
tr(t) = p+1-ellcard(ellinit(Mod(RAB(t),p)));
gbar(t) = { my(X='X,J=Mod(J3(Mod(t,p)),p),Q=(X+27)*(X+243)^3-J*X^3,q=divrem(Q,X-Mod(729,p)/t));
  if(q[2]!=0, error("Fricke")); q[1] };
fwd(t) = { my(r=polrootsmod(lift(gbar(t)),p)); if(#r!=1, error("not exactly one rational root at ",t)); lift(r[1]) };
a = tr(w);
c1 = (p>=5 && p!=7 && p%3==2);
nonsq = (kronecker(w,p)==-1);
scal = (w*(w+27)*(w-5)*(w+3))%p!=0;
\\ (T): 3 | a, a != 0, no curve over F_p with j = 1728 has trace a
tr1728 = Set(vector(p-1,c,p+1-ellcard(ellinit([Mod(c,p),Mod(0,p)]))));
c3 = (a%3==0 && a!=0 && !setsearch(tr1728,a));
\\ cycle of f through w, predecessor, siblings
cyc=List([w]); x=fwd(w); while(x!=w, listput(cyc,x); x=fwd(x); if(#cyc>p, error("no return")));
cyc=Vec(cyc); u=cyc[#cyc]; if(fwd(u)!=w, error("predecessor"));
{ my(gu=gbar(u),r=polrootsmod(lift(gu),p),quad,z,rts,cnt=List());
  quad=lift(gu)/('X-lift(r[1])); quad=Mod(quad,p);
  if(#polrootsmod(lift(quad),p)!=0, error("siblings rational"));
  z=ffgen(p^2,'z); rts=factor(lift(quad)*z^0)[,1];
  if(#rts!=2, error("sibling factor"));
  for(i=1,#rts, my(sb=-polcoef(rts[i],0)); listput(cnt, ellcard(ellinit(RAB(sb)))));
  sibcounts=Vec(cnt); }
target = p^2+1+(a^2-2*p);
c5 = (#sibcounts==2 && sibcounts[1]==target && sibcounts[2]==target);
{ write(OUT,"{\"p\":",p,",\"w\":",w,",\"cond1\":",c1,",\"nonsquare\":",nonsq,",\"scalars\":",scal,
 ",\"trace\":",a,",\"order_R\":",p+1-a,",\"seven_divides_order\":",(p+1-a)%7==0,",\"p_mod_7\":",p%7,
 ",\"traces_j1728\":",Vec(tr1728),",\"cond3_T\":",c3,
 ",\"cycle\":",cyc,",\"cycle_traces\":",apply(tr,cyc),",\"cycle_squares\":",apply(t->kronecker(t,p),cyc),
 ",\"predecessor\":",u,",\"sibling_counts\":",sibcounts,",\"sibling_target\":",target,",\"cond5\":",c5,"}"); }
quit
