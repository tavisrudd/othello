import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.TransvectantEquivarianceEntries

/-!
# The transvectant presentation `Q₁` is `SL₂`-equivariant

`Q₁(x)_ij = ((e_i, e_j)_3, ξ)_4` is built from transvectants, which are covariant
under every linear substitution.  For the integral table `transvectantTensorOne`
this is checked directly: for every `2 × 2` matrix `g` over a field `K` with
`2 ≠ 0`, `g · Q₁ = (det g)⁷ Q₁` (`presentationAction_transvectantOne`), where
`g · N` is `presentationAction`.  In particular `Q₁` is fixed by all of `SL₂(K)`,
not only by the binary icosahedral group.

The entries `(k, a, b)` with `a < b` are `presentationAction_transvectantOne_upper`;
the entries with `a ≥ b` follow because both sides are skew and `2 ≠ 0`.
-/

namespace TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil

open Finset Matrix

/-- The action on linear maps preserves skewness of the Gram matrices. -/
theorem presentationAction_skew {R : Type*} [CommRing R] (g : Matrix (Fin 2) (Fin 2) R)
    (N : Fin 5 → Matrix (Fin 6) (Fin 6) R) (hN : ∀ k, (N k)ᵀ = -N k) (k : Fin 5) :
    (presentationAction g N k)ᵀ = -presentationAction g N k := by
  simp only [presentationAction, transpose_sum, transpose_smul, transpose_mul, transpose_transpose,
    hN, Matrix.mul_neg, Matrix.neg_mul, smul_neg, Finset.sum_neg_distrib, Matrix.mul_assoc]

/-- `Q₁` is `GL₂`-equivariant up to `(det g)⁷`: `g · Q₁ = (det g)⁷ Q₁` for every
`2 × 2` matrix `g` over a field with `2 ≠ 0`. -/
theorem presentationAction_transvectantOne {K : Type*} [Field K] (h2 : (2 : K) ≠ 0)
    (g : Matrix (Fin 2) (Fin 2) K) :
    presentationAction g (ringTensor K transvectantTensorOne) =
      g.det ^ 7 • ringTensor K transvectantTensorOne := by
  have hQ : ∀ k, (ringTensor K transvectantTensorOne k)ᵀ = -ringTensor K transvectantTensorOne k := by
    intro k
    ext i j
    have hint : ∀ k, (transvectantTensorOne k)ᵀ = -transvectantTensorOne k := by decide
    have := congrFun (congrFun (hint k) i) j
    simp only [transpose_apply, Matrix.neg_apply] at this
    simp [ringTensor, this]
  have hskewL := presentationAction_skew g _ hQ
  have hskewR : ∀ k, ((g.det ^ 7 • ringTensor K transvectantTensorOne) k)ᵀ =
      -(g.det ^ 7 • ringTensor K transvectantTensorOne) k := by
    intro k
    simp [transpose_smul, hQ k]
  have hdiag : ∀ (M : Matrix (Fin 6) (Fin 6) K), Mᵀ = -M → ∀ i, M i i = 0 := by
    intro M hM i
    have := congrFun (congrFun hM i) i
    simp only [transpose_apply, Matrix.neg_apply] at this
    have h2M : 2 * M i i = 0 := by linear_combination this
    exact (mul_eq_zero.1 h2M).resolve_left h2
  funext k
  ext a b
  rw [det_fin_two]
  rcases lt_trichotomy a b with hab | rfl | hab
  · rw [presentationAction_transvectantOne_upper g k a b hab, Pi.smul_apply, Matrix.smul_apply,
      smul_eq_mul]
  · rw [hdiag _ (hskewL k) a]
    have := hdiag _ (hskewR k) a
    rw [det_fin_two] at this
    exact this.symm
  · have e1 := congrFun (congrFun (hskewL k) b) a
    have e2 := congrFun (congrFun (hskewR k) b) a
    simp only [transpose_apply, Matrix.neg_apply] at e1 e2
    rw [det_fin_two] at e2
    rw [e1, e2, presentationAction_transvectantOne_upper g k b a hab, Pi.smul_apply,
      Matrix.smul_apply, smul_eq_mul]

end TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil
