\\ PARI/GP 2.17.3. Run through check.py, which checks the debug transcript.
check(t) = if(!t,error("check failed"));
check(version()==[2,17,3]);
b(j)=48828125*j^3-2905405697713962414326169600*j^2-1103478004447658994263213998080*j-247046233292997838215327351046144;
c=12288000;
K=bnfinit(x^3-2,1);
check(bnfcertify(K) && K.no==1 && K.disc==-108);
print("field ",K.fu);
{
for(i=1,4,
  d=[1,-3,-31,93][i];
  f=d*x^3*b(1/x-c); a=polcoef(f,3);
  E=ellinit([0,polcoef(f,2),0,a*polcoef(f,1),a^2*polcoef(f,0)]);
  e=ellminimalmodel(E,&V);
  check(elltors(e)[1]==1);
  print("twist ",d," ",vector(5,k,e[k]));
  if(d==1,
    setrand(1); T=ell2cover(e); check(#T==3);
    p=47; r=a/Mod(c+41,p);
    check(E.disc%p && ! (b(41)%p) && r==45 && ellisoncurve(E,[r,0]));
    for(m=1,3,
      print("basis ",T[m][1]);
      k=[1,1,0][m]; z=subst(T[m][1],x,Mod(k,p));
      check(z && issquare(z));
      Z=ellchangepointinv(subst(subst(T[m][2],x,Mod(k,p)),y,sqrt(z)),V);
      check(ellisoncurve(E,Z) && kronecker(lift(Z[1]-r),p)==-1);
      print("local47 ",[k,lift(z),lift(Z[1]),lift(Z[2]^2)])
    );
    check(kronecker(lift(-5*r),p)==-1);
    p=41; r=a/Mod(c+5,p);
    check(E.disc%p && ! (b(5)%p) && r==19 && ellisoncurve(E,[r,0]));
    for(m=1,3,
      k=[0,0,2][m]; z=subst(T[m][1],x,Mod(k,p));
      check(z && issquare(z));
      Z=ellchangepointinv(subst(subst(T[m][2],x,Mod(k,p)),y,sqrt(z)),V);
      check(ellisoncurve(E,Z) && kronecker(lift(Z[1]-r),p)==[1,-1,1][m]);
      print("local41 ",[k,lift(z),lift(Z[1]),lift(Z[2]^2)])
    );
    check(kronecker(lift(-5*r),p)==-1)
  );
  setrand(1); default(debug,2); R=ellrank(e); default(debug,0);
  print("rank ",R[1..3]);
  if(d==-3,
    t=1728+c; y0=sqrtint(d*t*b(1728));
    G=[a/t,a*y0/t^2]; check(ellisoncurve(E,G));
    for(k=1,2,
      p=[7,263][k]; check(E.disc%p);
      F=ellinit(E,p); n=ellorder(F,G);
      check([ellcard(F),n]==[[5,5],[282,47]][k]);
      print("index ",[p,ellcard(F),n])
    );
    for(k=1,4,
      p=[83,557,59,71][k]; check(E.disc%p);
      F=ellinit(E,p); n=ellorder(F,G); js=List([-c%p]);
      for(l=1,n-1, M=ellmul(F,G,l);listput(js,lift(a/M[1]-c)));
      print("reduce ",[p,ellcard(F),Vec(js)])
    )
  )
)
}
print("complete")
