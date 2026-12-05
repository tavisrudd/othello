\\ BST curve E_a: y^2 = (a^2-4)x^3 + (2a^2-4a)x^2 + (a^2-4)x, with a = (2t^2+5)/(t^2-1)
\\ scale: c*y^2 = ... ; put Y=c*y, X=c*x: Y^2 = X^3 + (2a^2-4a) X^2 + c^2 X
Ea(a) = my(c=a^2-4); ellinit([0, 2*a^2-4*a, 0, c^2, 0]);
T = [3/2, 10/3, 9/2, 11/10, 10/17, 4/3, 1/8, 5/9, 5/2, 6, 2];
{
for(i=1,#T, t=T[i]; a=(2*t^2+5)/(t^2-1); E=ellminimalmodel(Ea(a)); G=ellglobalred(E);
  N=G[1]; F=factor(N); kod=vector(#F~,j, elllocalred(E,F[j,1])[2]);
  red=vector(#F~,j, my(p=F[j,1]); if(valuation(N,p)==1, ellap(E,p), "add"));
  Nm=prod(j=1,#F~, if(F[j,2]==1, F[j,1], 1)); Na=N/Nm;
  print("t=",t," a=",a," NE=",F," kod=",kod," ap=",red," N3=",Nm^3*Na^2, " sqrt=", round(sqrt(Nm^3*Na^2*1.)), " j=", E.j);
)
}
