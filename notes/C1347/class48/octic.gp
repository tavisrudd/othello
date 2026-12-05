E=ellinit([0,-1,0,-77,289]);
jvalue=E.j;
p8=(t^2+13*t+49)*(t^2+5*t+1)^3-jvalue*t;
{
  my(K=bnfinit(polredabs(denominator(content(p8))*p8),1));
  if(K.disc!=-2^4*7^7*11^6 || K.sign!=[2,3],error("wrong octic"));
  if(K.no!=1 || bnfcertify(K)!=1,error("octic class group"));
  print("octic_degree=8 class_number=",K.no," bnfcertify=1");
}
