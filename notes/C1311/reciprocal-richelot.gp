\\ Exact identities in the published genus-two chart and separable Frobenius rows.
require(ok, msg) = if(!ok, error(msg));
ab(w) = [-32*(1-w)^4/((1+w)^2*(1+3*w)^3), 8*(1-3*w)*(1-w)^2/((1+3*w)*(1+w)^2)];
sext(a,b) = Polrev([-(a+b+24),10*(b-8),5*(3*a+13*b-8),-10*(b-8)*(b+2),-5*(15*a+6*b^2+19*b-56),2*(b-8)*(b^2+9*b-11),5*(25*a+b^3+6*b^2-13*b+8)]);
transform(f,num,den) = sum(i=0,6,polcoef(f,i)*num^i*den^(6-i));
quotient_j(c) = {
  my(a=c[1],b=c[2],d=c[3],e=c[4]);
  my(dis=b^2*d^2-4*b^3*e-4*a*d^3-27*a^2*e^2+18*a*b*d*e);
  256*(d^2-3*b*e)^3/(e^2*dis)
};
check_fourier() = {
  my(z=Mod(y,polcyclo(5,y)),root=1+2*(z+1/z),h,l,A,B,C,D,E,P,Q);
  my(co=[-20,5-15*root,5+15*root,5*(1+root)/2,5*(1-root)/2]);
  \\ Each variable has degree at most three. Four values per coordinate certify the identities.
  forvec(v=vector(5,i,[0,3]), h=v[1]; l=vector(5,j,h+sum(k=1,4,v[k+1]*z^((j-1)*k)));
    P=(-5*h)^3+sum(j=1,5,l[j]^3);
    Q=sum(j=0,4,(-5*h)*l[j+1]*l[(j+1)%5+1]+l[j+1]*l[(j+1)%5+1]*l[(j+3)%5+1]);
    [A,B,C,D,E]=[h^3,h*v[2]*v[5],h*v[3]*v[4],v[2]^2*v[4]+v[5]^2*v[3],v[3]^2*v[2]+v[4]^2*v[5]];
    require(P==[-120,30,30,15,15]*[A,B,C,D,E]~ && Q==co*[A,B,C,D,E]~,"Fourier chart"));
};
check_family() = {
  my(w='w,co=ab(w),f=sext(co[1],co[2]),h,k,d=Mod(y,y^2-5),c,j,u,v);
  my(A=-20,B=5*(1-3*w),C=5*(1+3*w),D=5*(1+w)/2,E=5*(1-w)/2);
  my(beta=C/(2*E),gamma=D*beta/(2*E),scale=E*gamma^2*beta);
  require([A,B*beta^2,C*gamma^2,D*beta^2*gamma,E*gamma^2*beta]/scale==[co[1],co[2],2,2,1],"normalization");
  h=transform(f,w+1,(1-w)*x-2*w);
  require(transform(h,5,x)==125*h,"branch involution");
  k=transform(h,d*(1+x),1-x);
  require(vector(3,i,polcoef(k,2*i-1))==[0,0,0],"bielliptic quotient");
  c=vector(4,i,polcoef(k,2*i-2));
  j=(3*w^2+5)^3*(27*w^2+5)/(5*w^6);
  require(quotient_j(c)==j && quotient_j(Vecrev(c))==j,"elliptic periods");
  require(j==subst((x+27)*(x+3)^3/x,x,5/w^2),"root period");
  u=c[2]*c[3]/(c[1]*c[4]);
  v=c[3]^3/(c[1]*c[4]^2)+c[2]^3/(c[1]^2*c[4]);
  require(u==9-j/256 && v==9*(u-3) && v^2!=4*u^3,"Shaska-Voelklein component");
};
gluing_ratio(a,b) = {
  my(da=vector(3,i,a[(i+1)%3+1]-a[i%3+1]),db=vector(3,i,b[(i+1)%3+1]-b[i%3+1]));
  sum(i=1,3,da[i]^2/db[i])/sum(i=1,3,a[i]*db[i])
};
check_self_gluing() = {
  my(f=y^3-169*y+845,r=Mod(y,f),s=-3*r^2-23*r+338);
  my(a=[r,s,-r-s],b=[s,-r-s,r],ratio,p,squared=x^3-66*x^2-69*x-1);
  require(#Set(a)==3 && vector(3,i,subst(f,y,a[i]))==[0,0,0],"conjugate elliptic roots");
  ratio=gluing_ratio(b,a)/gluing_ratio(a,b);
  p=prod(i=1,3,x^2+ratio*subst(deriv(f,y),y,b[i])/subst(deriv(f,y),y,a[i]));
  require(p==subst(squared,x,x^2),"Howe-Leprevost-Poonen graph sextic");
  p=subst(squared,x,x^2);
  require(polisirreducible(squared) && poldisc(squared)==4563^2,"cyclic cubic quotient");
  require(poldisc(p)%31 && vecsort(apply(poldegree,factormod(p,31)[,1]~))==[1,1,2,2],"order-two Frobenius");
  require(polgalois(p)[1..2]==[12,1],"independent sextic group check");
  print("Self-gluing of 676D1: cubic in x^2 [1,-66,-69,-1], sextic group A4.");
};
check_row(p,w,expected) = {
  my(W=Mod(w,p),u=5/(27*W),rows=[W,u],f,co,pattern);
  require(p%5==1 && W^2==Mod(-5,p)/11 && u^2==Mod(-55,p)/729,"marked reciprocal parameters");
  for(i=1,2,co=ab(rows[i]); f=sext(co[1],co[2]);
    require(co[1]*(co[1]+co[2]-1)*(co[2]-8)!=0 && poldegree(f)==6 && poldisc(f)!=0,"bad reduction");
    pattern=vecsort(apply(poldegree,factor(f)[,1]~));
    require(pattern==expected,"unexpected Frobenius"));
  print("p=",p," w=",lift(W)," reciprocal=",lift(u)," both ",expected);
};
main() = {
  check_fourier(); check_family();
  print("Fourier coefficients, VGY normalization, v -> 5/v and both quotient j maps verified.");
  print("Shaska-Voelklein invariants: u=9-j/256, v=9*(u-3).");
  check_self_gluing();
  check_row(31,15,[3,3]); check_row(311,58,[1,1,1,1,1,1]); check_row(401,6,[1,1,2,2]);
};
iferr(main(),err,print(err);quit(1));
