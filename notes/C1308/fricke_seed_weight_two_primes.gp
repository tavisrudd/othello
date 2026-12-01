\\ Emit p, a, b for the Hecke coefficient a+b*sqrt(3) of the native twist.
coeffA(z) = -1114818010324069 + 114984698156020*z;
coeffB(z) = -20259948540320346247447 + 2089654137259623387915*z;
model(z) = ellinit([0,1,0,coeffA(z),coeffB(z)]);
ordinate_square(x,z) = x^3 + x^2 + coeffA(z)*x + coeffB(z);
fricke_scale(z) = 14417 + 1487*z;

\\ Return the x image and the multiplier of y, from model(-z) to model(z).
isogeny(x,z) = {
  my(k=(-43051625-4440436*z)/3, dx=x-k);
  if(!dx,return([]));
  my(u=fricke_scale(z), shift=(415699774+42876158*z)/3);
  my(slope=3*k^2+2*k+coeffA(-z), kernel_y2=ordinate_square(k,-z));
  [(x+2*slope/dx+4*kernel_y2/dx^2-shift)/u^2,
   (1-2*slope/dx^2-8*kernel_y2/dx^3)/u^3];
};

check_model() = {
  my(z=Mod('t,'t^2-94), x='x, forward=isogeny(x,-z));
  if(ordinate_square(forward[1],-z)!=ordinate_square(x,z)*forward[2]^2,
     error("Invalid conjugate isogeny"));
  my(back=isogeny(forward[1],z), triple=ellxn(model(z),3,'x));
  if(back[1]!=triple[1]/triple[2] || fricke_scale(z)*fricke_scale(-z)!=3,
     error("Fricke square differs from [3]"));
};

signed_inert(p) = {
  my(z=ffgen('x^2-Mod(94,p),'z), curve=model(z), trace2=ellap(curve));
  my(magnitude);
  if(!issquare((trace2+2*p)/3,&magnitude) || type(magnitude)!="t_INT",
     error("Nonintegral trace at ",p));
  if(!magnitude,return(0));
  \\ Fricke-Frobenius squares to [3] on points defined over F_(p^2).
  for(i=0,2*p-1,
    my(x=z*(1+i\p)+(i%p), roots=ellordinate(curve,x));
    if(!#roots,next);
    my(point=[x,roots[1]], image=isogeny(x^p,z));
    if(!#image,next);
    my(conjugate=[image[1],roots[1]^p*image[2]]);
    if(!ellisoncurve(curve,conjugate),error("Fricke image off curve at ",p));
    my(lhs=ellmul(curve,conjugate,3*magnitude), rhs=ellmul(curve,point,3*(p+1)));
    if(lhs==ellneg(curve,lhs),next);
    if(lhs==rhs,return(magnitude));
    if(ellneg(curve,lhs)==rhs,return(-magnitude));
    error("Trace mismatch at ",p);
  );
  error("Ambiguous sign at ",p);
};

coefficient(p) = {
  if(p==2 || p==7 || p==11 || p==47,return([0,0]));
  if(p==349,return([-1,0]));
  if(kronecker(94,p)==1,return([ellap(model(sqrt(Mod(94,p)))),0]));
  [0,signed_inert(p)];
};

bound_from_env(name,fallback) = {
  my(s=getenv(name));
  if(!s,return(fallback));
  my(chars=Vecsmall(s));
  if(vecmin(chars)<48 || vecmax(chars)>57,error("Invalid decimal bound: ",name));
  fromdigits(vector(#chars,i,chars[i]-48));
};

emit_interval() = {
  my(low=bound_from_env("FRICKE_PRIME_LOW",2), high=bound_from_env("FRICKE_PRIME_HIGH",2000000));
  if(low>high || low<1,error("Invalid prime interval"));
  check_model();
  forprime(p=low,high,
    my(row=coefficient(p));
    print(p," ",row[1]," ",row[2]);
  );
};
iferr(emit_interval(),err,warning(err);quit(1));
