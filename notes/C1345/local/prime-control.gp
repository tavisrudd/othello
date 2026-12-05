\\ Independent local coefficient control using exact affine counts and Newton identities.
{
  my(E = ellinit([0,-1,0,-77,289]), Et = ellminimalmodel(ellinit(elltwist(E,-4))));
  my(L = lfunsympow(E,5), coefficients = lfunan(L,47^3));
  my(local = [ellglobalred(E)[1], ellglobalred(Et)[1], valuation(E.j,2), ellap(E,11)]);
  if(local != [176,44,13,1], error("local-model failure"));
  if(L[5] != 659664896 || L[6] != 1 || L[3] != [-2,-1,-1,0,0,1], error("metadata"));
  print("N(E), N(E twisted by -4), v2(j), a11: ", local);
  print("N(Sym5), root number, real Gamma shifts: ", [L[5], L[6], L[3]]);
  for(k=1,3, if(coefficients[2^k] != 0 || coefficients[11^k] != 1, error("bad prime")));
  forprime(p=3,47,
    if(p == 11,next);
    my(t = -sum(x=0,p-1,kronecker(x^3-x^2-77*x+289,p)));
    my(b = vector(3));
    for(k=1,3,
      my(tr = [t,t^2-2*p,t^3-3*p*t][k], det = p^k);
      b[k] = tr^5 - 4*det*tr^3 + 3*det^2*tr;
    );
    my(h = [b[1], (b[1]^2+b[2])/2, (b[1]^3+3*b[1]*b[2]+2*b[3])/6]);
    for(k=1,3,if(h[k]!=coefficients[p^k],error("good prime ",p," power ",k)));
    print("p=",p," trace=",t," Sym5 coefficients at p, p^2, p^3: ",h);
  );
}
