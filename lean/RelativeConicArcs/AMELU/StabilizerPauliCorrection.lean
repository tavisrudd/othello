import RelativeConicArcs.AMELU.PauliRayCorrection

/-!
# Pauli correction from the marginal expansion of an additive AME state

The full marginal gives the target span. Weyl coefficients of mixed
outer products on a prescribed half separate vectors because nonzero
stabilizer labels cannot be supported there.
-/

namespace RelativeConicArcs.AMELU.AdditiveStabilizerState

open Matrix Module
open scoped ComplexConjugate

variable {m : ℕ} {𝕜 𝔽 : Type*} [Field 𝕜] [Field 𝔽] [Algebra 𝕜 𝔽]
  [FiniteDimensional 𝕜 𝔽] [Fintype 𝔽] [DecidableEq 𝔽] {w : WeylConvention 𝔽}
  (P : AdditiveStabilizerState m 𝕜 𝔽 w)

local notation "I" => GenericParty m
local notation "W" => finiteProductWeylMatrix (ι := I) w
local notation "F" => finiteProductWeylFunctional (ι := I) w

private theorem full_coeff (s : I → 𝔽 × 𝔽) :
    F s (vecMulVec P.state (star P.state)) =
      ((Fintype.card 𝔽 : ℂ) ^ Fintype.card I)⁻¹ *
        P.projector.projectorLiftWeylCoefficient s := by
  classical
  let D : Finset I := Finset.univ
  let e : (I → 𝔽) ≃ (D → 𝔽) :=
    { toFun := fun x i => x i
      invFun := fun y i => y ⟨i, Finset.mem_univ i⟩
      left_inv := by intro x; rfl
      right_inv := by intro y; rfl }
  let t : D → 𝔽 × 𝔽 := fun i => s i
  have ext : genericExtendAdditivePauliLabel D t = s := by
    funext i
    simp [genericExtendAdditivePauliLabel, D, t]
  have h := P.marginalWeylExpansion D t
  rw [AdditiveStabilizerProjector.marginalWeylCoefficient, ext,
    show D.card = Fintype.card I from Finset.card_univ] at h
  rw [← h]
  unfold genericMarginalWeylCoefficient
  simp only [finiteProductWeylFunctional, LinearMap.coe_mk, AddHom.coe_mk,
    show D.card = Fintype.card I from Finset.card_univ]
  congr 1
  apply Fintype.sum_equiv e
  intro x
  congr 1
  · let j : I ≃ D := ⟨fun i => ⟨i, Finset.mem_univ _⟩, Subtype.val, fun _ => rfl, fun _ => rfl⟩
    apply Fintype.prod_equiv j
    intro i
    rfl
  · letI : IsEmpty {i : I // i ∉ D} := ⟨fun i => i.property (Finset.mem_univ _)⟩
    rw [genericMarginalEntry, Fintype.sum_unique]
    have ass (y : D → 𝔽) : genericAssembleLabel D y default = e.symm y := by
      funext i
      simp [genericAssembleLabel, D, e]
    rw [ass, ass]
    rfl

private theorem coeff_zero (s : I → 𝔽 × 𝔽) (hs : s ∉ P.projector.labelSpace) :
    F s (vecMulVec P.state (star P.state)) = 0 := by
  classical
  simp [P.full_coeff, AdditiveStabilizerProjector.projectorLiftWeylCoefficient, hs]

private theorem coeff_ne : F 0 (vecMulVec P.state (star P.state)) ≠ 0 := by
  classical
  rw [P.full_coeff, AdditiveStabilizerProjector.projectorLiftWeylCoefficient,
    dif_pos (P.projector.labelSpace.zero_mem)]
  exact mul_ne_zero (inv_ne_zero (pow_ne_zero _ (by exact_mod_cast Fintype.card_ne_zero)))
    (P.projector.liftCoefficient_ne_zero _)

/-- The outer product lies in the Weyl span of the projector label space. -/
theorem outer_mem_weyl_span :
    vecMulVec P.state (star P.state) ∈ Submodule.span ℂ
      (W '' (P.projector.labelSpace : Set _)) := by
  classical
  let A := vecMulVec P.state (star P.state)
  have h : (∑ s, F s A • W s) = A := by
    simp_rw [← finiteProductWeylCoordinateEquiv_apply, ← finiteProductWeylBasis_apply]
    exact (finiteProductWeylBasis w).sum_repr A
  change A ∈ _
  rw [← h]
  apply Submodule.sum_mem
  intro s _
  by_cases hs : s ∈ P.projector.labelSpace
  · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨s, hs, rfl⟩)
  · simp [A, P.coeff_zero s hs]

private theorem shifted_coeff (v s : I → 𝔽 × 𝔽) (A : FiniteProductMatrix 𝔽 I) :
    F v (W s * A) =
      F (v - s) A * ∏ i, w.character ((s i).2 * ((v - s) i).1) := by
  have h : A ∈ Submodule.span ℂ (Set.range (finiteProductWeylBasis (ι := I) w)) := by
    rw [Basis.span_eq]; exact Submodule.mem_top
  induction h using Submodule.span_induction with
  | mem B hb =>
    obtain ⟨t, rfl⟩ := hb
    have mul : W s * W t = (∏ i, w.character ((s i).2 * (t i).1)) • W (s+t) := by
      unfold finiteProductWeylMatrix
      rw [finiteProductTensorMatrix_mul]
      ext x y
      rw [Matrix.smul_apply, smul_eq_mul]
      unfold finiteProductTensorMatrix
      rw [← Finset.prod_mul_distrib]
      simp [weylMatrix_mul]
    rw [finiteProductWeylBasis_apply, mul, map_smul, finiteProductWeylFunctional_weylMatrix,
      finiteProductWeylFunctional_weylMatrix, smul_eq_mul]
    by_cases hv : v - s = t
    · subst t
      simp
    · simp [hv, show v ≠ s + t by intro e; apply hv; rw [e, add_comm, add_sub_cancel_right]]
  | zero => simp
  | add A B _ _ ha hb => rw [mul_add, map_add, ha, hb, map_add, add_mul]
  | smul c A _ ha => rw [Matrix.mul_smul, map_smul, ha, map_smul, smul_eq_mul, smul_eq_mul, mul_assoc]

end RelativeConicArcs.AMELU.AdditiveStabilizerState
