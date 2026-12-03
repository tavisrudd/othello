\\ Two distinct symplectic pairs suffice to test the degree-four coordinates.
\\ Run with PARI/GP: gp -fq saturation.gp
flatten(T) = concat(Vec(T));
smith(M) = vecsort(select(x -> x != 0, matsnf(mathnf(M~))));

check(A) = {
  my(d = matsize(A)[1], powers = vector(d, i, A^(i-1)));
  my(basis = matrix(d^2, d, k, i, flatten(powers[i])[k]));
  if(!polisirreducible(Mod(1,2)*charpoly(A)), error("reducible polynomial"));
  if(smith(basis) != vector(d, i, 1), error("power basis is not saturated"));
  my(n = d*(d+1)/2, classes = matrix(d^4, n), col = 0);
  for(i=1, d, for(j=i, d,
    col++;
    for(a=1, d^2, for(b=1, d^2,
      my(value = basis[a,i]*basis[b,j]);
      if(i != j, value += basis[a,j]*basis[b,i]);
      classes[(a-1)*d^2+b,col] = value))));
  my(divisors = smith(classes), parity = matrix(d,d,k,i,powers[i][k,k]));
  my(rank2 = matrank(Mod(parity,2)));
  if(divisors != vector(n, i, 1) || rank2 != d, error("lattice check failed"));
  print("d=",d,"  Smith=",divisors,"  parity_rank=",rank2);
};

run() = {
  check(Mat(1));
  check([0,1;1,1]);
  check([0,0,1;0,1,1;1,1,0]);
  check([0,0,0,1;0,0,1,0;0,1,0,1;1,0,1,1])
};
iferr(run(), err, print(err); quit(1));
