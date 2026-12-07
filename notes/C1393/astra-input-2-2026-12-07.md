# Astra (ChatGPT) reply 2, 2026-12-07 — digest

Relayed by Tavis; supervisor digest (inline symbols lost in the paste,
reconstructed where unambiguous). Astra marks as directly proved: the
square-class independence, the thinness of Ω, the perfect-group
disjointness, and the finite-precision eigenline repair. Everything else is
a proposed programme.

## 1. Two-prime gap (referee M1): repair
- Fix the (W) prime p' and its periodic eigenline L'; build the tower from
  the start as C_n = L' mod 2^n (one global tower). Then find a nonvanishing
  prime whose Frobenius has an eigenline in the same Galois orbit. If the
  2-adic image contains Γ(2^k), two primitive lines agreeing mod 2^k are
  conjugate under it (matrix [[1,0],[2^k a,1]]), so finite-level agreement
  suffices. Caution: a matrix mod 2^m does not fix its eigenline to that
  precision when the eigenvalue difference is 2-divisible; prescribe a
  diagonalizable template g_* (required eigenline, eigenvalue difference of
  valuation r) modulo 2^{m+r}.
- Intersection with the 2-adic field: the residual affine image contains
  P = V ⋊ SL_2(F_17), V = Sym^3 E[17](-1); P is perfect; the 2-adic division
  extension over a Legendre field is pro-2; so the common quotient is a
  2-group killed by P, controlled by det. Cleaner: take the 2-adic template
  near the identity, e.g. diag(1, 1+2^r), acting trivially on the
  intersection, and prescribe a PURE nonzero translation at 17 (linear
  Frobenius I, coinvariants all of V). Works if the detector does not need
  distinct residual eigenvalues at 17.
- Checkpoint for T1: Cadoret gives b_t != 0 in H^1(K, V_17) (rational); the
  tower needs the mod-17 (or mod 17^n) class nonzero. Either work at a
  finite level 17^n and show the detected translation survives, or use a
  large regulator prime with the residual specialization theorem. l-adic
  bridge sketch: rational nonzero class + linear image ⊇ SL_2 -> restriction
  to the kernel of the linear representation is nonzero (Sah, -I acts by
  -1) -> image an open invariant lattice -> work mod 17^n with a diagonal
  template having eigenvalue 1 on Sym^3.

## 2. Better: one prime for everything (square-class version of (W))
Let M = K(√-1, √t0, √(1-t0), √D(t0)). The sufficient criterion for (W) is
a Frobenius sign pattern on M (as in Cor 1.3: −1 nonsquare, t0 and 1−t0
squares, D nonsquare; last two may coincide). Combine with the residual AJ
extension at 17 (common quotient controlled by det, P perfect). For any
det d choose g = diag(1, d): eigenvalues on Sym^3 ⊗ det^{-1} are d^{-1}, 1,
d, d^2, so coinvariants are nonzero for every d; pick a translation with
nonzero image. Chebotarev gives ONE prime with nonzero AJ localization,
periodic marked residue and the terminal twist distinction: the two paths
coincide. Open: whether periodicity at an arbitrary witness prime for the
full (W) is an open condition in a finite auxiliary representation.

## Explicit example t = 49
t = 7^2, 1 − t = −3·4^2, D(49) = 6435 = 3^2·5·11·13; M = Q(i, √−3, √715);
square classes independent, so the Frobenius exists; M ∩ Q(ζ_17) = Q (the
quadratic subfield √17 is not in M). Full residual SL_2(F_17): Legendre
curve has multiplicative reduction at 7 with minimal discriminant valuation
4; 17 ∤ 4 so residual inertia gives a transvection; with Schoen's residual
irreducibility, an irreducible subgroup of GL_2(F_17) with a transvection
contains SL_2. So the example needs neither Serre open image nor any
ineffective specialization.

## 3. Sibling comparison: generic independence proof sketch (unpause C1394)
Terminal parameters u = 4s/(s+1)^2 and u' = u/(u−1); twist factors 4 − u,
4 − u'. Where u = 4, u' = 4/3: the first family has isolated twist inertia
−I, the second is regular; u' = 4 occurs at s^2 + s + 1 = 0, where the map
is unramified. With individual full affine monodromy V ⋊ SL_2(F_l) (large
l), pullbacks keep it (SL_2 perfect); joint monodromy H ⊆ G × G surjects on
both; inertia at u = 4 gives ((a, −I), 1); commutators give ((−2v, I), 1),
so V × 0 ⊆ H; symmetrically 0 × V ⊆ H; so V ⊕ V ⊆ H (survives the finite
transport cover if its degree is prime to l). Removes the sign part of (W),
not periodicity. Remaining: uniform specialization (Cadoret residual).

## 4. Odd-degree route to the clean cofinite theorem (programme)
A: two distinct 3-isogeny quotients of a marked Legendre curve (level-2
marking transported canonically); isolated twist point separates their
translation groups (non-CM: distinct cyclic subgroups give non-isomorphic
quotients; correspondence unramified there). B: adjoin 3-torsion,
comparison parameters, transport isomorphisms — bounded degree, so Cadoret
applies once. C: one Frobenius: 3-adic template near identity with distinct
eigenvalues and chosen outgoing eigenline; at coefficient prime l prescribe
loc(b1) != 0, loc(b2) = 0 (pro-3 vs order-l translations: no obstruction).
D: periodicity: ordinary reduction with split integral eigenbasis on T_3:
End ⊗ Z_3 ≅ Z_3 × Z_3, horizontal non-backtracking correspondence
invertible on marked ordinary curves, so periodic. E: character-free
amplification. Would give cofinite infinite-dimensionality with no 2-adic
classification and no (W). Obligations: joint monodromy on the degree-3
correspondence; specialization of joint independence; periodicity of the
fully marked correspondence; integral localization and moving element.

## 5. Ω is thin (proved by Astra)
Over Q(t): −1, t, 1−t, D(t) = (4−t)(4−3t) independent square classes
(valuations at t = 0, 1, 4, 4/3 kill the last three exponents; −1 is not a
square), so the multiquadratic extension has degree 16. Normal closure over
Q(j), j = 256(t^2−t+1)^3/(t^2(1−t)^2); Hilbert irreducibility: outside a
thin set of rational j the four classes stay independent over the Legendre
field, so the sufficient criterion holds: Ω is thin (exceptions to
infinite-dimensionality lie in a thin set, by T1).
Not finite by this argument: j − 1728 = 64(t+1)^2(2t−1)^2(t−2)^2 /
(t^2(1−t)^2), so for j = 1728 − v^2 every Legendre field contains √−1 and
the sufficient criterion fails (not necessarily (W) itself) — analogue of
the sym5 rational-marking obstruction.

## 6. Astra's priorities
1 one-prime Chebotarev for the square-class criterion; 2 explicit example
via Schoen's seed; 3 thinness of Ω (Hilbert irreducibility); 4 joint affine
monodromy via the isolated twist at u = 4 (C1394); 5 degree-3 tower with
character-free amplification; 6 2-adic exceptional classification only if
these fail. 1-3 consolidate the C1393 note (fixes referee M1, M2).
