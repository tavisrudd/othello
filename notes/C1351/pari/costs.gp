Ea(a) = my(c=a^2-4); ellinit([0, 2*a^2-4*a, 0, c^2, 0]);
T = [3/2, 10/3, 9/2, 11/10, 10/17, 4/3, 1/8, 5/9, 5/2, 6, 2];
{
for(i=1,#T, t=T[i]; a=(2*t^2+5)/(t^2-1); E=ellminimalmodel(Ea(a));
  L=lfunsympow(E,3);
  default(realprecision, 50); c50=lfuncost(L,[2,0,0],4);
  default(realprecision, 100); c100=lfuncost(L,[2,0,0],4);
  print("t=",t," N=",L[5]," cost50=",c50," cost100=",c100);
)
}
\\ 176c2 Sym^5 calibration
E=ellinit([0,-1,0,-77,289]); L=lfunsympow(E,5);
default(realprecision, 50); print("176c2 sym5 N=",L[5]," cost50=",lfuncost(L,[3,0,0],2));
