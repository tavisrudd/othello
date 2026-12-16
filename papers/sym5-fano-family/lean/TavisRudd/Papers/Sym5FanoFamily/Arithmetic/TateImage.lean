import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.MinusPower
import Mathlib.NumberTheory.Padics.ProperSpace
import Mathlib.Topology.Instances.Matrix
import Mathlib.Topology.Algebra.Monoid

/-!
# The full Tate image contains the scalar −I

Compactness realizes all congruences simultaneously. No choice of
compatible lifts from separately given finite images is required.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.TateImage

open MinusPower

variable {p : ℕ} [Fact p.Prime] {G : Type*} [Group G]

/-- Membership at every positive depth determines the matrix. -/
theorem separate (X : Tate p)
    (h : ∀ n : ℕ, ∃ A : Tate p, 1 + (p : ℤ_[p]) ^ (n + 1) • A = -X) : X = -1 := by
  rw [← neg_eq_iff_eq_neg]
  apply Matrix.ext
  intro i j
  apply PadicInt.ext_of_toZModPow.mp
  intro n
  rw [← sub_eq_zero, ← map_sub, ← RingHom.mem_ker, PadicInt.ker_toZModPow,
    Ideal.mem_span_singleton]
  obtain ⟨A, ha⟩ := h n
  rw [← ha, Matrix.add_apply, add_sub_cancel_left, Matrix.smul_apply, smul_eq_mul,
    pow_succ, mul_assoc]
  exact dvd_mul_right _ _

/-- Extract one Galois element acting by −I on the entire module. -/
theorem lift [TopologicalSpace G] [CompactSpace G] (hp : 2 < p)
    (q : G →* (Tate p)ˣ) (hq : Continuous q)
    (hr : ∃ g, reduce (q g).val = -1) : ∃ z, (q z).val = -1 := by
  obtain ⟨g, hg⟩ := hr
  let f (n : ℕ) (A : Tate p) := 1 + (p : ℤ_[p]) ^ (n + 1) • A
  let D (n : ℕ) := (fun x => -(q x).val) ⁻¹' Set.range (f n)
  have closed (n : ℕ) : IsClosed (D n) := by
    letI : CompactSpace (Tate p) := inferInstanceAs (CompactSpace (Fin 2 → Fin 2 → ℤ_[p]))
    have hf : Continuous (f n) := by
      unfold f
      exact continuous_const.add (continuous_id.const_smul ((p : ℤ_[p]) ^ (n + 1)))
    exact (isCompact_range hf).isClosed.preimage (Units.continuous_val.comp hq).neg
  have nested (n : ℕ) : D (n + 1) ⊆ D n := by
    rintro x ⟨A, ha⟩
    exact ⟨(p : ℤ_[p]) • A, by unfold f at *; rw [← mul_smul, ← pow_succ]; exact ha⟩
  have inhabited (n : ℕ) : (D n).Nonempty := by
    obtain ⟨A, ha⟩ := powers hp hg n
    refine ⟨g ^ (p ^ n), A, ?_⟩
    change f n A = -(q (g ^ (p ^ n))).val
    rw [map_pow, Units.val_pow_eq_pow_val]
    exact ha.symm
  obtain ⟨z, hz⟩ := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
    D nested inhabited (closed 0).isCompact closed
  exact ⟨z, separate _ (Set.mem_iInter.mp hz)⟩

/-- Centrality in the full image, the quotient by the full kernel. -/
theorem central (q : G →* (Tate p)ˣ) {z : G} (hz : (q z).val = -1) (g : G) :
    Commute (q z) (q g) := by
  apply Units.ext
  rw [Units.val_mul, Units.val_mul, hz, neg_mul, mul_neg, one_mul, mul_one]

end TavisRudd.Papers.Sym5FanoFamily.TateImage
