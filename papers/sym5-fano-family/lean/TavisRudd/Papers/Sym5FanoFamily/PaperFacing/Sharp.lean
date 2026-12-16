import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Degree
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Realization

/-!
# Sharp degree for the chosen pair

Start from independent residual classes. A single intermediate field
realizes both divisions continuously. Its degree divides the degree
of every other field of integrality for this pair. The choice of the
two directions and the exclusion of further ones are separate steps.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Sharp

open groupCohomology Denominators Realization
open scoped Pointwise

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω] [IsGalois ℚ Ω]
  {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [Module.Finite ℤ_[p] T] [Module.Free ℤ_[p] T]
  [TopologicalSpace T] [T2Space T] [ContinuousSMul ℤ_[p] T]
  {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)} {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- The stabilizer field attains the degree bound for both divided
classes, and its degree divides every competing degree. -/
theorem sharp_degree [Representation.IsIrreducible A.ρ]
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
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (a d index : ℕ) (hindex : index = p ^ (a + d)) :
    ∃ K : IntermediateField ℚ Ω, FiniteDimensional ℚ K ∧
      Module.finrank ℚ K = index ^ 6 ∧ K.fixingSubgroup = Stabilizer.pair b c a d ∧
      Divided K.fixingSubgroup j hj a b ∧ Divided K.fixingSubgroup j hj d c ∧
      ∀ L : IntermediateField ℚ Ω, FiniteDimensional ℚ L →
        IntegralOver L.fixingSubgroup j hj a b → IntegralOver L.fixingSubgroup j hj d c →
        Module.finrank ℚ K ∣ Module.finrank ℚ L := by
  have hall := Lift.integral_image hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he
  have hsurj (x y : T) : ∃ g, b g = x ∧ c g = y := by
    obtain ⟨g, -, hg⟩ := hall x y
    exact ⟨g, hg⟩
  obtain ⟨K, hK, hd, hfix, h₁, h₂⟩ := exists_field hr b c hb hc hsurj j hj a d
  rw [← hindex] at hd
  refine ⟨K, hK, hd, hfix, h₁, h₂, ?_⟩
  intro L hL hbL hcL
  rw [hd]
  exact (Division.degree_dvd hr q.ker hT b c hall j hj hinj hspan L a d index
    hindex hbL hcL).1

end TavisRudd.Papers.Sym5FanoFamily.Sharp
