# C1377 input: residual normal function claims (gpt-6-astra, 2026-12-06) — under red team

Recorded by the supervisor (condensed). Unverified.

1. Torsor. The family X_t over an open modular curve U (parameter t on X_0(3),
   with markings s^2 = t; a double cover may be needed) has a residual
   Abel–Jacobi class c ∈ H^1_et(U, 𝒱), 𝒱 = Sym^5 ℰ[7](-2) of rank 6;
   equivalently an affine monodromy π_1(U) -> F_7^6 ⋊ GL_2(F_7). Local
   nonvanishing at a fibre/prime = Frobenius (v, g) acts without fixed point:
   v ∉ (g-1)F_7^6. Specializations of c at t are the classes cl(X_t) mod 7.
2. Thin exceptional set. Combine the torsor, 3-division and marking data,
   terminal sibling parameters and their quadratic transport characters, and
   cyclotomic conditions into one finite Galois cover of the parameter space
   with group G; C ⊂ G the certificate classes (nonempty by 23). For t with
   full specialized image G, Chebotarev gives certificate primes; Hilbert
   irreducibility confines failures to a thin set; passing to the j-line:
   {j in Q : Sym^5 Griffiths summand finite-dimensional} is thin.
3. Cofinite route. Maximal subgroups H ≤ G with H ∩ C = ∅; exceptional j lie in
   images of (Y/H)(Q); if all quotients have genus >= 2, Faltings gives all but
   finitely many rational j. Genera via branch cycles and Riemann–Hurwitz.
4. Monodromy and genus. Geometric linear monodromy SL_2(F_7) on V = Sym^5 F_7^2
   (irreducible); nonzero specialization at 23 ⇒ global class nonzero ⇒
   restriction to geometric π_1 nonzero (V has no geometric invariants);
   H^1(SL_2(F_7), V) = 0 (Sah, -I acts by -1) ⇒ translation subgroup all of V ⇒
   geometric affine monodromy V ⋊ SL_2(F_7); torsor geometrically connected of
   degree N = 7^6 = 117649. Branch points: cusp 0 (unipotent order 7,
   contribution >= (6/7)(N-7)); cusp ∞ (unipotent order 7 possibly with central
   sign, >= (6/7)(N-7)); t = 5 (linear part -I, unique fixed point,
   contribution (N-1)/2). Riemann–Hurwitz: 2g-2 >= -2N + (12/7)(N-7) + (N-1)/2,
   g >= 12600. Hence only finitely many rational t have zero global residual AJ
   class (a zero specialization = a rational point on the torsor fibre).
5. Uniformity programme (Ellenberg–Hall–Kowalski expansion/gonality) for
   towers of affine covers from Abel–Jacobi extensions mod ℓ^n.
6. Ergodis: compressed group-action computations (Burnside orbit counts,
   avoiding subgroups) for the covers.
Astra's own caveat: relative torsor, specialization compatibility and
ramification unverified; avoiding subgroups not computed; cofinite theorem not
established.
