# C1443 Lean-ecosystem check for the classical inputs of icosahedral-cubic-pencil

Date: 2026-12-11. Purpose: Tavis approved importing classical theorems as named conditional
hypotheses ("at least as stepping stones") provided they are missing from the Lean ecosystem. This
note records that check. It is a formalization-availability check, not a manuscript novelty
verdict; no "to our knowledge" sentence depends on it. Read depths are recorded anyway.

Summary: none of the candidate inputs is formalized in pinned Mathlib or in any Lean project found.
Sources read at full text: 0 (local Mathlib tree searched directly; web sources at
abstract/metadata level, one doc page partially read through a fetch agent).

## 1. Pinned Mathlib (v4.36.0, the package's pin)

Searched `papers/icosahedral-cubic-pencil/lean/.lake/packages/mathlib/Mathlib` (`*.lean`, file
counts) for these patterns:

| Pattern                                                    | Files | Note                                                    |
|------------------------------------------------------------|-------|---------------------------------------------------------|
| `Hypersurface\|hypersurface`                               | 1     | `Analysis/Fourier/AddCircle.lean`, unrelated            |
| `IntermediateJacobian\|Jacobian.*abelian\|AbelianVariety`  | 0     | `EllipticCurve/Jacobian` = Jacobian coordinates only    |
| `Hauptmodul\|modularCurve\|ModularCurve\|Gamma0.*curve`    | 0     |                                                         |
| `Isogeny\|isogeny`                                         | 0     |                                                         |
| `complexMultiplication\|ComplexMultiplication\|CM point`   | 0     |                                                         |
| `Pfaffian\|pfaffian`                                       | 0     |                                                         |
| `LocallyFree\|instanton` (with `VectorBundle.*Sheaf`)      | 2     | generic locally free sheaves of modules; no instantons  |
| `Matsumura\|Monsky\|Clemens\|Griffiths` (theorem names)    | 0     |                                                         |

Present and relevant as building blocks (not as the classical inputs): `NumberTheory/ModularForms/`
has `CongruenceSubgroups` (Γ₀(N)), `DedekindEta`, `Discriminant`, `QExpansion`, `Cusps`,
`DimensionFormulas`; `AlgebraicGeometry/EllipticCurve/` has Weierstrass curves, the group law,
division polynomials, `IsomOfJ`, `ModelsWithJ`. So the X₀(3) Hauptmodul input is missing but
partly buildable from Mathlib (eta quotient (η(τ)/η(3τ))^12).

## 2. Outside Mathlib (web searches, 2026-12-11, standard mode)

| Query (verbatim)                                                                                             | Lean hit                                                     | Depth                    |
|--------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|--------------------------|
| `Lean 4 formalization automorphisms of smooth hypersurfaces Matsumura Monsky linear`                         | none (Mason–Stothers Lean paper, arXiv 2408.15180, unrelated) | abstract/metadata only   |
| `Lean formalization intermediate Jacobian OR Hodge theory OR Abel-Jacobi algebraic geometry project 2026`    | none                                                         | abstract/metadata only   |
| `Lean formalization cubic threefold OR abelian variety OR "vector bundle" moduli algebraic geometry Mathlib 2026` | none                                                    | abstract/metadata only   |
| `Lean Mathlib Hauptmodul Gamma0(N) modular function eta quotient formalized`                                 | none (Mathlib congruence-subgroup docs only)                 | abstract/metadata only   |
| `Lean Mathlib elliptic curve isogeny Velu modular curve X_0(N) complex multiplication formalization`         | none                                                         | abstract/metadata only   |
| `Mathlib elliptic curve isogeny pull request 2026 Lean`                                                      | Atlas (below); mathlib4 PR 42453 (elliptic divisibility sequences, not isogenies) | abstract/metadata only |
| `Lean 4 Mathlib Pfaffian skew-symmetric matrix formalization`                                                | convex-pfaffian-positivity-lean (arXiv 2610.24371), Mathlib v4.34.1 per the paper | abstract/metadata only |

Atlas (facebookresearch/atlas-lean, "Autoformalized Textbook Library At Scale", arXiv 2605.29955),
`Atlas/EllipticCurves/code/Isogenies.lean`: depth `partial` (doc page
https://rammalahmad.github.io/atlas/docs/Atlas/EllipticCurves/code/Isogenies.html, first ~40k of
~157k characters verbatim through a fetch agent; remainder summary only; `.lean` source not read).
Defines isogenies of projective curves, standard form, kernel finiteness, kernel cardinality = separable
degree, endomorphism ring; some facts carried as structure fields, and (summary only, unverified) one
`sorry` in the endomorphism ring instance. No Vélu formulas, dual isogeny, modular curves, CM,
abelian varieties, intermediate Jacobians or hypersurface automorphisms seen. Autoformalized, not
usable under the no-`sorry` standard; at most a reference for statement shapes.

Not covered: Lean Zulip and the mathlib4 PR list were not searched directly (search-engine access
only). A pending Mathlib PR could therefore exist unseen; this does not affect the pilot, whose
inputs (Matsumura–Monsky, Adler) have no plausible pending Mathlib route.

## 3. Verdict per candidate input

| Input                                                      | Status in Lean ecosystem         | Discharge class                                        |
|------------------------------------------------------------|----------------------------------|--------------------------------------------------------|
| Matsumura–Monsky (automorphisms of smooth hypersurfaces are linear, finite) | missing             | dischargeable (algebraic), expensive                   |
| Adler 1978 (Aut of the Klein cubic threefold = PSL₂(F₁₁))  | missing                          | dischargeable from Matsumura–Monsky + finite computation |
| Clemens–Griffiths (intermediate Jacobian: ppav of dimension 5) | missing; objects undefinable | out of reach in current Mathlib                        |
| Pfaffian presentations ↔ instanton bundles                 | missing; objects undefinable     | out of reach in current Mathlib                        |
| X₀(3) Hauptmodul, CM j-values                              | missing; ingredients present     | probably dischargeable (eta, Γ₀(N), q-expansions)      |
