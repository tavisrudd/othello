check()={
  my(E,P,red,r,F,Q);
  E=ellinit([0,1,0,-1933,32263]);
  P=[27,22]; red=ellglobalred(E);
  if (!ellisoncurve(E,P) || red[1]!=4400 || elllocalred(E,5)[4]!=1 || elllocalred(E,11)[4]!=3,error("local data"));
  r=ellrank(E);if(r[1]!=1 || r[2]!=1,error("rank bounds"));
  print("minimal twist [0,1,0,-1933,32263]; conductor 4400; c5=1; c11=3; rank bounds 1,1");
  F=ellinit([0,1,0,-1933,32263],257);Q=ellmul(F,P,48);
  if (lift(Q)!=[35,235] || ellcard(F)!=240 || ellmul(F,Q,5)!=[0],error("calibration"));
  print("q=257 twist order 240; [48]P=(35,235) has order 5");
};
iferr(check(), err, print(err); quit(1));
quit(0);
