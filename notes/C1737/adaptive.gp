E=ellinit([0,-1,0,-77,289]);
target=vector(28,i,lift(Mod(i,29)^(-5)+Mod(i,29)^6));
forprime(q=3,2^26,if(q==11||q==29,next);a=ellap(E,q);if(a%29==target[q%29],print(q," ",a)))
quit
