import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PencilCoordinates
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PfaffianPresentations
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.KleinMembersAtEleven
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.PresentationTorsorGroupTheory
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.InvariantCubicPencil
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.EquivariantPresentationSpace
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.ChordalPresentation
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.SpecialMembers
import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PaperInterface.GoldenSelection

/-!
# Reviewer interface for the icosahedral cubic pencil

This module is the reviewer-facing entry point of the Lean companion to
*Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil*.  It
imports the nine reviewer modules:

* `PaperInterface.PencilCoordinates`: invariance of the forms `s` and `c`
  under `PSL₂(F₅)`, the sign change of `c` under `PGL₂(F₅) \ PSL₂(F₅)`,
  the two orbits of triples, and the model identity on the sum-zero hyperplane;
* `PaperInterface.InvariantCubicPencil`: the `A₅`-invariant cubic forms on `H`
  are the pencil spanned by `s` and `c`;
* `PaperInterface.EquivariantPresentationSpace`: item (1) of the Pfaffian
  theorem (the space of equivariant presentations has dimension two with the
  integral basis `N₀, N_∞`, and the Pfaffian formula), the Pfaffian of the
  binary model, the six-point coordinates, and the characteristic clause;
* `PaperInterface.ChordalPresentation`: the chordal presentation `Q₁`, the
  symmetry `(ρ, t) ↦ (-ρ, -t)`, and the Fricke involution on the branch values;
* `PaperInterface.SpecialMembers`: the presentations of a member as the roots of
  the fibre cubic, an explicit isomorphism of the member `z = -3` with the Fermat
  cubic, and the `A₅` subgroup of `C₃ × S₅`;
* `PaperInterface.GoldenSelection`: the lattice part of the golden-selection
  proposition for the twenty gluing kernels of the six-axis model;
* `PaperInterface.PfaffianPresentations`: items (2) and (3) of the Pfaffian
  theorem, the explicit entries of the table of presentations, and the block
  factorization behind the centre remark;
* `PaperInterface.KleinMembersAtEleven`: Klein's members at the prime above `11`;
* `PaperInterface.PresentationTorsorGroupTheory`: the group-theoretic steps of
  the presentation-torsor argument for an arbitrary group.

Every terminal is checked by Lean's kernel from Mathlib alone: no declaration is
admitted without proof, there is no project axiom, no hypothesis stands in for a
cited result, and no step uses native or compiled evaluation.  Finite checks are
exhaustive `decide` computations by kernel reduction, including identities in
the computable model `CyclotomicFiveInt` of `ℤ[ζ₅]`; generated certificate
modules name their generators under `verification/`, and every generated
identity is re-checked by Lean.  The axiom audit is
`Verification.AxiomAudit`; each terminal depends only on a subset of
`propext`, `Classical.choice` and `Quot.sound`.
-/
