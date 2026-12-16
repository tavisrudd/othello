import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.PowerQuotient
import TavisRudd.Papers.Sym5FanoFamily.Cohomology.Denominators
import TavisRudd.Papers.Sym5FanoFamily.GroupTheory.RelativeIndex
import Mathlib.FieldTheory.KrullTopology

/-!
# Degree divisibility for two divided classes

On the full Tate kernel the two cocycles give a surjection onto
the product of the two division targets. On the intersection with
the field subgroup both coordinates vanish. The latter subgroup
need not be normal. The exponents may differ and either may be zero.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Division

open groupCohomology Denominators

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}

/-- Restrict both cocycles to C, then reduce them at the two prescribed
depths. Multiplicative notation on the target lets us count group cosets. -/
noncomputable def translationPair (C : Subgroup G)
    (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x) (b c : cocycles₁ T) (a d : ℕ) :
    C →* Multiplicative
      (QuotSMulTop ((p : ℤ_[p]) ^ a) T × QuotSMulTop ((p : ℤ_[p]) ^ d) T) where
  toFun g := Multiplicative.ofAdd
    (Submodule.Quotient.mk (b g.val), Submodule.Quotient.mk (c g.val))
  map_one' := by
    apply Multiplicative.toAdd.injective
    exact Prod.ext (congrArg Submodule.Quotient.mk (cocycles₁_map_one b))
      (congrArg Submodule.Quotient.mk (cocycles₁_map_one c))
  map_mul' g h := by
    have add (t : cocycles₁ T) : t (g.val * h.val) = t g.val + t h.val := by
      rw [(mem_cocycles₁_iff t).mp t.property, hC _ g.property, add_comm]
    apply Multiplicative.toAdd.injective
    exact Prod.ext (congrArg Submodule.Quotient.mk (add b))
      (congrArg Submodule.Quotient.mk (add c))

/-- Simultaneous attainment in the lattice implies simultaneous
attainment in the two possibly different quotients. -/
theorem pair_surjective (C : Subgroup G)
    (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x) (b c : cocycles₁ T) (a d : ℕ)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y) :
    Function.Surjective (translationPair C hC b c a d) := by
  intro w
  obtain ⟨x, hx⟩ := Submodule.Quotient.mk_surjective _ w.toAdd.1
  obtain ⟨y, hy⟩ := Submodule.Quotient.mk_surjective _ w.toAdd.2
  obtain ⟨g, hg, hb, hc⟩ := hall x y
  refine ⟨⟨g, hg⟩, Multiplicative.toAdd.injective (Prod.ext ?_ ?_)⟩
  · exact (congrArg Submodule.Quotient.mk hb).trans hx
  · exact (congrArg Submodule.Quotient.mk hc).trans hy

/-- For a free lattice of rank r the r-th power of the product of
the elementary divisors divides the index of every subgroup over
which both divided classes become integral. -/
theorem index_dvd [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
    {r : ℕ} (hr : Module.finrank ℤ_[p] T = r)
    (C H : Subgroup G) [C.Normal] (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (b c : cocycles₁ T) (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (i : T →+ V) (hi : ∀ g x, i (T.ρ g x) = V.ρ g (i x))
    (hinj : Function.Injective i)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = i x)
    (a d : ℕ) (hb : IntegralOver H i hi a b) (hc : IntegralOver H i hi d c) :
    (p ^ (a + d)) ^ r ∣ H.index := by
  rw [← PowerQuotient.card_pair hr a d, Nat.card_congr Multiplicative.ofAdd]
  refine RelativeIndex.card_dvd_index C H (translationPair C hC b c a d)
    (pair_surjective C hC b c a d hall) ?_
  intro g hg
  apply Multiplicative.toAdd.injective
  exact Prod.ext (zero_on_intersection hinj hspan hb hg (hC _ g.property))
    (zero_on_intersection hinj hspan hc hg (hC _ g.property))

variable {Ω : Type} [Field Ω] [Algebra ℚ Ω] [IsGalois ℚ Ω]
  {L : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} {U : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- The rank-six degree lower bound for an intermediate number field.
Only the ambient extension is required to be Galois. -/
theorem degree_dvd [Module.Free ℤ_[p] L] [Module.Finite ℤ_[p] L]
    (hr : Module.finrank ℤ_[p] L = 6)
    (C : Subgroup (Ω ≃ₐ[ℚ] Ω)) [C.Normal] (hC : ∀ g ∈ C, ∀ x : L, L.ρ g x = x)
    (b c : cocycles₁ L) (hall : ∀ x y : L, ∃ g ∈ C, b g = x ∧ c g = y)
    (i : L →+ U) (hi : ∀ g x, i (L.ρ g x) = U.ρ g (i x))
    (hinj : Function.Injective i)
    (hspan : ∀ w : U, ∃ m : ℕ, ∃ x : L, (p : ℚ_[p]) ^ m • w = i x)
    (K : IntermediateField ℚ Ω) [FiniteDimensional ℚ K]
    (a d s : ℕ) (hs : s = p ^ (a + d))
    (hb : IntegralOver K.fixingSubgroup i hi a b)
    (hc : IntegralOver K.fixingSubgroup i hi d c) :
    s ^ 6 ∣ Module.finrank ℚ K ∧ s ^ 6 ≤ Module.finrank ℚ K := by
  have h : s ^ 6 ∣ Module.finrank ℚ K := by
    rw [hs, K.finrank_eq_fixingSubgroup_index]
    exact index_dvd hr C K.fixingSubgroup hC b c hall i hi hinj hspan a d hb hc
  exact ⟨h, Nat.le_of_dvd Module.finrank_pos h⟩

end TavisRudd.Papers.Sym5FanoFamily.Division
