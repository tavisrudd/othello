import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PencilCoordinates
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PfaffianPresentations
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.KleinMembersAtEleven
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PresentationTorsorGroupTheory

/-!
# Reviewer interface for the icosahedral cubic pencil

This module is the reviewer-facing entry point of the Lean companion to
*Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil*.  It
imports the four reviewer modules:

* `PaperInterface.PencilCoordinates`: invariance of the forms `s` and `c`
  under `PSL₂(F₅)`, the sign change of `c` under `PGL₂(F₅) \ PSL₂(F₅)`,
  the two orbits of triples, and the model identity on the sum-zero hyperplane;
* `PaperInterface.PfaffianPresentations`: items (2) and (3) of the Pfaffian
  theorem, the explicit entries of the table of presentations, and the block
  factorization behind the centre remark;
* `PaperInterface.KleinMembersAtEleven`: Klein's members at the prime above `11`;
* `PaperInterface.PresentationTorsorGroupTheory`: the group-theoretic steps of
  the presentation-torsor argument for an arbitrary group.

Every terminal is checked by Lean's kernel from Mathlib alone: no declaration is
admitted without proof, there is no project axiom, no hypothesis stands in for a
cited result, and no step uses native or compiled evaluation.  Finite checks are
exhaustive `decide` computations by kernel reduction.  The axiom audit is
`Verification.AxiomAudit`; each terminal depends only on a subset of
`propext`, `Classical.choice` and `Quot.sound`.
-/
