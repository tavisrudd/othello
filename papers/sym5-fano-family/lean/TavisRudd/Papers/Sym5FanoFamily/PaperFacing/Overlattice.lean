import TavisRudd.Papers.Sym5FanoFamily.Cohomology.FieldRestriction
import TavisRudd.Papers.Sym5FanoFamily.Cohomology.PlaneClasses
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Saturation
import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Transport

/-!
# Realization of an actual over-lattice in global cohomology

Start with the two global classes. For every finite-index extension
of their integral span in rational H¹, a single field realizes the
given submodule inside the rational plane. Its degree divides every
competing degree. The arithmetic hypotheses remain explicit.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Overlattice

open groupCohomology GlobalClasses PlaneClasses BasisTransport FieldRestriction
open scoped Pointwise ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {Ω : Type} [Field Ω] [Algebra ℚ Ω]
  {T : Rep ℤ_[p] (Ω ≃ₐ[ℚ] Ω)} [TopologicalSpace T]
  {V : Rep ℚ_[p] (Ω ≃ₐ[ℚ] Ω)}

/-- Exact integrality on the original plane over one field, continuous
witnesses on M and divisibility for every finite competing field. -/
def Conclusion (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) (M : Submodule ℤ_[p] (H1 V)) : Prop :=
  (M : Set (H1 V)) ⊆ plane j hj b c ∧
  (∃ K : IntermediateField ℚ Ω, FiniteDimensional ℚ K ∧
    Module.finrank ℚ K = Nat.card (M ⧸ (lattice j hj b c).submoduleOf M) ^ 6 ∧
    ∀ x : H1 V, x ∈ plane j hj b c →
      (IntegralAt K.fixingSubgroup j hj x ↔ x ∈ M) ∧
      (x ∈ M → ContinuousAt K.fixingSubgroup j hj x)) ∧
  ∀ L : IntermediateField ℚ Ω, FiniteDimensional ℚ L →
    (∀ x : H1 V, x ∈ M → IntegralAt L.fixingSubgroup j hj x) →
    Nat.card (M ⧸ (lattice j hj b c).submoduleOf M) ^ 6 ∣ Module.finrank ℚ L

/-- Replace the adapted coordinates by the corresponding global classes
and test restriction using the induced map on H¹. -/
theorem from_adapted (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (b c : cocycles₁ T) (M : Submodule ℤ_[p] (H1 V))
    (h : lattice j hj b c ≤ M) [Finite (M ⧸ (lattice j hj b c).submoduleOf M)]
    (y : Module.Basis (Fin 2) ℤ_[p] ((lattice j hj b c).submoduleOf M))
    (w : Module.Basis (Fin 2) ℤ_[p] M) (a : Fin 2 → ℕ)
    (hd : ∀ i, (y i : M) = (p : ℤ_[p]) ^ a i • w i)
    (B : Fin 2 → cocycles₁ T) (hB : ∀ i, rationalClass j hj (B i) = ((y i : M) : H1 V))
    (hr : Transport.Realizes w a (Nat.card (M ⧸ (lattice j hj b c).submoduleOf M))
      j hj (B 0) (B 1)) : Conclusion j hj b c M := by
  have scaled (i : Fin 2) :
      rationalClass j hj (B i) = (p : ℚ_[p]) ^ a i • (w i : H1 V) := by
    rw [hB, hd]
    change (((p : ℤ_[p]) ^ a i : ℤ_[p]) : ℚ_[p]) • (w i : H1 V) = _
    rw [PadicInt.coe_pow, PadicInt.coe_natCast]
  obtain ⟨⟨K, hK, hdeg, -, he⟩, hlower⟩ := hr
  refine ⟨@Plane.contained p _ (H1 V) (pair j hj b c) M
    (inferInstanceAs (Finite (M ⧸ (lattice j hj b c).submoduleOf M))), ⟨K, hK, hdeg, ?_⟩, ?_⟩
  · intro x hx
    obtain ⟨α, β, heq⟩ := Plane.expand (X := pair j hj b c) h y hx
    change α • ((y 0 : M) : H1 V) + β • ((y 1 : M) : H1 V) = x at heq
    rw [← hB, ← hB] at heq
    rw [← heq]
    have hm : α • rationalClass j hj (B 0) + β • rationalClass j hj (B 1) ∈ M ↔
        Transport.Coordinates w a α β := by
      rw [scaled, scaled, ← mul_smul, ← mul_smul]
      exact Plane.mem_iff w _ _
    exact ⟨(pair_iff K.fixingSubgroup j hj (B 0) (B 1) α β).trans
      ((he α β).1.trans hm.symm), fun hx' =>
        of_pointwise K.fixingSubgroup j hj (B 0) (B 1) α β ((he α β).2 (hm.mp hx'))⟩
  · intro L hL hint
    have hi (i : Fin 2) : Denominators.IntegralOver L.fixingSubgroup j hj (a i) (B i) := by
      apply (divided_iff L.fixingSubgroup j hj (B i) (a i)).mp
      have hp : (p : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
      rw [scaled, inv_smul_smul₀ (pow_ne_zero _ hp)]
      exact hint _ (w i).property
    exact hlower L hL (hi 0) (hi 1)

variable [IsGalois ℚ Ω] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
  [T2Space T] [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]

/-- Joint attainment gives the degree theorem for every finite-index
extension in rational H¹ of the original integral span. -/
theorem of_joint (hr : Module.finrank ℤ_[p] T = 6)
    (C : Subgroup (Ω ≃ₐ[ℚ] Ω)) [C.Normal] (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (b c : cocycles₁ T) (hb : Continuous b) (hc : Continuous c)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (M : Submodule ℤ_[p] (H1 V)) (h : lattice j hj b c ≤ M)
    [Finite (M ⧸ (lattice j hj b c).submoduleOf M)] : Conclusion j hj b c M := by
  have hsat := Saturation.of_joint (n := 5) hr C hC b c hb hc hall j hj hinj hlin hspan
  have hi : LinearIndependent ℚ_[p] (pair j hj b c) := hsat.1
  obtain ⟨E, hE⟩ := Plane.initial hi h
  letI := Module.IsTorsionFree.trans_faithfulSMul ℤ_[p] ℚ_[p] (H1 V)
  obtain ⟨y, w, a, hd, -, ht⟩ := Transport.of_joint ((lattice j hj b c).submoduleOf M)
    E hr C hC b c hb hc hall j hj hinj hlin hspan
  exact from_adapted j hj b c M h y w a hd (fun i => family E b c (y i))
    (fun i => represents j hj b c hlin E hE (y i)) ht

variable {Q : Type*} [Group Q] [TopologicalSpace Q] [T1Space Q]
  {A : Rep (ZMod p) (Ω ≃ₐ[ℚ] Ω)}

/-- Starting from residual independence for the initial pair, derive
the exact integrality locus and optimal degree for the given M. -/
theorem of_independent [Representation.IsIrreducible A.ρ]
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
    (M : Submodule ℤ_[p] (H1 V)) (h : lattice j hj b c ≤ M)
    [Finite (M ⧸ (lattice j hj b c).submoduleOf M)] : Conclusion j hj b c M :=
  of_joint hr q.ker hT b c hb hc
    (Lift.integral_image hp q hq hT hk z hz hs u v hv hu hline s t hi b c hb hc e he)
    j hj hinj hlin hspan M h

end TavisRudd.Papers.Sym5FanoFamily.Overlattice
