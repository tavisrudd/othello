E=ellinit([0,0,0,-3024,-26136]); D=elltwist(E,5);
for(i=1,3,p=[2,3,29][i]; g=elllocalred(E,p); print("p=",p," conductor exponent=",g[1]," Kodaira code=",g[2]," elliptic component group=",g[4]));
print("division cubic=",factor(x^3-3024*x-26136));
print("3-lines E=",factor(elldivpol(E,3)));
F=ellinit([0,0,0,-1584,24264]); print("3-lines partner=",factor(elldivpol(F,3)));
print("twist5 minimal=",ellminimalmodel(D)[1..5]," 2-descent=",ellrank(D)[1..3]);
forprime(p=5,17,print("p=",p," ap=",ellap(E,p)));
default(realprecision,55); P=ellperiods(E); print("period check (imaginary then real)=",P);
