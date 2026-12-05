\\ C1350: CM fibres of the reciprocal Fano family E_z (Paper B, sec. 2.2) and the z=27 fibre.
Ez(z) = my(d=z-5); ellinit([0,0,0,-27*d^2*(z+27)*(z+243), 54*d^3*(z+27)*(z^2-486*z-19683)]);
Rz(z) = my(d=z-5); ellinit([0,0,0,-27*d^2*(z+3)*(z+27), 54*d^3*(z+27)*(z^2+18*z-27)]);
jE(z) = (z+27)*(z+243)^3/z^3;
\\ the 13 rational CM j-invariants with discriminants
cmj = [[-3,0],[-12,54000],[-27,-12288000],[-4,1728],[-16,287496],[-7,-3375],[-28,16581375],[-8,8000],[-11,-32768],[-19,-884736],[-43,-884736000],[-67,-147197952000],[-163,-262537412640768000]];
{
for(i=1,#cmj, D=cmj[i][1]; J=cmj[i][2];
  P = numerator((z+27)*(z+243)^3 - J*z^3);
  F = factor(P);
  for(k=1,matsize(F)[1], f=F[k,1]; if(poldegree(f)==1,
     r = -polcoef(f,0)/polcoef(f,1);
     u2 = (5*r-729)/(r-5);
     print("D=",D," j=",J," z=",r," mult=",F[k,2]," u^2=",u2, " u rational? ",issquare(u2), " degenerate? ", r*(r+27)*(r-5)==0)));
  print("  D=",D," nonlinear factor degrees: ", vector(matsize(F)[1],k,poldegree(F[k,1]))));
}
E = Ez(27); Em = ellminimalmodel(E);
print("E_27 minimal a-invariants: ", Em[1..5], "  conductor: ", ellglobalred(Em)[1], "  j: ", Em.j);
print("E_27 rank bounds (ellrank): ", ellrank(Em)[1..2]);
print("E_27 rootno: ", ellrootno(Em), "  analytic rank: ", ellanalyticrank(Em)[1]);
R = ellminimalmodel(Rz(27)); print("R_27 minimal: ", R[1..5], " cond ", ellglobalred(R)[1], " j ", R.j);
print("u at z=27: u^2 = ", (5*27-729)/(27-5));
