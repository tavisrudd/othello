import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-!
# Phase error on an encoded subspace

In a finite orthonormal eigenbasis a Hermitian generator has real entries
`t i`. Its exponential changes the corresponding amplitudes by factors
`exp (I * t i) - 1`. The scalar chord bound therefore controls the error on
each encoded input by the norm of the generator on that input. If the
compressed square of the generator is scalar, this gives a uniform operator
norm estimate without a factor depending on the dimension of the input.
-/

namespace RelativeConicArcs.AMELU

open scoped BigOperators

variable {ι E : Type*} [Fintype ι] [DecidableEq ι]
variable [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]

/-- Multiplication by complex scalars in the standard orthonormal basis. -/
noncomputable def spectralMultiplier (a : ι → ℂ) :
    EuclideanSpace ℂ ι →L[ℂ] EuclideanSpace ℂ ι :=
  Matrix.toEuclideanCLM (n := ι) (𝕜 := ℂ) (Matrix.diagonal a)

private theorem spectralMultiplier_apply_coord (a : ι → ℂ)
    (x : EuclideanSpace ℂ ι) (i : ι) :
    spectralMultiplier a x i = a i * x i := by
  change (WithLp.ofLp (Matrix.toEuclideanCLM (n := ι) (𝕜 := ℂ) (Matrix.diagonal a) x)) i = _
  rw [Matrix.ofLp_toEuclideanCLM, Matrix.mulVec_diagonal]

/-- On each vector, the displacement by the diagonal phase with real angles
`t` has norm at most the norm of the diagonal generator on that vector. -/
theorem norm_phaseResidual_le_generator (t : ι → ℝ) (x : EuclideanSpace ℂ ι) :
    ‖spectralMultiplier (fun i => Complex.exp (Complex.I * t i) - 1) x‖ ≤
      ‖spectralMultiplier (fun i => (t i : ℂ)) x‖ := by
  apply (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  simp only [EuclideanSpace.norm_sq_eq, spectralMultiplier_apply_coord, norm_mul]
  apply Finset.sum_le_sum
  intro i _
  apply pow_le_pow_left₀ (by positivity)
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  simpa only [Complex.norm_real] using Real.norm_exp_I_mul_ofReal_sub_one_le (x := t i)

/-- Let `V` give the coordinates of an encoding in an orthonormal eigenbasis
of a Hermitian generator with angles `t`. If the compressed generator square
is `c² I`, the operator norm of the phase displacement restricted by `V` is
at most `c`. The hypothesis directly specifies the compressed moment; no
isometry assumption on `V` is required for this implication. -/
theorem opNorm_encodedPhaseResidual_le_of_scalar_gram
    (t : ι → ℝ) (V : E →L[ℂ] EuclideanSpace ℂ ι) (c : ℝ) (hc : 0 ≤ c)
    (hGram : let G := (spectralMultiplier (fun i => (t i : ℂ))).comp V
             G.adjoint.comp G = ((c ^ 2 : ℝ) : ℂ) • ContinuousLinearMap.id ℂ E) :
    ‖(spectralMultiplier (fun i => Complex.exp (Complex.I * t i) - 1)).comp V‖ ≤ c := by
  let G := (spectralMultiplier (fun i => (t i : ℂ))).comp V
  change G.adjoint.comp G = _ at hGram
  apply ContinuousLinearMap.opNorm_le_bound _ hc
  intro x
  refine (norm_phaseResidual_le_generator t (V x)).trans ?_
  change ‖G x‖ ≤ c * ‖x‖
  apply (sq_le_sq₀ (norm_nonneg _) (mul_nonneg hc (norm_nonneg _))).mp
  rw [G.apply_norm_sq_eq_inner_adjoint_right, hGram]
  simp only [smul_apply, ContinuousLinearMap.id_apply, inner_smul_right,
    inner_self_eq_norm_sq_to_K]
  change (((c ^ 2 : ℝ) : ℂ) * (‖x‖ : ℂ) ^ 2).re ≤ (c * ‖x‖) ^ 2
  rw [← Complex.ofReal_pow, ← Complex.ofReal_mul, Complex.ofReal_re, mul_pow]

omit [DecidableEq ι] in
/-- For contraction singular values, the Choi defect and the average leakage
differ by at most a factor of two after their common normalization. -/
theorem singularValue_leakage_sandwich (s : ι → ℝ)
    (hs : ∀ i, s i ∈ Set.Icc 0 1) :
    (∑ i, (1 - s i ^ 2)) ≤ 2 * (∑ i, (1 - s i)) ∧
    2 * (∑ i, (1 - s i)) ≤ 2 * (∑ i, (1 - s i ^ 2)) := by
  simp only [Finset.mul_sum]
  constructor
  · apply Finset.sum_le_sum
    intro i _
    nlinarith [sq_nonneg (1 - s i)]
  · apply Finset.sum_le_sum
    intro i _
    nlinarith [mul_nonneg (hs i).1 (sub_nonneg.mpr (hs i).2)]

end RelativeConicArcs.AMELU
