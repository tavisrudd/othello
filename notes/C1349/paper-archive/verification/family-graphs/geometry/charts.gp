\\ All inputs have characteristic above three. Coefficients are in F_p.
check(test, message) = if(!test, error(message));
cubic(a,b,x,y,w,t) = {
  t*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b)
    +(3*a-t*b)*x^2+(t*a+(t+3)*b)*y^2+2*t*x*y*w-((t+3)*a+3*b)*w^2
};
forms(row,t) = {
  my(a=(row[1]+row[2])/2,b=(row[3]+row[4])/2);
  [t*a+(t+3)*b,-(t+3)*a-3*b,t*(row[1]-row[2])/2,
   (row[3]-row[4])/2,(row[5]-row[6])/2]
};
move(row,g) = vector(6,i,row[select(j -> g[j]==i,[1..6],1)[1]]);
chart(p,f,k,t,curve,g) = {
  my(base1=[0,0,1,-1,0,0],base2=[0,0,0,0,1,-1]);
  my(r1=move(base1,g),r2=move(base2,g));
  my(r=r1+v*r2,a=(r[1]+r[2])/2,b=(r[3]+r[4])/2);
  check(cubic(a,b,(r[1]-r[2])/2,(r[3]-r[4])/2,(r[5]-r[6])/2,t)==0,
        "test line is not on cubic");
  my(n=Mat([forms(r1,t)~,forms(r2,t)~])~, m=n[,1..2]);
  check(matdet(m)!=0,"chart has a point at infinity");
  n=m^-1*n;
  my(q=v*n[1,3]+n[2,3],y=v*n[1,4]+n[2,4],w=v*n[1,5]+n[2,5]);
  my(h=q^2-v, disc=poldisc(h));
  check(poldegree(h)==2 && disc!=0 && poldegree(gcd(h,f))==0,"incidence lacks two unramified points");
  my(chord=(w+q*y)%h,alpha=polcoef(f,3),beta=polcoef(f,2));
  check((chord^2-f)%h==0,"chord misses incidence points");
  my(third=(polcoef(chord,1)^2-beta)/alpha+polcoef(h,1)/polcoef(h,2));
  my(chord_point=[k^2*(alpha*third+beta/3),-k^3*alpha*subst(chord,v,third)]);
  my(field=ffgen(ffinit(p,2),'j));
  my(roots=polrootsmod(h,field), points=vector(2,i,
    [k^2*(alpha*roots[i]+beta/3),k^3*alpha*subst(w+q*y,v,roots[i])]));
  check(#roots==2 && ellisoncurve(curve,chord_point),"invalid chord output");
  my(extension=ellinit([curve.a4,curve.a6],field));
  check(ellisoncurve(extension,points[1]) && ellisoncurve(extension,points[2]),
        "invalid incidence points");
  check(elladd(extension,points[1],points[2])==chord_point,"chord and incidence disagree");
  [lift(disc),lift(chord_point)]
};
marking(p,s,root) = {
  my(S=Mod(s,p),Z=S^2,t=6/(S-1),m=t^2+3*t+9,k=18*(Z+3)/(S-1));
  check(t*m*k!=0,"bad chart denominator or scale");
  my(a=(-3*v-t-3)/m,b=((t+3)*v+t)/m);
  check(t*a+(t+3)*b==v && -(t+3)*a-3*b==1,"incorrect conic coordinates");
  my(f=-cubic(a,b,0,0,0,t)-(3*a-t*b)*v/t^2);
  my(alpha=polcoef(f,3),beta=polcoef(f,2),gamma=polcoef(f,1),delta=polcoef(f,0));
  check(alpha*delta*poldisc(f)!=0,"singular genus-two cover");
  my(reverse=delta*v^3+gamma*v^2+beta*v+alpha);
  check(poldisc(reverse)!=0,"singular second elliptic quotient");
  check(k^4*(alpha*gamma-beta^2/3)==root[1]
        && k^6*(alpha^2*delta-beta*alpha*gamma/3+2*beta^3/27)==root[2],
        "root chart coefficient mismatch");
  my(E=ellinit(root,p));
  my(first=chart(p,f,k,t,E,[1,3,2,5,4,6]),second=chart(p,f,k,t,E,[1,4,2,6,3,5]));
  check(ellsub(E,first[2],second[2])!=[0],"constant edge on test lines");
  [lift(t),lift([delta,gamma,beta,alpha]),lift(poldisc(f)),first,second]
};
