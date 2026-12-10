# C1422 closeout: ej + tt pass and mystery ledger

Date: 2026-12-09. Paper: papers/icosahedral-cubic-pencil (authority 6dc5eb104 + README alignment).
Acceptance (card gates 1–5) met earlier; this pass follows the paper's two cold reads.

## ej + tt: cheap upgrades taken in this round

- Unirationality corollary (Thm A + BDZ Thm 3.3): the consequence the primary audience cares about.
- Constancy proposition: |presentations| = |H¹(A₅, H₁(J,ℤ))|, constant on the smooth locus; removes a
  circular remark and the dependence of the char-0 theorems on the companion's singular-member list.
- "Member determines z" proposition (single class of irreducible A₅ ⇒ z = z'; Klein shows the
  hypothesis is needed), replacing a misposed open problem.
- General mechanism stated in the conclusion: for any finite G fixing no line or pair of lines and
  with (H³)^G = 0, Schur-cover-equivariant presentations, if any, form an H¹(G, H₁(J,ℤ))-torsor.
- P₁ versus P₂ certified (specialize.gp); prime-11 reduction certified (prime11.py).
- tt (what would an expert ask that we missed): (a) existence is still computational — the
  conceptual statement would be vanishing of the class of J^{(2)} in H¹(A₅, J); (b) a map realizing
  J^{A₅} ≅ ker φ̂; (c) the Hecke/Gross–Zagier view of the special-member collisions. (a), (b) are
  open problems in the paper; (c) is C1432.

## Mystery ledger

| #  | Feature | Status after this pass | Owner / gap |
|----|---------|------------------------|-------------|
| M1 | Why P₂ and not P₁ carries the presentation torsor | open; P₁ excluded at h = 3, 7 (certified) | paper open problem 1; C1428 (Mordell–Weil lattice) |
| M2 | Special-member collisions only at 7, 11, 31, 41 (beyond 2, 3, 5); 7 and 11 are the series' exceptional field orders; 13 absent | open lead, collisions certified (notes/C1432/collisions.gp) | C1432 (B₃/𝔽₇ test) |
| M3 | DLR call Klein's singular point mod 11 "A₂"; our checks give a length-11 scheme (A₁₀) | open; needs a committed exact certificate | C1432 |
| M4 | Discriminant curve of the Pfaffian cover has j = 71³/2160, a point of X₀(3) at z = −80/3; no meaning found for that member | unexplained | no owner; logged here only |
| M5 | The member z = 27: fibre discriminant −2⁴·3⁴·11 (the prime 11 again); Aut(X) = A₅ unknown | open | paper open problem 2; C1431 |
| M6 | The −8 Heegner pair z = −23 ± 10√−2: no geometric characterization | open | no owner (candidate for C1432's collision study: it meets Klein at 7) |
| M7 | Fricke exchanges the Segre (10 nodes) and conference (6 nodes) cusps; the 10- vs 6-oscillator contrast of conference-noise-metastability | speculative | discovery track entry 2026-12-09 |
| M8 | An A₅-invariant instanton should recover the icosahedron | open | C1433 |

No mystery was manufactured: M4 and M6 are the only features with no owner, and both are recorded
with their exact data.
