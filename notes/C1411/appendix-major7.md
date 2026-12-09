# C1411 — census appendix restructure (referee major comment 7), 2026-12-09

- The proof now argues by counting. The scheme is zero-dimensional (the boundary points are isolated
  and the boundary divisor is ample), so its degree is 252. The boundary gives ≥ 2·30, because
  rank J = 9 makes each boundary point non-reduced. The interior gives ≥ 192 distinct points.
  Equality then forces boundary length exactly 2, interior reduced, and no other points. The earlier
  "local length 2" claim now follows from the count rather than being asserted.
- The "irreducible over Q(i), so distinct" step is repaired. Orbits are computed exactly in
  Q(i)[x]/(f) (`verification/evidence/six_mode_dodecahedron.py`, orbit loop), so a nonzero residue
  difference is a unit when f is irreducible over Q(i). Irreducibility over Q(i): f is irreducible
  over Q (the bundle checks mod 5) and has two real roots, so Q(α) has a real embedding and does not
  contain i; a factorization over Q(i) would force i ∈ Q(α). Cross-check (trusted execution, not
  in the bundle): SymPy `factor_list(f, extension=I)` returns f irreducible; disc f = −448.
- The four quartic orbits are separated by the four distinct roots of t⁴ − 26t² − 343.
- The theorem statement is unchanged (proof-only edit), so no claim-map digest is affected.
- Still open in major 7: state Michel's hypotheses and verify them in separate sentences (Section 9);
  give the supplementary computations a citable archive (Zenodo DOI exists for the paper).
- Michel's hypotheses are now stated and verified in separate sentences in Section 9. Source:
  `arXiv:1702.01837` (cached), partial read of Def. 2.3 (type I/II), Def. 2.7, eq. (2.16)
  (p(α) = ♯S(U_α)) and Thm 7.1. Checks: φ = E/2 Morse on the compact quotient (census theorem);
  every minimum has height S = σ − φ = ΔE/2, so p(α) = 1; all minima are global, so
  φ(m̂(m)) = φ(m) and each is type II.
