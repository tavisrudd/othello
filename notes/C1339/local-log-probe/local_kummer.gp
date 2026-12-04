read("inputs.gp");
check(condition, explanation) = if(!condition, error(explanation));

field_polynomial = Polrev(field_coefficients);
field = nfinit(field_polynomial);
basis_output = getenv("C1339_BASIS_OUTPUT");
if(basis_output, for(j = 1, #field.zk, if(j > 1, write1(basis_output, "\n")); write1(basis_output, field.zk[j])));
units = vector(4, i, nfbasistoalg(field, unit_coordinates[i]~));
check(vector(4, i, nfeltnorm(field, units[i])) == [1, 1, 1, 1], "unit norms");

\\ Select the marked generator, distinguishing it from its inverse.
automorphisms = nfgaloisconj(field);
check(#automorphisms == 6, "automorphism count");
sigma_candidates = select(a -> lift(Mod(subst(a, x, marked_orbit[1]), marking_prime)) == marked_orbit[2], automorphisms);
check(#sigma_candidates == 1, "marked automorphism");
theta_generator = sigma_candidates[1];
theta_powers = vector(6, j, 0);
theta_powers[1] = Mod(x, field_polynomial);
for(j = 2, 6, theta_powers[j] = subst(theta_generator, x, theta_powers[j-1]));
check(vector(6, j, lift(Mod(subst(lift(theta_powers[j]), x, marked_orbit[1]), marking_prime))) == marked_orbit, "marked orbit");
check(subst(theta_generator, x, theta_powers[6]) == theta_powers[1], "automorphism order");

\\ The inverse character values give six times the theta projector.
weights = [1, 3, 2, 6, 4, 5];
kernel = [1, 0, 6, 1; 0, 1, 3, 0];
local_primes = vecsort(idealprimedec(field, 7), (a,b) -> a.e - b.e);
check(vector(#local_primes, i, [local_primes[i].e, local_primes[i].f]) == [[2, 3], [21, 2]], "local degrees");

{
for(i = 1, #local_primes,
  local_prime = local_primes[i];
  modulus_depth = local_prime.e + floor(local_prime.e / 6) + 1;
  group = idealstar(field, idealpow(field, local_prime, modulus_depth), 2);
  coordinates = select(j -> group.cyc[j] % 7 == 0, [1..#group.cyc]);
  unit_logs = matrix(#coordinates, 4);
  for(j = 1, 4,
    projected_log = sum(k = 1, 6, weights[k] * ideallog(field, subst(lift(units[j]), x, theta_powers[k]), group));
    for(r = 1, #coordinates,
      unit_logs[r, j] = lift(Mod(projected_log[coordinates[r]], 7));
    );
  );
  kernel_logs = lift(Mod(unit_logs * kernel~, 7));
  local_rank = matrank(Mod(kernel_logs, 7));
  check(#coordinates == local_prime.e * local_prime.f, "local unit quotient dimension");
  check(local_rank == [0, 2][i], "local rank regression");
  print("prime e,f = ", [local_prime.e, local_prime.f]);
  print("modulus depth = ", modulus_depth);
  print("projected kernel logs = ", kernel_logs);
  print("rank = ", local_rank);
  if(local_rank == 2,
    witness = 0;
    for(r = 1, #coordinates,
      for(t = r+1, #coordinates,
        minor = lift(Mod(kernel_logs[r, 1] * kernel_logs[t, 2] - kernel_logs[r, 2] * kernel_logs[t, 1], 7));
        if(minor != 0, witness = [r, t, minor]; break);
      );
      if(witness != 0, break);
    );
    check(witness != 0, "rank-two minor");
    print("witness [first row, second row, determinant modulo 7] = ", witness);
  );
);
}
