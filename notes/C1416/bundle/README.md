# C1416 evidence bundle: Sym7 follow-up computations, independent replay

This bundle independently recomputes every finite-field and exact-algebra claim of the external
Sym7 follow-up packet (`../intake/followup/FOLLOWUP.md` sections 1.2, 3, 4 first paragraph, 5,
5.1) and of the prior audit's p = 7 computation (`../intake/prior/audit/ADDENDUM.md` sections
6.2-6.3). It does not use or copy the external C++/Python programs; their CSV/JSON outputs are
read only by `crosscheck.py`, which compares them field by field with the values recomputed here.

## Tooling

The repository rule is Ergodis first. Ergodis has no elliptic-curve or finite-field
point-counting kernels, so the primary implementation is PARI/GP: `ffgen` finite fields,
`ellcard`/`ellgroup` point counting and group structure, `ellisogeny` (Vélu) for the 3-isogeny,
`elldivpol`, `polcyclo`/`polcyclofactors`, exact rational-function arithmetic. Python with SymPy
is used only in `crosscheck.py`, to parse the external packet's SymPy-printed expressions. No
step needed a C or Rust fallback: the whole replay takes about 70 s wall-clock.

## Replay

Working directory: `notes/C1416/bundle`.

```sh
make check    # verify SHA256SUMS, regenerate into a temp dir, cmp every output; worktree unchanged
make replay   # regenerate into a fresh temp dir (path printed, left for inspection)
```

Both run `nix shell nixpkgs#pari --command taskset -c 0-2,4-14,16-23 bash ./replay.sh DIR`.
`replay.sh` runs each GP script in a private copy, fails on any GP error output, and runs
`crosscheck.py` with `python3` if it has SymPy, else via
`uv run --no-project --with sympy python3 -I`. `make outputs` regenerates the tracked files in
place and rewrites `SHA256SUMS` (maintainer use only).

Versions used: PARI/GP 2.17.3 (nixpkgs), SymPy 1.14.0 on Python 3.14.3. Runtime of the full
replay: about 70 s wall-clock and 1240 s CPU across 20 PARI threads; the p = 7 degree-8 count
dominates. All outputs are deterministic (exact integer sums, independent of thread count), use
sorted keys and fixed serialization, and contain no timestamps or host paths.

## Outputs and what each certifies

| Output                     | Script                   | Certifies                                                                                                                   |
|----------------------------|--------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| `traces_p11.json`          | `traces_p11.gp`          | A_d, d = 1..5, at p = 11 for the a = 5 family, rank-14 parabolic Sym^7 trace with both split cusps (-2)                     |
| `correspondence_p11.json`  | `correspondence_p11.gp`  | B_d, d = 1..3: per-parameter Vélu isogeny, C_t^2 = [3] and the sign of b_t checked on generators of R_t(F_{q^2})            |
| `traces_p7.json`           | `traces_p7.gp`           | Traces at p = 7, d = 1..8 (the eighth counted in full), plus the mod-3 identities a_t = 2 lambda_t, h_7 = a_t per parameter |
| `traces_p5_collision.json` | `traces_p5_collision.gp` | Limiting twist-by-t family at 5, weights m = 1, 3, 5, 7, d = 1..4, boundary -1                                              |
| `traces_p5_redesign.json`  | `traces_p5_redesign.gp`  | Redesigned branch (a = 2 mod 5), d = 1..8, boundary -1-(-1)^d                                                               |
| `reconstruction.json`      | `reconstruct.gp`         | Newton reconstruction, reciprocity sign selection, holdouts, exact cyclotomic factor search for all four polynomials        |
| `identities.json`          | `identities.gp`          | Discriminant, j, node tangent squareclasses, Vélu identities, the section 5 redesign identities, squareclass statements     |
| `hodge.json`               | `hodge.gp`               | Hodge-number formula of section 1.2 for odd m <= 31: dimension 2m, symmetry, h^{k,k} = 2                                    |
| `crosscheck.txt`           | `crosscheck.py`          | Field-by-field agreement with the external packet's certificates                                                            |

Point counts: parameters are enumerated by Frobenius orbits over F_{p^d}; each orbit
representative's count is PARI's `ellcard`, and for q <= 121 it is also checked against a direct
quadratic-character sum. Every parameter treated as good is asserted to give a nonsingular curve,
and the number of good parameters is asserted to be q minus the number of punctures. Boundary
terms come from the node tangent squareclasses (81a at t = 0, 9 at infinity), whose derivation is
certified symbolically in `identities.json` and evaluated per prime by `nodeterm` in `common.gp`.

Correspondence at 11: for each t with t^{q+1} = 729, t != +-27, PARI's `ellisogeny` with kernel
polynomial x - 3(t-5)(t+27) yields exactly y^2 = x^3 + t^4 A(b) x + t^6 B(b), b = 729/t = t^q.
C_t = Frob^q composed with the scaled isogeny is applied to the generators returned by `ellgroup`.
`C_t(C_t(P)) = [3]P` and `[b]C_t(P) = [3(q+1)]P` are checked for both signs of
b = +-sqrt(3(a_{q^2} + 2q)), and exactly one sign must pass. A homomorphism vanishing on generators
vanishes on the whole group, so the sign is certified on all of R_t(F_{q^2}). Sampled points are
not used.

Reconstruction (`reconstruction.json`):
- At p = 11, the sector traces (A_d +- B_d/(27 sqrt 3))/2 lie in Q(sqrt 3). Newton's identities
  give c_1..c_3. The fourth ordinary trace selects the reciprocity sign uniquely (eps = -1,
  normalized sector determinant +1). The fifth trace is a holdout that is not used in the
  reconstruction, and it matches. The normalized polynomial has cyclotomic part (X-1)^2 exactly.
- At p = 7, seven traces leave both signs open (c_7 = 0). As in ADDENDUM 6.3, Tr(F^8) = 2 mod 3
  selects eps = -1. The script asserts each ingredient: lambda-sum -2, both cusps +1,
  a_t = 2 lambda_t and h_7 = a_t mod 3 at every parameter. Beyond the ADDENDUM, the eighth trace
  is also counted in full (-1411883820786003239487364594), and it equals the eps = -1 prediction.
  P_7 = (X-2401)(X+2401) Q_12, and Q_12 has no cyclotomic factor.
- At p = 5, the collision polynomial is (X-625) times a sextic, with normalized cyclotomic part
  X-1 only. The redesign polynomial is (X-625)(X+625) Q_12, with normalized cyclotomic part
  (X-1)(X+1) only. Both reciprocity signs are forced by the traces.
- The cyclotomic search divides exactly by every Phi_m with phi(m) <= deg and m <= 2 deg^2. The
  bound phi(m)^2 >= m/2 is also checked numerically up to 10^4, and the remainder is confirmed by
  PARI's `polcyclofactors`.

## What this bundle does not certify

- It proves no global Tate class, Hodge class or algebraic cycle. A Frobenius eigenvalue equal to
  the Tate weight at one or several primes is only a local necessary condition.
- The trace formulas are taken as stated: good tame reduction, the middle-extension stalks
  (additive fibres have no odd-weight invariants, nodes contribute +1 or (-1)^d) and the
  definition of the correspondence trace B_d are inputs, not outputs. The identity
  C_t^2 = [3] Frob^{2q} is checked on generators of the finite group only.
- The p = 5 collision numbers are the main limiting family only. The tame nearby-cycle comparison
  at 5 (FOLLOWUP section 4) is unproved, so the conditional Q(sqrt(-6)) sieve is not certified. Only its
  squareclass arithmetic (1 and -6 are the classes among +-1, +-2, +-3, +-6 split at 5 and 11) is
  checked.
- `hodge.json` evaluates the stated degree formula. It does not verify the Deligne-lattice
  degrees, the residue-image grades or the Dettweiler-Sabbah comparison it rests on.
- The real-trace value -1 - sgn(a) is evaluated from the node squareclasses. The real-equivariant
  fixed-point argument behind it is not checked.
- The redesign identities check the explicit branch only. They do not construct a cycle,
  transfer the Kummer witnesses or certify the claimed carry-over of the 7 and 11 polynomials
  beyond the residues a = 5 mod 7 and mod 11.
- The prior audit's Kummer detectors, conductor and return resultants are out of scope and are
  listed as NOT-RECOMPUTED in `crosscheck.txt`.

## Cross-check result

`crosscheck.txt` compares every numeric field of the external `traces11.csv`, `traces5.csv`,
`redesign_traces5.csv`, `results11.json`, `results_followup.json` and of the prior
`parabolic_traces.csv`, `upgrade_results.json` (parabolic block) and `symbolic_results.json`
(root curve, degree-12 cyclotomic factors). All compared fields agree; there are no disagreements.
The external packet's BSGS fallback counters are implementation-specific and are not recomputed.

## Trusted boundary

The trusted components are PARI/GP 2.17.3 (finite-field arithmetic, `ellcard`, `ellgroup`,
`ellisogeny`, `elldivpol`, exact polynomial arithmetic), the stated trace formulas, and for the
cross-check only, SymPy's parser. `SHA256SUMS` covers every script, this README and every output.
