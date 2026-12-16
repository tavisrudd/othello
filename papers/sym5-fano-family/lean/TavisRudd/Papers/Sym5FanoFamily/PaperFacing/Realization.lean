import TavisRudd.Papers.Sym5FanoFamily.Cohomology.ContinuousDivision
import Mathlib.FieldTheory.Galois.Infinite
import Mathlib.FieldTheory.Galois.Profinite

/-!
# A field realizing the division bound

The orbit of zero gives the index. Closedness of the stabilizer lets
us recover it as the fixing subgroup of an intermediate field in a
possibly infinite Galois extension. The two divisions are continuous.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Realization

open groupCohomology Denominators

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω] [IsGalois ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [TopologicalSpace T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- Pointwise division by a continuous integral cocycle, together with
the class equality used in degree divisibility. -/
def Divided (H : Subgroup (Ω ≃ₐ[ℚ] Ω)) (i : T →+ V)
    (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x)) (a : ℕ) (b : cocycles₁ T) : Prop :=
  (∃ u : cocycles₁ (Rep.res H.subtype T), Continuous (fun h : H => (u h : T)) ∧
    ∀ h : H, (p : ℤ_[p]) ^ a • (u h : T) = b h.val) ∧ IntegralOver H i hi a b

variable [Module.Finite ℤ_[p] T] [Module.Free ℤ_[p] T]
  [T2Space T] [ContinuousSMul ℤ_[p] T]

/-- Simultaneous attainment on the ambient Galois group already suffices
to realize the predicted degree for these two directions. -/
theorem exists_field {r : ℕ} (hr : Module.finrank ℤ_[p] T = r)
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (hall : ∀ x y : T, ∃ g, b g = x ∧ c g = y)
    (i : T →+ V) (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x)) (a d : ℕ) :
    ∃ K : IntermediateField ℚ Ω, FiniteDimensional ℚ K ∧
      Module.finrank ℚ K = (p ^ (a + d)) ^ r ∧
      K.fixingSubgroup = Stabilizer.pair b c a d ∧
      Divided K.fixingSubgroup i hi a b ∧ Divided K.fixingSubgroup i hi d c := by
  have hsurj : Function.Surjective b := by
    intro x
    obtain ⟨g, hg, -⟩ := hall x 0
    exact ⟨g, hg⟩
  letI : CompactSpace T := Function.Surjective.compactSpace hb hsurj
  let H := Stabilizer.pair b c a d
  have hcl : IsClosed (H : Set (Ω ≃ₐ[ℚ] Ω)) :=
    (ContinuousDivision.closed b hb a).inter (ContinuousDivision.closed c hc d)
  let K := IntermediateField.fixedField H
  have hfix : K.fixingSubgroup = H :=
    InfiniteGalois.fixingSubgroup_fixedField (⟨H, hcl⟩ : ClosedSubgroup (Ω ≃ₐ[ℚ] Ω))
  have hd : Module.finrank ℚ K = (p ^ (a + d)) ^ r :=
    K.finrank_eq_fixingSubgroup_index.trans
      ((congrArg Subgroup.index hfix).trans (Stabilizer.index hr b c a d hall))
  have hpos : 0 < Module.finrank ℚ K := by
    rw [hd]
    exact pow_pos (pow_pos (Fact.out : p.Prime).pos _) _
  refine ⟨K, FiniteDimensional.of_finrank_pos hpos, hd, hfix, ?_⟩
  rw [hfix]
  have divide (t : cocycles₁ T) (ht : Continuous t) (k : ℕ)
      (hle : H ≤ Stabilizer.single t k) : Divided H i hi k t := by
    obtain ⟨u, hu, he⟩ := ContinuousDivision.exists_divided t ht k H hle
    exact ⟨⟨u, hu, he⟩, ContinuousDivision.integral i hi t k H u he⟩
  exact ⟨divide b hb a inf_le_left, divide c hc d inf_le_right⟩

end TavisRudd.Papers.Sym5FanoFamily.Realization
