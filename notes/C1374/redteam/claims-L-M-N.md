# Red team round 2: claims M (generic independence), N (certificates), L (verification)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). Ergodis has no finite-field / elliptic-curve surface; python3 and
Singular used. Scratch (not committed; re-derive in a tracked bundle before
paper use): /tmp/claude-1000/s/765354275704/scratchpad/rt2/{n.py,n1.py,adm.py,sm.sing}.

## M: holds with repair; no consequence at w
- R_t is exactly the twist by t-5 of U_t: y^2 = x^3 - 27(t+3)(t+27)x +
  54(t+27)(t^2+18t-27); disc of U_t ∝ t(t+27)^2 (identity
  (t^2+18t-27)^2 - (t+3)^3(t+27) = -1728t); U_5 nonsingular;
  J_3(5) = 16384/5, non-CM. t = 5 is a genuine degeneration of the pencil.
  E_t carries the same twist, so ε_n = χ_{t_n-5}·χ_{t_0-5}·(untwisted pair char).
- Proof works over K = Qbar(t_0), t_0 transcendental, as a valuation argument
  at a place P with g_0 t_n = 5: (a) ramified twist of good U_5; (b) E'/C good
  at P (t_0(P) ∉ {0,-27,5,∞}); (c) M_n/K_n unramified at P so v_P = 1;
  (d) no other path has terminal parameter 5 at P; (e) other factors even
  valuation. So [L_n:M_n] = 2^{3^n} over Q(t_0). Repairs: n >= 1, fixed first
  edge, write (b)–(d), "place" not "specialize".
- Implies: upper bound of Cor. multiquadratic sharp for the family; by Hilbert
  irreducibility, equality per fixed n outside a thin set (not uniform in n).
  Does not imply anything at t_0 = w, nor replace lem:separation.
- Depth-1 sketch at w: N(t_1 - 5) = ±g_w(5) = ±2^9·17·43·112657/11^3; primes
  17, 43, 112657 divide once, good reduction there, so ε_1 ramified at a
  degree-one prime and [L_1:M_1] = 8 without point counts. All depths would
  need an odd-valuation prime of the norm at every depth.

## N: table numbers confirmed; proposal fails
| p    | seed | w mod p | a_p(E) | seed trace, #R | period | sibling vs a^2-2p | p mod 7 | detector        | for B?        |
|------|------|---------|--------|----------------|--------|-------------------|---------|-----------------|---------------|
| 23   | 9    | 9       | 3      | 3, 21          | 3      | 37 vs -37         | 2       | yes             | yes           |
| 53   | 15   | 6       | -6     | -9, 63         | 5      | 25 vs -25         | 4       | scan only       | no: seed ≠ w  |
| 59   | 41   | 41      | -3     | -3, 63         | 5      | 109 vs -109       | 3       | no              | no value      |
| 89   | 34   | 47      | -9     | -15, 105       | 5      | -47 vs 47         | 5       | no              | no            |
| 101  | 16   | 99      | 18     | -3, 105        | 8      | 193 vs -193       | 3       | no              | no            |
| 107  | 14   | 31      | -6     | 3, 105         | 9      | 205 vs -205       | 2       | yes             | no: seed ≠ w  |
| 653  | 468  | 468     | 3      | 3, 651         | 20     | -1297 vs -1297    | 2       | yes (value 2)   | no contrast   |
| 1409 | 318  | 318     | -39    | -39, 1449      | 22     | -1297 vs -1297    | 2       | yes             | no contrast   |
- "Evaluate the detector on B at 59": fails. p ≡ 3 mod 7: the companion's
  fixed-line detector gives no value for p ≡ 3, 5 mod 7 (K1 scan
  graph_recovered False at 59). Same at 89, 101.
- 53, 89, 101, 107: seeds ≠ w mod p and a_p(E) not ±seed trace: certificates
  only for other family members, each needing smoothness and a new detector
  run; only 107 (and 53 via scan) have a working detector. Coverage with 23,
  53, 107 ≈ 27.2%, not 41.9%.
- 653: the w seed has no contrast, but other residues on B's own 20-cycle have
  contrast and trace +3 (508, 165, 296, 647, 539 at depths ≡ 5, 8, 9, 13, 15
  mod 20): a new detector evaluation of cl(X̄_res) there would give a 653
  certificate for E. 1409 also no contrast at w.
- Contrast pattern along cycles is irregular (tracks neither parent nor child
  trace): a per-step computed fact; risk for claim O's Chebotarev-invariance.
- Per-seed checks: markings rational at every residue on every cycle
  (unexplained regularity); smoothness conditions hold; (T/7T)^Frob ≠ 0 at
  every seed. Incidence-open non-emptiness not checked.
- Only 23 is genuinely eligible today.

## L: holds with repair
- Replay: minutes (companion scripts, Sage). By hand: both raw rows give 4,
  relation r1+3r2+3r3+3r4 = 0, transport 4·2 ≡ 1 mod 7.
- Independent implementation: feasible and cheap at 23 from manuscript formulas
  only (existing two enumerators share basis, enumerator, author, identity).
- Independent derivation: linear-algebra part recomputable; cohomological
  steps are proof-reading; derivation-free direct intersection exists only as
  K4 (ℓ = 13, p = 61); at 23 a project.
- Repair: state which components each level shares.
- Negative controls: (1) repeated-label star, e.g. (f05,f05,f25,f35,f45), must
  give 0; (2) [-1] sign flip and ±s agreement; (3) covariance under scaling and
  class representatives; (4) model change; (5) existing zeros Λ_23(A),
  Λ_97(B); (6) other coefficient primes (ℓ = 11, p = 29; ℓ = 37, p = 31);
  (7) K2; (8) residue 13 at 23 (H^1 = 0) with an evaluator not needing
  eligibility.
