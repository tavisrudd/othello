import TavisRudd.Papers.Sym5FanoFamily.Cohomology.GlobalClasses
import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Witness
import Mathlib.RepresentationTheory.Homological.GroupCohomology.Functoriality

/-!
# Restricting global classes

Use functoriality of ordinary group cohomology for any subgroup.
Integrality after restriction means membership in the image of the
induced coefficient map over that subgroup.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FieldRestriction

open CategoryTheory groupCohomology GlobalClasses Denominators

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}
  (H : Subgroup G)

/-- Restriction of global rational classes along the subgroup inclusion. -/
noncomputable def res (V : Rep ℚ_[p] G) : H1 V →ₗ[ℚ_[p]] H1 (Rep.res H.subtype V) :=
  (groupCohomology.map (A := V) H.subtype (𝟙 (Rep.res H.subtype V)) 1).hom

variable (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))

/-- The restricted class lies in the image of integral cohomology. -/
def IntegralAt (x : H1 V) : Prop :=
  res H V x ∈ (onH1 (T := Rep.res H.subtype T) (V := Rep.res H.subtype V)
    j (fun g x => hj g.val x)).range

/-- The cohomological restriction is computed by restricting a cocycle. -/
theorem res_class (b : cocycles₁ T) :
    res H V (rationalClass j hj b) =
      H1π (Rep.res H.subtype V) (includeValues H j hj (restrict H b)) := by
  change groupCohomology.map (A := V) H.subtype (𝟙 (Rep.res H.subtype V)) 1
    (H1π V (includeCocycle j hj b)) = _
  rw [H1π_comp_map_apply]
  rfl

/-- The one-direction condition for the degree bound is integrality
of the divided global class. -/
theorem divided_iff (b : cocycles₁ T) (a : ℕ) :
    IntegralAt H j hj (((p : ℚ_[p]) ^ a)⁻¹ • rationalClass j hj b) ↔
      IntegralOver H j hj a b := by
  unfold IntegralAt
  rw [mem_range, map_smul, res_class, ← map_smul]
  rfl

/-- Restrict a linear combination in global cohomology. -/
theorem res_pair (b c : cocycles₁ T) (α β : ℚ_[p]) :
    res H V (α • rationalClass j hj b + β • rationalClass j hj c) =
      H1π (Rep.res H.subtype V) (Combination.rational H j hj b c α β) := by
  rw [map_add, map_smul, map_smul, res_class, res_class, ← map_smul, ← map_smul, ← map_add]
  rfl

/-- The coordinate criterion tests integrality of the global combination. -/
theorem pair_iff (b c : cocycles₁ T) (α β : ℚ_[p]) :
    IntegralAt H j hj (α • rationalClass j hj b + β • rationalClass j hj c) ↔
      Combination.Integral H j hj b c α β := by
  unfold IntegralAt
  rw [mem_range, res_pair]
  rfl

variable [TopologicalSpace G] [TopologicalSpace T]

/-- A continuous integral cocycle representing the restricted class. -/
def ContinuousAt (x : H1 V) : Prop :=
  ∃ u : cocycles₁ (Rep.res H.subtype T), Continuous (fun g : H => (u g : T)) ∧
    res H V x = H1π (Rep.res H.subtype V) (includeValues H j hj u)

/-- Preserve the continuous witnesses from the pointwise construction. -/
theorem of_pointwise (b c : cocycles₁ T) (α β : ℚ_[p])
    (h : Witness.Pointwise H j hj b c α β) :
    ContinuousAt H j hj (α • rationalClass j hj b + β • rationalClass j hj c) := by
  obtain ⟨u, hu, he⟩ := h
  exact ⟨u, hu, (res_pair H j hj b c α β).trans (congrArg (H1π (Rep.res H.subtype V)) he)⟩

end TavisRudd.Papers.Sym5FanoFamily.FieldRestriction
