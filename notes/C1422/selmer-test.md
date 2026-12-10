# C1422: is the Theorem P torsor a descent class of R_z? (Selmer test)

Date: 2026-12-09. Lane `clebsch`. Exploratory test of a bridge proposed after gate 4; no paper edited.
Bundle: notes/C1422/selmer/ (`selmer.gp`, `control.gp`, `selmer_funcs.gp`, outputs, `SHA256SUMS`).
Tool: PARI/GP 2.17.3, which supplies number-field discriminants, `nflist`, `ellrank` and isogenies.
None of these is available in Ergodis or SymPy.

**Result.** The bridge holds on every member tested, but it is mostly forced, so its significance is
low.

## Question

For a rational member X_h (h = a/b), Theorem P makes the three equivariant presentations a torsor
under ker φ̂ ⊂ E_z[3]. Its class ξ_h ∈ H¹(ℚ, ker φ̂) is the cubic algebra
K_h = ℚ[ρ]/(3aρ³ + 27bρ² + 9aρ − 15b). Is ξ_h a φ̂-Selmer class of R_z? Is it the descent image
δ(P) of a rational point P ∈ R_z(ℚ)?

## Results

1. **ξ_h is unramified outside 3.** This holds for all 395 members with an irreducible fibre cubic,
   h = a/b, 1 ≤ a, b ≤ 25. Write disc K_h = disc F · f², with F the quadratic resolvent. Then f is
   always a power of 3, even at the bad primes of R_z. Only 4 members have a reducible fibre (a
   rational presentation, ξ_h = 0) and an irreducible one: h = 11/7, 19/9, 22/13, together with
   h = 1, where the fibre factors as 1 + 2.
2. **ξ_h is in the Kummer image.** For the 34 irreducible members with 1 ≤ a, b ≤ 7, ξ_h = δ(P)
   for an explicit P ∈ R_z(ℚ). The script computes the cubic of φ̂⁻¹(P) through
   x(φ([3]⁻¹P)) and matches fields with nfisisom. Consequently ξ_h ∈ Sel^{φ̂}(R_z/ℚ), and
   R_z(ℚ)/φ̂E_z(ℚ) ≠ 0.
3. **Control: the hit is forced.** Let M be the number of cubic fields with resolvent F and
   conductor a power of 3 (exponent ≤ 4, by `nflist`). Let Im₃ be the number of fields in the
   descent image that are unramified outside 3. In every case Im₃ = M:
   - 26 members have M = 1, so ξ_h is the unique such class.
   - 8 members have M = 4.

   So the descent image always contains every class unramified outside 3, and the hit in item 2
   follows from item 1 plus this property of R_z. That property concerns the curves, not the
   pencil.
4. **Ranks.** Over the 34 members: rank 1 (1 member), 2 (17), 3 (14), 4 (2). This is consistent
   with R over ℚ(h) having positive generic rank (not proved).

## What it means

- Item 1 has a geometric explanation. The S₃-closure of the presentation cover is an étale cyclic
  triple cover of the genus-one discriminant curve y² = (5t² − 9)(3t² + 1) (gate 2). The
  Chevalley–Weil theorem then makes specializations unramified away from the bad primes of that
  cover, and only 3 actually occurs. This is expected behaviour, not new arithmetic.
- The bridge "presentations ↔ descent class of R_z" is therefore real but carries no information
  beyond "the class unramified outside 3". It does not by itself produce new points, ranks or Sha
  information.
- The one open question that would raise it: is ξ = δ(P_univ) for a **universal section**
  P_univ ∈ R(ℚ(h)), so that the presentation trisection (the ρ-line) is φ̂⁻¹ of a section of the
  elliptic surface? The persistently high specialization ranks make this plausible. A universal
  section would be a construction of rational points on R_z from Pfaffian geometry.
  Test: find the generic Mordell–Weil group of R over ℚ(h). R is the twist by d = h² − 5 of a
  rational elliptic surface, so R itself is a K3 elliptic surface. Then check whether some section
  has φ̂-preimage equal to the ρ-trisection.

## Certificates

| File                   | Role                                                                     |
|------------------------|--------------------------------------------------------------------------|
| `selmer.gp`            | tests 1 and 2 (H = 7 with ranks; H = 25 ramification only)              |
| `selmer.out`           | one JSON line per member, plus summaries                                |
| `control.gp`           | M, Im, Im₃ per member (H = 7)                                            |
| `control.out`          | output                                                                   |
| `selmer_funcs.gp`      | the function block of `selmer.gp`, read by `control.gp`                  |

Replay (cwd notes/C1422/selmer):

```
taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f selmer.gp > selmer.out
taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f control.gp > control.out
```

Hashes: `SHA256SUMS`.

**Independent checks.**

- x([3]S) and the isogeny x-map were checked against PARI's `ellmul` and `ellisogenyapply` on a
  rational point (debugging session; this caught two formula errors before the recorded run).
- Kummer hits are verified by nfisisom.

**Not certified.**

- Completeness of `nflist` beyond conductor exponent 4 at 3.
- `ellrank` rank bounds are as printed; lower bound = upper bound in all rows.

**Searched domain.** h = a/b with 1 ≤ a, b ≤ 25 coprime (test 1), and 1 ≤ a, b ≤ 7 (tests 2 and 3).
h and −h give the same field.
