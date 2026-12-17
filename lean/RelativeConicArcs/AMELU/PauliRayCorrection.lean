import RelativeConicArcs.AMELU.GenericSubsystemWeyl
import RelativeConicArcs.AMELU.ProjectiveClifford
import RelativeConicArcs.AMELU.StabilizerAMERigidity
import Mathlib.LinearAlgebra.Dimension.OrzechProperty

/-!
# Aligning stabilizer rays by a product Pauli

Fix a finite family of sites over one finite field and a nontrivial additive
character. Suppose a prescribed operator transports the source stabilizer
axes to axes spanning the target rank-one density matrix. The image vector
is a joint eigenvector for these axes. Its product Weyl translates remain
joint eigenvectors and span the full state space. The target density matrix
therefore acts nontrivially on at least one translate and sends that translate
to its own line. This proves existence of a correction without estimating
its distance from the identity.
-/

namespace RelativeConicArcs.AMELU

open Matrix Module
open scoped ComplexConjugate

variable {𝔽 ι : Type*} [Field 𝔽] [Fintype 𝔽] [DecidableEq 𝔽]
  [Fintype ι] [DecidableEq ι]

private theorem swap_product_weyls (w : WeylConvention 𝔽) (s v : ι → 𝔽 × 𝔽) :
    ∃ c : ℂ, finiteProductWeylMatrix w s * finiteProductWeylMatrix w v =
      c • (finiteProductWeylMatrix w v * finiteProductWeylMatrix w s) := by
  refine ⟨∏ i, w.character ((s i).2 * (v i).1 - (v i).2 * (s i).1), ?_⟩
  unfold finiteProductWeylMatrix
  rw [finiteProductTensorMatrix_mul, finiteProductTensorMatrix_mul]
  ext x y
  rw [Matrix.smul_apply, smul_eq_mul]
  unfold finiteProductTensorMatrix
  rw [← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  simp only [weylMatrix_mul, Matrix.smul_apply, smul_eq_mul]
  rw [← mul_assoc, ← AddChar.map_add_eq_mul, sub_add_cancel,
    add_comm (v i).1, add_comm (v i).2]

private theorem product_weyl_orbit_spans (w : WeylConvention 𝔽)
    {x : (ι → 𝔽) → ℂ} (hx : x ≠ 0) :
    ⊤ ≤ Submodule.span ℂ (Set.range fun v => finiteProductWeylMatrix w v *ᵥ x) := by
  let S := Submodule.span ℂ (Set.range fun v => finiteProductWeylMatrix w v *ᵥ x)
  have all (M : FiniteProductMatrix 𝔽 ι) : M *ᵥ x ∈ S := by
    have hm : M ∈ Submodule.span ℂ (Set.range (finiteProductWeylBasis (ι := ι) w)) := by
      rw [Basis.span_eq]; exact Submodule.mem_top
    induction hm using Submodule.span_induction with
    | mem A ha =>
      obtain ⟨v, rfl⟩ := ha
      rw [finiteProductWeylBasis_apply]
      exact Submodule.subset_span ⟨v, rfl⟩
    | zero => rw [zero_mulVec]; exact S.zero_mem
    | add A B _ _ ha hb => rw [add_mulVec]; exact S.add_mem ha hb
    | smul c A _ ha => rw [smul_mulVec]; exact S.smul_mem c ha
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hx
  change x j ≠ 0 at hj
  intro y _
  have h := all (vecMulVec y (Pi.single j 1))
  have hv : vecMulVec y (Pi.single j 1) *ᵥ x = x j • y := by
    rw [vecMulVec_mulVec, single_one_dotProduct]
    funext t
    exact mul_comm _ _
  rw [hv] at h
  simpa [hj] using S.smul_mem (x j)⁻¹ h

private theorem detected_translate (w : WeylConvention 𝔽)
    {x : (ι → 𝔽) → ℂ} (hx : x ≠ 0)
    (P : FiniteProductMatrix 𝔽 ι) (hP : P ≠ 0) :
    ∃ v : ι → 𝔽 × 𝔽, P *ᵥ (finiteProductWeylMatrix w v *ᵥ x) ≠ 0 := by
  by_contra! h
  have hker : ⊤ ≤ LinearMap.ker (Matrix.mulVecLin P) :=
    (product_weyl_orbit_spans w hx).trans (Submodule.span_le.mpr (by
      rintro _ ⟨v, rfl⟩
      exact h v))
  apply hP
  ext i k
  have hk : P *ᵥ Pi.single k 1 = 0 := hker Submodule.mem_top
  simpa [mulVec, dotProduct_single_one] using congrFun hk i

/-- Let a nonzero state be a joint eigenvector of product Weyl operators
indexed by a set of labels. If the density matrix of a nonzero target is
in the complex span of those operators, a product Weyl operator sends
the state to a nonzero multiple of the target. No normalization is needed. -/
theorem exists_pauli_ray_of_projector_span (w : WeylConvention 𝔽)
    (L : Set (ι → 𝔽 × 𝔽)) {x φ : (ι → 𝔽) → ℂ}
    (hx : x ≠ 0) (hφ : φ ≠ 0)
    (he : ∀ s ∈ L, ∃ a : ℂ, finiteProductWeylMatrix w s *ᵥ x = a • x)
    (hp : vecMulVec φ (star φ) ∈ Submodule.span ℂ (finiteProductWeylMatrix w '' L)) :
    ∃ (v : ι → 𝔽 × 𝔽) (c : ℂ), c ≠ 0 ∧ finiteProductWeylMatrix w v *ᵥ x = c • φ := by
  have hn : vecMulVec φ (star φ) ≠ 0 := by
    obtain ⟨j, hj⟩ := Function.ne_iff.mp hφ
    change φ j ≠ 0 at hj
    intro h
    simpa [vecMulVec, hj] using congrFun (congrFun h j) j
  obtain ⟨v, hv⟩ := detected_translate w hx _ hn
  let y := finiteProductWeylMatrix w v *ᵥ x
  have invariant (M : FiniteProductMatrix 𝔽 ι)
      (hm : M ∈ Submodule.span ℂ (finiteProductWeylMatrix w '' L)) :
      ∃ a : ℂ, M *ᵥ y = a • y := by
    induction hm using Submodule.span_induction with
    | mem A ha =>
      obtain ⟨s, hs, rfl⟩ := ha
      obtain ⟨a, h⟩ := he s hs
      obtain ⟨b, hb⟩ := swap_product_weyls w s v
      refine ⟨b * a, ?_⟩
      unfold y
      rw [mulVec_mulVec, hb, smul_mulVec, ← mulVec_mulVec, h, mulVec_smul, smul_smul]
    | zero => exact ⟨0, by simp⟩
    | add A B _ _ ha hb =>
      obtain ⟨a, ha⟩ := ha
      obtain ⟨b, hb⟩ := hb
      exact ⟨a+b, by rw [add_mulVec, ha, hb, add_smul]⟩
    | smul c A _ ha =>
      obtain ⟨a, ha⟩ := ha
      exact ⟨c*a, by rw [smul_mulVec, ha, smul_smul]⟩
  obtain ⟨a, ha⟩ := invariant _ hp
  have ha0 : a ≠ 0 := by
    intro h
    exact hv (ha.trans (by rw [h, zero_smul]))
  let b := star φ ⬝ᵥ y
  have hb : vecMulVec φ (star φ) *ᵥ y = b • φ := by
    funext i
    simp [mulVec, vecMulVec, dotProduct, b, mul_assoc, ← Finset.mul_sum, mul_comm]
  have hb0 : b ≠ 0 := by
    intro h
    exact hv (hb.trans (by rw [h, zero_smul]))
  refine ⟨v, a⁻¹ * b, mul_ne_zero (inv_ne_zero ha0) hb0, ?_⟩
  rw [mul_smul, ← hb, ha, inv_smul_smul₀ ha0]


private theorem product_weyl_sum (w : WeylConvention 𝔽) (v s : ι → 𝔽 × 𝔽) :
    ∃ c : ℂ, finiteProductWeylMatrix w (v+s) =
      c • (finiteProductWeylMatrix w v * finiteProductWeylMatrix w s) := by
  refine ⟨∏ i, w.character (-((v i).2 * (s i).1)), ?_⟩
  unfold finiteProductWeylMatrix
  rw [finiteProductTensorMatrix_mul]
  ext x y
  rw [Matrix.smul_apply, smul_eq_mul]
  unfold finiteProductTensorMatrix
  rw [← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  simp only [weylMatrix_mul, Matrix.smul_apply, smul_eq_mul, Pi.add_apply, Prod.fst_add,
    Prod.snd_add]
  rw [← mul_assoc, ← AddChar.map_add_eq_mul, neg_add_cancel]
  simp

/-- For any finite list of product Pauli labels covering the label space
modulo the stabilizing axes of a nonzero vector, the corresponding translates
span the state space. The labels need not form a subgroup. -/
theorem pauli_transversal_spans (w : WeylConvention 𝔽)
    (L : Set (ι → 𝔽 × 𝔽)) {x : (ι → 𝔽) → ℂ} (hx : x ≠ 0)
    (he : ∀ s ∈ L, ∃ a : ℂ, finiteProductWeylMatrix w s *ᵥ x = a • x)
    {κ : Type*} (reps : κ → ι → 𝔽 × 𝔽)
    (cover : ∀ v, ∃ k, v - reps k ∈ L) :
    ⊤ ≤ Submodule.span ℂ (Set.range fun k => finiteProductWeylMatrix w (reps k) *ᵥ x) := by
  apply (product_weyl_orbit_spans w hx).trans
  apply Submodule.span_le.mpr
  rintro _ ⟨v, rfl⟩
  obtain ⟨k, hk⟩ := cover v
  obtain ⟨a, ha⟩ := he _ hk
  obtain ⟨b, hb⟩ := product_weyl_sum w (reps k) (v - reps k)
  rw [add_comm, sub_add_cancel] at hb
  change finiteProductWeylMatrix w v *ᵥ x ∈ Submodule.span ℂ (Set.range fun k => finiteProductWeylMatrix w (reps k) *ᵥ x)
  rw [hb, smul_mulVec, ← mulVec_mulVec, ha, mulVec_smul]
  exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩))

/-- Extend a Pauli label on the prescribed sites by identity labels elsewhere. -/
def extendPauliLabel (C : Finset ι) (u : C → 𝔽 × 𝔽) (i : ι) : 𝔽 × 𝔽 :=
  if h : i ∈ C then u ⟨i,h⟩ else 0

/-- Suppose every label on the complement of a half-set is the restriction
of some stabilizer label. Then exactly one Pauli label on the half-set
corrects the joint eigenvector to the specified target ray. The target
density matrix must lie in the span of the given stabilizer axes. -/
theorem existsUnique_half_pauli_ray (w : WeylConvention 𝔽)
    (L : Set (ι → 𝔽 × 𝔽)) {x φ : (ι → 𝔽) → ℂ}
    (hx : x ≠ 0) (hφ : φ ≠ 0)
    (he : ∀ s ∈ L, ∃ a : ℂ, finiteProductWeylMatrix w s *ᵥ x = a • x)
    (hp : vecMulVec φ (star φ) ∈ Submodule.span ℂ (finiteProductWeylMatrix w '' L))
    (C : Finset ι) (half : 2 * C.card = Fintype.card ι)
    (project : ∀ v : ι → 𝔽 × 𝔽, ∃ s ∈ L, ∀ i ∉ C, s i = v i) :
    ∃! u : C → 𝔽 × 𝔽, ∃ c : ℂ, c ≠ 0 ∧
      finiteProductWeylMatrix w (extendPauliLabel C u) *ᵥ x = c • φ := by
  classical
  have cover (v : ι → 𝔽 × 𝔽) : ∃ u, v - extendPauliLabel C u ∈ L := by
    obtain ⟨s, hs, h⟩ := project v
    refine ⟨fun i => v i - s i, ?_⟩
    have equality : v - extendPauliLabel C (fun i => v i - s i) = s := by
      funext i
      by_cases hi : i ∈ C
      · simp [extendPauliLabel, hi]
      · simp [extendPauliLabel, hi, h i hi]
    rwa [equality]
  let b := fun u : C → 𝔽 × 𝔽 => finiteProductWeylMatrix w (extendPauliLabel C u) *ᵥ x
  have size : Fintype.card (C → 𝔽 × 𝔽) = finrank ℂ ((ι → 𝔽) → ℂ) := by
    simp [Fintype.card_prod, ← half, pow_mul, sq]
  let B := basisOfTopLeSpanOfCardEqFinrank b
    (pauli_transversal_spans w L hx he (extendPauliLabel C) cover) size
  have hb (u : C → 𝔽 × 𝔽) : B u = b u := by
    simp [B]
  obtain ⟨v, c, hc, hv⟩ := exists_pauli_ray_of_projector_span w L hx hφ he hp
  obtain ⟨u, hu⟩ := cover v
  obtain ⟨a, ha⟩ := he _ hu
  obtain ⟨d, hd⟩ := product_weyl_sum w (extendPauliLabel C u) (v - extendPauliLabel C u)
  rw [add_comm, sub_add_cancel] at hd
  rw [hd, smul_mulVec, ← mulVec_mulVec, ha, mulVec_smul, smul_smul] at hv
  have hda : d * a ≠ 0 := by
    intro e
    rw [e, zero_smul] at hv
    exact (smul_ne_zero hc hφ) hv.symm
  let z := (d*a)⁻¹ * c
  have hz : b u = z • φ := by
    unfold z
    rw [mul_smul, ← hv, inv_smul_smul₀ hda]
  refine ⟨u, ⟨z, mul_ne_zero (inv_ne_zero hda) hc, hz⟩, ?_⟩
  rintro t ⟨e, he0, ht⟩
  by_contra htu
  have e1 : B u = (z * e⁻¹) • B t := by
    rw [hb, hb, hz, show b t = e • φ from ht, mul_smul z (e⁻¹), inv_smul_smul₀ he0]
  have e2 := congrArg (fun y => B.repr y u) e1
  simp [htu] at e2

/-- A prescribed set with fewer than half the sites misses at least
one ray in the Pauli orbit of any nonzero state. Otherwise the restricted
translates would span a space of dimension exceeding their number. -/
theorem smaller_support_misses_pauli_ray (w : WeylConvention 𝔽)
    {x : (ι → 𝔽) → ℂ} (hx : x ≠ 0)
    (C : Finset ι) (small : 2 * C.card < Fintype.card ι) :
    ∃ v : ι → 𝔽 × 𝔽, ∀ (u : C → 𝔽 × 𝔽) (c : ℂ),
      finiteProductWeylMatrix w v *ᵥ x ≠
        c • (finiteProductWeylMatrix w (extendPauliLabel C u) *ᵥ x) := by
  classical
  by_contra! h
  let b := fun u : C → 𝔽 × 𝔽 => finiteProductWeylMatrix w (extendPauliLabel C u) *ᵥ x
  have full : Submodule.span ℂ (Set.range b) = ⊤ := by
    apply top_unique
    apply (product_weyl_orbit_spans w hx).trans
    apply Submodule.span_le.mpr
    rintro _ ⟨v, rfl⟩
    obtain ⟨u, c, hc⟩ := h v
    change finiteProductWeylMatrix w v *ᵥ x ∈ Submodule.span ℂ (Set.range b)
    rw [hc]
    exact Submodule.smul_mem _ c (Submodule.subset_span ⟨u, rfl⟩)
  have bound := finrank_range_le_card (R := ℂ) b
  change finrank ℂ (Submodule.span ℂ (Set.range b)) ≤ _ at bound
  rw [full, finrank_top, Module.finrank_pi] at bound
  simp only [Fintype.card_fun, Fintype.card_prod, Fintype.card_coe, ← sq, ← pow_mul] at bound
  exact (not_lt_of_ge bound) (pow_lt_pow_right₀ Fintype.one_lt_card small)

/-- Let a prescribed operator carry each source stabilizer axis to the
corresponding target axis up to a scalar. The target axes must span the
target density matrix and the source vector must be a joint eigenvector.
If the prescribed image and target are nonzero, a product Pauli corrects
the image exactly up to a nonzero scalar. This applies in particular to
an invertible Clifford lift with the stated action on labels. -/
theorem exists_pauli_ray_of_axis_transport (w : WeylConvention 𝔽)
    (L : Set (ι → 𝔽 × 𝔽)) (U : FiniteProductMatrix 𝔽 ι)
    {ψ φ : (ι → 𝔽) → ℂ} (hx : U *ᵥ ψ ≠ 0) (hφ : φ ≠ 0)
    (transport : ∀ s ∈ L, ∃ (t : ι → 𝔽 × 𝔽) (a b : ℂ),
      finiteProductWeylMatrix w t *ᵥ ψ = a • ψ ∧
      finiteProductWeylMatrix w s * U = b • (U * finiteProductWeylMatrix w t))
    (hp : vecMulVec φ (star φ) ∈ Submodule.span ℂ (finiteProductWeylMatrix w '' L)) :
    ∃ (v : ι → 𝔽 × 𝔽) (c : ℂ), c ≠ 0 ∧
      finiteProductWeylMatrix w v *ᵥ (U *ᵥ ψ) = c • φ := by
  apply exists_pauli_ray_of_projector_span w L hx hφ _ hp
  intro s hs
  obtain ⟨t,a,b,ht,h⟩ := transport s hs
  exact ⟨b * a, by rw [mulVec_mulVec, h, smul_mulVec, ← mulVec_mulVec, ht,
    mulVec_smul, smul_smul]⟩

variable {m : ℕ} {𝕜 : Type*} [Field 𝕜] [Algebra 𝕜 𝔽] [FiniteDimensional 𝕜 𝔽]

omit [Fintype 𝔽] in
/-- The AME support ranks force every assignment on the complementary
half to extend to a stabilizer label. -/
theorem AdditiveStabilizerProjector.projects_off_half
    (P : AdditiveStabilizerProjector m 𝕜 𝔽) (C : Finset (GenericParty m))
    (half : C.card = m) (v : GenericParty m → 𝔽 × 𝔽) :
    ∃ s ∈ P.labelSpace, ∀ i ∉ C, s i = v i := by
  let D := Finset.univ \ C
  let f := stabilizerCoordinateRestriction P.labelSpace D
  have hd : D.card = m := by
    simp [D, Finset.card_sdiff_of_subset, half, GenericParty, two_mul]
  have hk : finrank 𝕜 (LinearMap.ker f) = 0 := by
    simpa [half] using P.supportedKernel_finrank C
  have eq : finrank 𝕜 P.labelSpace = finrank 𝕜 (D → 𝔽 × 𝔽) := by
    rw [P.labelSpace_finrank, Module.finrank_pi_fintype]
    simp [hd]
  have onto : Function.Surjective f :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank eq).mp
      (LinearMap.ker_eq_bot.mp (Submodule.finrank_eq_zero.mp hk))
  obtain ⟨s, hs⟩ := onto (fun i => v i)
  exact ⟨s, s.property, fun i hi => congrFun hs ⟨i, Finset.mem_sdiff.mpr
    ⟨Finset.mem_univ i, hi⟩⟩⟩

/-- With target AME support ranks, a prescribed lift transporting the
axes admits a unique correcting label on any chosen half. -/
theorem existsUnique_half_pauli_ray_of_axis_transport (w : WeylConvention 𝔽)
    (P : AdditiveStabilizerProjector m 𝕜 𝔽) (U : FiniteProductMatrix 𝔽 (GenericParty m))
    {ψ φ : (GenericParty m → 𝔽) → ℂ} (hx : U *ᵥ ψ ≠ 0) (hφ : φ ≠ 0)
    (transport : ∀ s ∈ P.labelSpace, ∃ (t : GenericParty m → 𝔽 × 𝔽) (a b : ℂ),
      finiteProductWeylMatrix w t *ᵥ ψ = a • ψ ∧
      finiteProductWeylMatrix w s * U = b • (U * finiteProductWeylMatrix w t))
    (hp : vecMulVec φ (star φ) ∈ Submodule.span ℂ
      (finiteProductWeylMatrix w '' (P.labelSpace : Set _)))
    (C : Finset (GenericParty m)) (half : C.card = m) :
    ∃! u : C → 𝔽 × 𝔽, ∃ c : ℂ, c ≠ 0 ∧
      finiteProductWeylMatrix w (extendPauliLabel C u) *ᵥ (U *ᵥ ψ) = c • φ := by
  refine existsUnique_half_pauli_ray w _ hx hφ ?_ hp C
    (by simp [GenericParty, half]) (P.projects_off_half C half)
  intro s hs
  obtain ⟨t,a,b,ht,h⟩ := transport s hs
  exact ⟨b * a, by rw [mulVec_mulVec, h, smul_mulVec, ← mulVec_mulVec, ht,
    mulVec_smul, smul_smul]⟩

end RelativeConicArcs.AMELU
