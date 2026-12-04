\\ Character-field construction for y^2+y=x^3-x at 5.
E=ellinit([0,0,1,-1,0]); f=elldivpol(E,5); X=Mod(x,f);
D=4*X^3-4*X+1; m2=(3*X^2-1)^2/D; X2=m2-2*X;
t=-1+2*(3*X^2-1)*(X-X2)/D;
A=-5/2*D*(1+t^2); B=D/2*(-1+t^2+4*t);
g=polresultant(f,lift((y^2-A)^2-5*B^2),x);
F=factor(g)[,1]; print(F);
p=polredbest(F[1]); print("reduced=",p);
out=fileopen("notes/C1332/character-polynomial.txt","w"); filewrite(out,Str(p)); fileclose(out);
quit
