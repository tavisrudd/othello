import RelativeConicArcs.AMELU.MarkedSystematicCodeEquivalence

/-!
# Systematic duals and signed association coordinates

A diagonal map preserves coordinate support. If it sends the dual of
the row space of `[I | A]` onto a row code with the same systematic
half, a nonzero vector in the kernel of `A` would give a nonzero target
word supported on the second half. This forces `A` to be invertible.
For such a block we compute the common factor on all signed association
coordinates when `A` is replaced by its systematic Gale dual.
-/

open Matrix

namespace RelativeConicArcs.AMELU

variable {K : Type*} [Field K] {m : ℕ}

/-- A marked diagonal equivalence from the dual code to a systematic row code
on the same first half forces the original systematic block to be invertible. -/
theorem det_ne_zero_of_markedDualCode_equivalent
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : MarkedDiagonallyEquivalent (FiniteGeom.dualCode (systematicRowCode A e))
      (systematicRowCode B e)) : A.det ≠ 0 := by
  classical
  intro hd
  obtain ⟨v, hv, hAv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
  let z : GenericBasisLabel m K := fun p => Sum.elim 0 v (e.symm p)
  let G := (systematicGeneratorMatrix A).submatrix id e.symm
  have hrow : systematicRowCode A e = FiniteGeom.rowCode G := range_vecMulLinear G
  have hdual : z ∈ FiniteGeom.dualCode (systematicRowCode A e) := by
    rw [hrow, FiniteGeom.mem_dualCode_rowCode_iff_mulVec]
    funext i
    change (∑ p, G i p * z p) = 0
    rw [← e.sum_comp (fun p => G i p * z p), Fintype.sum_sum_type]
    simpa [G, systematicGeneratorMatrix, z, Matrix.mulVec, dotProduct] using congrFun hAv i
  obtain ⟨s, hs, hmap⟩ := h
  have hz : diagonalScaleLinearMap s z ∈ systematicRowCode B e := by
    rw [← hmap]
    exact ⟨z, hdual, rfl⟩
  have hg := (mem_systematicRowCode_iff B e _).mp hz
  apply hv
  funext j
  have hj := congrFun hg j
  change s (e (Sum.inr j)) * z (e (Sum.inr j)) =
    ((fun i => s (e (Sum.inl i)) * z (e (Sum.inl i))) ᵥ* B) j at hj
  simp [z] at hj
  change s (e (Sum.inr j)) * v j = (0 ᵥ* B) j at hj
  rw [Matrix.zero_vecMul] at hj
  exact (mul_eq_zero.mp hj).resolve_left (hs _)

/-- Over a field, Gale duality on an invertible systematic block multiplies
each signed complementary product by `(-1)^m / det(A)^2`, in the same
ordering of the marked columns. -/
theorem systematicAssociationCoordinate_galeDual_scaling
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι K) (hA : A.det ≠ 0) (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate (-(A⁻¹).transpose) σ =
      ((-1 : K) ^ Fintype.card ι / A.det ^ 2) * systematicAssociationCoordinate A σ := by
  have h := normalizedSystematicAssociationCoordinate_galeDual A hA σ
  simp only [systematicAssociationCoordinate_one, Matrix.det_neg, Matrix.det_transpose,
    Matrix.det_nonsing_inv, Ring.inverse_eq_inv] at h
  have hpow : (-1 : K) ^ Fintype.card ι ≠ 0 := pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)
  field_simp [hA, hpow] at h ⊢
  linear_combination h

end RelativeConicArcs.AMELU
