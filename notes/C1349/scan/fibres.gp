read("notes/C1349/scan/model.gp");

report(u) = {
  my(z = parameter(u), E = curve(z), G = ellglobalred(E), M = ellminimalmodel(E));
  my(L5 = lfunsympow(M,5));
  if(parameter(27/u) != 729/z, error("Fricke parameter identity failed"));
  if(E.j != (z+27)*(z+243)^3/z^3, error("j identity failed"));
  if(E.disc != 2^12*3^12*z^3*(z+27)^2*(z-5)^6, error("discriminant identity failed"));
  if(9*(5*z-729)/(z^2*(z-5)) != (3*u/z)^2, error("reciprocal twist identity failed"));
  print(u, "\t", z, "\t", G[1], "\t", L5[5], "\t", L5[6], "\t", M[1..5], "\t", E.j, "\t", G[4], "\t", vector(matsize(G[4])[1],k,G[5][k][2]));
};
for(b=1,256,for(a=1,256,if(gcd(a,b)==1,report(a/b))));
quit;
