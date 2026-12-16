import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Witness
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Sharp

/-!
# Exact integrality in the chosen coordinates

Use the original integral basis for coordinates in the rational plane.
Each element of the elementary-divisor lattice has a continuous integral
representative over the stabilizer field. Even allowing arbitrary rational
coboundaries cannot add any further direction.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.ExactLattice

open groupCohomology Denominators Realization Combination Witness
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [Module.Finite ℤ_[p] T] [Module.Free ℤ_[p] T]
  [TopologicalSpace T] [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- Over the simultaneous stabilizer, abstract cohomological integrality
is equivalent to the two valuation bounds. These bounds even give a
continuous integral representative with pointwise equality. -/
theorem criterion (hr : Module.finrank ℤ_[p] T = 6)
    (C : Subgroup (Ω ≃ₐ[ℚ] Ω)) (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (b c : cocycles₁ T) (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (H : Subgroup (Ω ≃ₐ[ℚ] Ω)) (a d : ℕ) (hH : H = Stabilizer.pair b c a d)
    (hb : Divided H j hj a b) (hc : Divided H j hj d c) (α β : ℚ_[p]) :
    (Integral H j hj b c α β ↔ InLattice a d α β) ∧
      (InLattice a d α β → Pointwise H j hj b c α β) := by
  obtain ⟨u, hu, he⟩ := hb.1
  obtain ⟨v, hv, hf⟩ := hc.1
  have hs := sufficient H j hj hlin b c u v hu hv he hf (α := α) (β := β)
  refine ⟨⟨?_, fun h => Witness.integral (hs h)⟩, hs⟩
  rw [hH]
  exact necessary (n := 5) hr C hC hinj hlin hspan hall

variable [IsGalois ℚ Ω] {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  [T2Space T] {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)}

/-- The field of degree s⁶ realizes precisely the given elementary-divisor
lattice in the plane of two independent classes, with continuous witnesses. -/
theorem exact_of_independent [Representation.IsIrreducible A.ρ]
    (hr : Module.finrank ℤ_[p] T = 6)
    (hp : 2 < p) (q : (Ω ≃ₐ[ℚ] Ω) →* Q) (hq : Continuous q)
    (hT : ∀ n ∈ q.ker, ∀ x : T, T.ρ n x = x)
    (hk : ∀ n ∈ q.ker, ∀ x : A, A.ρ n x = x)
    (z : Ω ≃ₐ[ℚ] Ω) (hz : ∀ g, Commute (q z) (q g)) (hs : ∀ x : A, A.ρ z x = -x)
    (u : Ω ≃ₐ[ℚ] Ω) (v : A) (hv : v ≠ 0) (hu : A.ρ u v = v)
    (hline : ∀ x, A.ρ u x = x → ∃ a : ZMod p, x = a • v)
    (s t : cocycles₁ A) (hi : LinearIndependent (ZMod p) ![H1π A s, H1π A t])
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (e : (T ⧸ (p : ℤ_[p]) • (⊤ : Submodule ℤ_[p] T)) ≃+ A)
    (he : ∀ n ∈ q.ker, e (Submodule.Quotient.mk (b n)) = s n ∧
      e (Submodule.Quotient.mk (c n)) = t n)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (a d index : ℕ) (hindex : index = p ^ (a + d)) :
    ∃ K : IntermediateField ℚ Ω, FiniteDimensional ℚ K ∧
      Module.finrank ℚ K = index ^ 6 ∧ K.fixingSubgroup = Stabilizer.pair b c a d ∧
      ∀ α β : ℚ_[p],
        (Integral K.fixingSubgroup j hj b c α β ↔ InLattice a d α β) ∧
        (InLattice a d α β → Pointwise K.fixingSubgroup j hj b c α β) := by
  obtain ⟨K, hK, hd, hfix, h₁, h₂, -⟩ :=
    Sharp.sharp_degree hr hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he
      j hj hinj hspan a d index hindex
  have hall := Lift.integral_image hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he
  exact ⟨K, hK, hd, hfix, criterion hr q.ker hT j hj hinj hlin hspan b c hall
    K.fixingSubgroup a d hfix h₁ h₂⟩

end TavisRudd.Papers.Sym5FanoFamily.ExactLattice
