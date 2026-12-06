\\ Independent finite-field check of the two seven-torsion transports.
\\ Run: gp -fq notes/C1368/graph-rank/transport-control.gp

first7(E, p) = {
  for(x0=0,p-1,
    for(y0=0,p-1,
      my(P=[Mod(x0,p),Mod(y0,p)]);
      if(ellisoncurve(E,P) && ellmul(E,P,7)==[0], return(P));
    )
  );
  error("no nonidentity rational seven-torsion point")
};

log7(E, G, P) = {
  for(k=0,6, if(ellmul(E,G,k)==P, return(k)));
  error("transported point is outside the seven-torsion subgroup")
};

rootcurve(t) = {
  my(d=t-5);
  [-27*d^2*(t+3)*(t+27),54*d^3*(t+27)*(t^2+18*t-27)]
};

quotientcurve(t) = {
  my(d=t-5);
  [-27*d^2*(t+27)*(t+243),54*d^3*(t+27)*(t^2-486*t-19683)]
};

runprime(p) = {
  my(z=Mod(-171,p),w=729/z,c=Mod(-1,p)/19,k=Mod(24,p));
  my(az=rootcurve(z),aw=rootcurve(w),aq=quotientcurve(z));
  my(Z=ellinit(az),W=ellinit(aw),Q=ellinit(aq));
  my(T=ellinit([Mod(26136,p),Mod(20555964,p)]));
  my(t=3*(z-5)*(z+27),f=ellisogeny(Z,x-t)[2]);
  my(G=first7(T,p),Hz=first7(Z,p),Hw=first7(W,p));
  my(P,R,iz,iw,lz,lw);
  if(aq != [k^4*T.a4,k^6*T.a6], error("target scaling identity"));
  if(aw != [c^4*aq[1],c^6*aq[2]], error("reciprocal scaling identity"));
  if(ellcard(Z)%7 || ellcard(W)%7 || ellcard(T)%7, error("missing seven-torsion"));
  if(ellcard(T)%49==0 || (p-1)%7==0, error("noneligible target"));
  \\ Check all nonzero multiples, including consistency with the quotient.
  for(i=1,6,
    P=ellmul(Z,Hz,i);
    R=ellisogenyapply(f,P);
    if(!ellisoncurve(Q,R),error("Velu quotient mismatch"));
    R=ellmul(Q,R,9);
    R=[R[1]/k^2,R[2]/k^3];
    if(!ellisoncurve(T,R) || ellmul(T,R,7)!=[0],error("direct image"));
    if(i==1,iz=R; lz=log7(T,G,R), if(R!=ellmul(T,iz,i),error("direct homomorphism")));
    P=ellmul(W,Hw,i);
    R=[P[1]/c^2,P[2]/c^3];
    if(!ellisoncurve(Q,R),error("reciprocal quotient mismatch"));
    R=[R[1]/k^2,R[2]/k^3];
    if(!ellisoncurve(T,R) || ellmul(T,R,7)!=[0],error("reciprocal image"));
    if(i==1,iw=R; lw=log7(T,G,R), if(R!=ellmul(T,iw,i),error("reciprocal homomorphism")));
  );
  print(Strprintf("{\"p\":%d,\"target_generator\":%s,\"z_generator\":%s,\"w_generator\":%s,\"z_image\":%s,\"w_image\":%s,\"z_multiplier\":%d,\"w_multiplier\":%d,\"z_half_trace_multiplier\":%d,\"w_half_trace_multiplier\":%d}",p,Str(lift(G)),Str(lift(Hz)),Str(lift(Hw)),Str(lift(iz)),Str(lift(iw)),lz,lw,(4*lz)%7,(4*lw)%7));
};

runprime(349);
runprime(359);
