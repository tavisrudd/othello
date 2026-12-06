parameter(u) = (5*u^2-729)/(u^2-5);

fibre(u) = {
  my(z=parameter(u), d=z-5);
  my(E=ellinit([-27*d^2*(z+27)*(z+243),54*d^3*(z+27)*(z^2-486*z-19683)]));
  my(M=ellminimalmodel(E), L=lfunsympow(M,5));
  [u,M[1..5],ellglobalred(M)[1],L[5],L[6]]
};

seed = fibre(7);
second = fibre(78/25);
lead = fibre(3/2);
if(seed != [7,[0,-1,0,-77,289],176,659664896,1],print("seed metadata differs: ",seed);quit(1));
if(second != [78/25,[0,0,0,17469648,186152025096],71159589961920,53442737711075624540604121314801229513915890892800000,1],print("second-fibre metadata differs: ",second);quit(1));
if(lead != [3/2,[0,0,0,-3024,-26136],150336,317499070821433344,1],print("additional fibre metadata differs: ",lead);quit(1));
print("[u, minimal Weierstrass coefficients, elliptic conductor, Sym^5 conductor, Sym^5 root number]");
print(seed);
print(second);
print(lead);
quit;
