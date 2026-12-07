\\ C1378: non-square residues w with 7 || #R_w(F_p), scalar conditions, p = 2 mod 3, p != 1 mod 7
RAB(t) = my(d=t-5); [-27*d^2*(t+3)*(t+27), 54*d^3*(t+27)*(t^2+18*t-27)];
{ forprime(p=11,PMAX, if(p%3==2 && p%7!=1,
  for(w=1,p-1, if(kronecker(w,p)==-1 && (w*(w+27)*(w-5)*(w+3))%p!=0,
    my(n=ellcard(ellinit(Mod(RAB(w),p)))); if(n%7==0 && n%49!=0, print(p," ",w," 0")))))); }
quit
