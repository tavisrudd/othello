E=ellinit([0,-1,0,-77,289]);
target=vector(28,i,lift(Mod(i,29)^(-5)+Mod(i,29)^6));
forprime(q=3,2^26,if(q==11||q==29,next);a=q+1-ellcard(E,q);if((a*q%29*lift(Mod(q,29)^4)-1-lift(Mod(q,29)^11))%29==0,print(q," ",a)))
quit
