\\ PARI/GP 2.17.3. Run from the Othello root.
default(realbitprecision, 176);

cubic(a,b,A,B,C,D,U,V,t) = {
  my(x=A*a+B*b,y=C*a+D*b,w=U*a+V*b);
  t*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b)
    +(3*a-t*b)*x^2+(t*a+(t+3)*b)*y^2+2*t*x*y*w
    -((t+3)*a+3*b)*w^2
};

green(z,tau,n) = {
  my(v=imag(z)/imag(tau),q=exp(2*Pi*I*tau));
  z-=floor(v)*tau;
  v-=floor(v);
  my(w=exp(2*Pi*I*z));
  Pi*imag(tau)*(v^2-v+1/6)-log(abs(1-w))
    -sum(k=1,n,log(abs(1-q^k*w))+log(abs(1-q^k/w)))
};

green_theta(z,tau,n) = {
  my(v=imag(z)/imag(tau),q=exp(2*Pi*I*tau));
  z-=floor(v)*tau;
  v-=floor(v);
  my(theta=2*sum(k=0,n,(-1)^k*exp(Pi*I*tau*(k+1/2)^2)*sin((2*k+1)*Pi*z)));
  my(log_eta=-Pi*imag(tau)/12+sum(k=1,n,log(abs(1-q^k))));
  Pi*imag(tau)*v^2-log(abs(theta))+log_eta
};

{
  my(s=I*sqrt(11), w=27/s,t=6/(w-1),b='b,vars=['A,'B,'C,'D,'U,'V]);
  my(P=[1,2,0,1,1,1]);
  my(F=cubic(1,b,vars[1],vars[2],vars[3],vars[4],vars[5],vars[6],t));
  if(substvec(F,vars,P)!=0 && norml2(Vec(substvec(F,vars,P)))>1e-95,
     error("graph does not lie on the cubic"));
  my(J=matrix(4,6,i,j,polcoef(substvec(deriv(F,vars[j]),vars,P),i-1,b)));
  my(best=0,cols=[]);
  forvec(c=[[1,6],[1,6],[1,6],[1,6]],
    if(c[1]<c[2] && c[2]<c[3] && c[3]<c[4] && abs(matdet(Mat(vector(4,j,J[,c[j]]))))>best,
      cols=c;best=abs(matdet(Mat(vector(4,j,J[,c[j]]))))));
  printf("graph dependent column indices = %Ps, abs det = %.14f\n", cols,best);
  my(E=ellinit([0,-1,0,-77,289]),omega=E.omega[1]);
  my(tau=1/2+abs(imag(E.omega[2]))*I/omega);
  printf("real basis period = %.18f\n",omega);
  printf("period ratio real = %.18f, imaginary = %.18f\n",real(tau),imag(tau));
  my(A=[(465-33*s)/98,(957+418*s)/343],B=[2032/441,-30437/9261]);
  if(!ellisoncurve(E,A) || !ellisoncurve(E,B),error("base chart points are off the curve"));
  my(Q=ellsub(E,B,A),z=ellpointtoz(E,Q)/omega);
  if(abs(ellztopoint(E,z*omega)[1]-Q[1])>1e-40,error("elliptic logarithm check"));
  my(x=green(z,tau,192),y=green(2*z,tau,192));
  my(d=max(abs(x-green(z,tau,128)),abs(y-green(2*z,tau,128))));
  my(e=max(abs(x-green_theta(z,tau,192)),abs(y-green_theta(2*z,tau,192))));
  if(max(d,e)>1e-40,error("theta implementations disagree"));
  printf("lambda(Q) = %.18f\nlambda(2Q) = %.18f\n",x,y);
  printf("Poincare Green value lambda(2Q)-2lambda(Q) = %.18f\n",y-2*x);
  printf("128/192 truncation difference < 1e-40; product/Fourier difference < 1e-40\n");
}
