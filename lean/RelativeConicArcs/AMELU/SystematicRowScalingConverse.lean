import RelativeConicArcs.AMELU.MarkedSystematicCodeEquivalence

/-!
# Converse to diagonal scaling of systematic row codes

For square matrices over a field, a diagonal equivalence in fixed labelled
coordinates between their systematic row codes forces one matrix to be
obtained from the other by nonzero row and column multipliers. No rank or
minimum-distance hypothesis is used.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- A marked diagonal equivalence between systematic row codes determines
nonzero row and column factors carrying the first matrix to the second. -/
theorem exists_row_column_scaling_of_markedDiagonallyEquivalent
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e)) :
    ∃ l r : Fin m → K, (∀ i, l i ≠ 0) ∧ (∀ j, r j ≠ 0) ∧
      ∀ i j, B i j = l i * A i j * r j := by
  classical
  obtain ⟨s, hs, hmap⟩ := h
  refine ⟨fun i => (s (e (.inl i)))⁻¹, fun j => s (e (.inr j)),
    fun i => inv_ne_zero (hs _), fun j => hs _, ?_⟩
  intro i j
  let G := (systematicGeneratorMatrix A).submatrix id e.symm
  let v : Fin m → K := Pi.single i 1
  let x := Matrix.vecMul v G
  have hx : x ∈ systematicRowCode A e := ⟨v, rfl⟩
  have hy : diagonalScaleGenericLabel s x ∈ systematicRowCode B e := by
    rw [← hmap]
    exact ⟨x, hx, rfl⟩
  have hgraph := congrFun ((mem_systematicRowCode_iff B e _).mp hy) j
  have hleft (k : Fin m) : x (e (.inl k)) = v k := by
    simp only [x, G, Matrix.vecMul_apply_eq_sum, Matrix.submatrix_apply, id_eq,
      e.symm_apply_apply, systematicGeneratorMatrix, Sum.elim_inl]
    exact congrFun (Matrix.vecMul_one v) k
  have hright : x (e (.inr j)) = A i j := by
    simp [x, G, v, systematicGeneratorMatrix]
  simp only [diagonalScaleGenericLabel, hleft, hright, Matrix.vecMul_apply_eq_sum] at hgraph
  have hsum : (∑ k : Fin m, s (e (.inl k)) * v k * B k j) =
      s (e (.inl i)) * B i j := by
    rw [Finset.sum_eq_single i]
    · simp [v]
    · intro k hk hki
      simp [v, hki]
    · simp
  rw [hsum] at hgraph
  have hn := hs (e (.inl i))
  field_simp [hn]
  linear_combination -hgraph

end RelativeConicArcs.AMELU
