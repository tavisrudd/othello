# Astra on sym5-griffiths-exceptional v0.1.0 (chat, pasted by Tavis 2026-12-07)

Close paraphrase; unverified input. Astra read the public README and sections
(torsor, integral comparison, gonality, Galois criterion, cofinite proof); did
not replay the package or referee line by line.

- Four components: relative Abel–Jacobi torsor; Galois-image criterion; affine
  monodromy gonality bound; change of coefficient prime. Level-3 obstruction
  confined to eight curves of genus 99–2965.
- The gonality theorem has no reference to elliptic curves or cycles: a theorem
  template. If |V_ℓ| ≍ ℓ^r and |H_ℓ| ≍ ℓ^s with r > s, gon(Y_ℓ) ≫ ℓ^{(r−s)/2},
  so a larger coefficient prime forces finiteness of vanishing specializations
  of any bounded degree. (Note: the cold read's branch-datum form sharpens the
  constant; the exponent statement should be checked against it.)
- Revision priorities: (1) make the integral comparison argument (no odd
  torsion via the local monodromy at t = 5; the computation at 7 gives all
  large ℓ) prominent in the introduction — it explains why the method escapes
  obstructions rather than classifying them; (2) expect the specialist referee
  to spend most time on the family construction (Néron extension of edge maps,
  relative Leray), the group theory being isolated and checkable; (3) the true
  exceptional set lies in the intersection of Σ_ℓ over admissible ℓ: using
  several coefficient primes jointly may eliminate rational points without
  determining points on each covering curve (research direction).
- Verification: keep distinguishing independent implementations from
  independent derivations.
- Programme: explicit geometric class → affine monodromy → arithmetic
  certificates → rank amplification → finiteness of exceptions. Next test on a
  genuinely different motive; Astra favours the genus-three Ceresa
  construction.
