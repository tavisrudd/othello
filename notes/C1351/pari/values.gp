default(parisizemax, 1000000000);
default(threadsizemax, 1000000000);
Ea(a) = my(c=a^2-4); ellinit([0, 2*a^2-4*a, 0, c^2, 0]);
default(realprecision, 40);
{
foreach([5/2, 6, 4/3], t, a=(2*t^2+5)/(t^2-1); E=ellminimalmodel(Ea(a));
  L=lfuninit(lfunsympow(E,3),[2,0,0],2);
  print("t=",t," model=",E[1..5]," L(2)=",lfun(L,2)," L'(2)=",lfun(L,2,1)," L''(2)=",lfun(L,2,2), " chk=", lfuncheckfeq(L));
)
}
